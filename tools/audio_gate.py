#!/usr/bin/env python3
"""Gerbang audio bersama: satu sumber ambang loudness/true peak.

Ambang final (AGENTS.md Bagian 3/5): loudness terintegrasi target
-14,0 LUFS, rentang lolos -16,0..-12,0 LUFS, true peak <= -1,0 dBTP.
Di luar rentang pada mode ``final`` = GAGAL (merah).

Mode ``klip-mentah`` untuk QC klip hasil generate sebelum mix:
penyimpangan dekat ambang (LUFS -18..-16 / -12..-10, TP -1..0)
hanya PERINGATAN tercatat karena masih diperbaiki limiter/loudnorm
per klip saat ingest; penyimpangan jauh tetap GAGAL. Bukti Ep.7:
5/12 klip TP melewati -1 dBTP (terburuk +3,24) dan 3 klip LUFS di
bawah rentang — semuanya wajib tercatat, bukan diam-diam lolos.

Dipakai qc_video.py, qc_episode.py, dan rakit_episode.py agar ambang
tidak terduplikasi. Hanya stdlib + ffmpeg (untuk pengukuran).

Aspek wajib yang tidak terukur (loudness/true peak None, mis. audio
sunyi atau pengukuran dilewati) adalah UNVERIFIABLE — belum terbukti,
bukan lolos dan bukan sekadar peringatan (contract/dialog-mode.md).
Status lama PERINGATAN dipertahankan untuk kompatibilitas pemanggil,
tetapi gerbangnya berlabel ``verdict: "unverifiable"`` dan
``overall_status(..., release=True)``/CLI ``--release`` memblokirnya
dengan status UNVERIFIABLE / exit 1. CLI mandiri:
  python3 tools/audio_gate.py FILE [--mode final|klip-mentah]
      [--release] [--json] [--lufs X --true-peak Y]
"""
from __future__ import annotations

import json
import math
import re
import struct
import subprocess
import wave
from pathlib import Path

LULOS, PERINGATAN, GAGAL = "LULOS", "PERINGATAN", "GAGAL"
UNVERIFIABLE = "UNVERIFIABLE"  # aspek wajib tidak terukur/dilewati

TARGET_LUFS = -14.0
LUFS_MIN, LUFS_MAX = -16.0, -12.0
TRUE_PEAK_MAX = -1.0
# Pita peringatan mode klip-mentah (di luar ini tetap GAGAL).
LUFS_WARN_MIN, LUFS_WARN_MAX = -18.0, -10.0
TRUE_PEAK_WARN_MAX = 0.0
# Headroom limiter saat ingest/rakit agar encode AAC tidak menembus TP.
LIMITER_CEILING_DBTP = -2.5  # Episode blockbuster 2026-12-20: -1,5 masih tembus TP 0,09 sesudah AAC

MODES = ("final", "klip-mentah")


def _finite(x) -> float | None:
    if x is None:
        return None
    try:
        v = float(x)
    except (TypeError, ValueError):
        return None
    return v if math.isfinite(v) else None


def classify_loudness(lufs, mode: str = "final") -> str:
    """Status loudness terintegrasi menurut mode gerbang."""
    v = _finite(lufs)
    if v is None:
        return GAGAL
    if LUFS_MIN <= v <= LUFS_MAX:
        return LULOS
    if mode == "klip-mentah" and LUFS_WARN_MIN <= v <= LUFS_WARN_MAX:
        return PERINGATAN
    return GAGAL


def classify_true_peak(true_peak, mode: str = "final") -> str:
    """Status true peak menurut mode gerbang."""
    v = _finite(true_peak)
    if v is None:
        # Tidak terukur / tidak ada sinyal: peringatan, bukan lolos diam.
        return PERINGATAN
    if v <= TRUE_PEAK_MAX:
        return LULOS
    if mode == "klip-mentah" and v <= TRUE_PEAK_WARN_MAX:
        return PERINGATAN
    return GAGAL


def gate_audio(lufs, true_peak, mode: str = "final") -> list[dict]:
    """Dua gerbang (loudness, true_peak) sebagai daftar dict seragam."""
    if mode not in MODES:
        raise ValueError(f"mode gerbang audio tidak dikenal: {mode!r} "
                         f"(pilih {'/'.join(MODES)})")
    def _verdict(status, value):
        if value is None:
            return "unverifiable"  # tidak terukur/dilewati: belum bukti
        return {"LULOS": "pass", "PERINGATAN": "warning",
                "GAGAL": "fail"}[status]
    loud_status = classify_loudness(lufs, mode)
    peak_status = classify_true_peak(true_peak, mode)
    return [
        {"gerbang": "loudness", "status": loud_status,
         "verdict": _verdict(loud_status, _finite(lufs)),
         "unverifiable": _finite(lufs) is None,
         "terukur": _finite(lufs),
         "ambang": f"target {TARGET_LUFS:g} LUFS, lulus "
                   f"{LUFS_MIN:g}..{LUFS_MAX:g} LUFS (mode {mode})"},
        {"gerbang": "true_peak", "status": peak_status,
         "verdict": _verdict(peak_status, _finite(true_peak)),
         "unverifiable": _finite(true_peak) is None,
         "terukur": _finite(true_peak),
         "ambang": f"<= {TRUE_PEAK_MAX:g} dBTP (mode {mode})"},
    ]


def overall_status(gates: list[dict], release: bool = False) -> str:
    """Status gabungan gerbang.

    Mode rilis (label final): aspek wajib UNVERIFIABLE memblokir
    (status UNVERIFIABLE, bukan "lolos dengan peringatan") dan
    PERINGATAN terukur pun tidak lolos bersih (GAGAL).
    """
    st = {g["status"] for g in gates}
    if release and any(g.get("unverifiable") for g in gates):
        return UNVERIFIABLE
    if GAGAL in st:
        return GAGAL
    if PERINGATAN in st:
        return GAGAL if release else "LULOS DENGAN PERINGATAN"
    return LULOS


def release_exit_code(gates: list[dict], release: bool = False) -> int:
    """0 hanya bila lolos (rilis: tanpa PERINGATAN/UNVERIFIABLE)."""
    status = overall_status(gates, release=release)
    if release:
        return 0 if status == LULOS else 1
    return 1 if status == GAGAL else 0


def measure_loudness(path) -> dict:
    """Ukur LUFS/TP/LRA satu file via filter loudnorm ffmpeg.

    Mengembalikan dict dengan nilai float atau None bila tidak
    terukur (mis. audio sunyi total -> -inf). Tidak melempar
    exception untuk file audio kosong; pemanggil memutuskan vonis.
    """
    p = subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostdin", "-i", str(path), "-vn",
         "-af", "loudnorm=print_format=json", "-f", "null", "-"],
        capture_output=True, text=True)
    m = re.search(r'\{\s*"input_i".*?\}', p.stderr, re.S)
    ln = json.loads(m.group(0)) if m else {}
    return {
        "integrated_lufs": _finite(ln.get("input_i")),
        "true_peak_dbtp": _finite(ln.get("input_tp")),
        "lra_lu": _finite(ln.get("input_lra")),
        "threshold_lufs": _finite(ln.get("input_thresh")),
        "raw": ln,
    }


def loudnorm_filter(measured: dict, target_lufs: float = TARGET_LUFS,
                    ceiling_dbtp: float = LIMITER_CEILING_DBTP) -> str:
    """Filter loudnorm tahap-2 dari hasil pengukuran tahap-1.

    ``measured`` adalah dict ``raw`` dari measure_loudness(). Bila
    pengukuran tidak lengkap, jatuh ke loudnorm satu tahap. Sesudah
    loudnorm selalu limiter + resample 48 kHz agar TP hasil encode
    tetap di bawah ambang final.
    """
    limit_linear = 10 ** (ceiling_dbtp / 20.0)
    keys = ("input_i", "input_tp", "input_lra", "input_thresh",
            "target_offset")
    if measured and all(_finite(measured.get(k)) is not None for k in keys):
        base = (
            f"loudnorm=I={target_lufs:g}:TP={ceiling_dbtp:g}:LRA=11:"
            f"measured_I={measured['input_i']}:"
            f"measured_TP={measured['input_tp']}:"
            f"measured_LRA={measured['input_lra']}:"
            f"measured_thresh={measured['input_thresh']}:"
            f"offset={measured['target_offset']}:linear=true")
    else:
        base = f"loudnorm=I={target_lufs:g}:TP={ceiling_dbtp:g}:LRA=11"
    return f"{base},alimiter=limit={limit_linear:.4f},aresample=48000"


def measure_dialogue_windows(path, windows):
    """Ukur LUFS tiap jendela dialog [(start,end,label)] via loudnorm
    per segmen. Kembalikan list dict + status tenggelam bila jendela
    >6 LU di bawah integrated file (bukti produksi 2026-12-20: 4/12 dialog
    tenggelam walau integrated sehat)."""
    integrated = measure_loudness(path)["integrated_lufs"]
    out = []
    for start, end, label in windows:
        p = subprocess.run(
            ["ffmpeg", "-hide_banner", "-nostdin", "-ss", str(start),
             "-to", str(end), "-i", str(path), "-vn",
             "-af", "loudnorm=print_format=json", "-f", "null", "-"],
            capture_output=True, text=True)
        m = re.search(r'\{\s*"input_i".*?\}', p.stderr, re.S)
        ln = json.loads(m.group(0)) if m else {}
        lufs = _finite(ln.get("input_i"))
        buried = (lufs is None or integrated is None
                  or lufs < integrated - 6.0)
        out.append({"label": label, "start": start, "end": end,
                    "lufs": lufs, "integrated_lufs": integrated,
                    "unverifiable": lufs is None or integrated is None,
                    "status": "TENGGELAM" if buried else "LULOS"})
    return out


def _wav_mono(path):
    with wave.open(str(path), "rb") as fh:
        frames, width, channels = fh.getnframes(), fh.getsampwidth(), fh.getnchannels()
        raw = fh.readframes(frames)
    if width != 2:
        raise ValueError("korelasi waveform hanya WAV PCM16")
    values = struct.unpack(f"<{len(raw)//2}h", raw)
    return [sum(values[i:i+channels]) / channels
            for i in range(0, len(values), channels)]


def waveform_correlation(reference, output):
    """Korelasi Pearson segmen dialog output vs audio native sumber.

    Bukti dialog asli dipertahankan (ambang rilis >=0.90 sesudah
    gain/loudnorm). Input WAV PCM16 mono/stereo durasi sama.
    """
    a, b = _wav_mono(reference), _wav_mono(output)
    n = min(len(a), len(b))
    if n < 16:
        raise ValueError("segmen terlalu pendek untuk korelasi")
    a, b = a[:n], b[:n]
    ma, mb = sum(a)/n, sum(b)/n
    num = sum((x-ma)*(y-mb) for x, y in zip(a, b))
    den = math.sqrt(sum((x-ma)**2 for x in a)
                    * sum((y-mb)**2 for y in b))
    if den == 0:
        raise ValueError("segmen sunyi: korelasi UNVERIFIABLE")
    return num / den


def main(argv=None) -> int:
    """CLI gerbang audio satu file (atau nilai terukur eksplisit)."""
    import argparse
    ap = argparse.ArgumentParser(
        description="Gerbang loudness/true peak; --release: "
                    "PERINGATAN/UNVERIFIABLE (tidak terukur) = exit 1.")
    ap.add_argument("file", nargs="?", default=None,
                    help="file audio/video yang diukur via ffmpeg")
    ap.add_argument("--mode", choices=MODES, default="final")
    ap.add_argument("--release", action="store_true",
                    help="mode rilis/label final: aspek wajib tidak "
                         "terukur (UNVERIFIABLE) atau PERINGATAN "
                         "memblokir (exit 1)")
    ap.add_argument("--lufs", type=float, default=None,
                    help="nilai LUFS terukur (tanpa file)")
    ap.add_argument("--true-peak", type=float, default=None,
                    help="nilai true peak dBTP terukur (tanpa file)")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--korelasi-ref", default=None,
                    help="WAV native sumber; FILE adalah segmen "
                         "output, korelasi wajib >=0.90")
    args = ap.parse_args(argv)
    if args.korelasi_ref:
        if not args.file:
            ap.error("--korelasi-ref wajib FILE segmen output")
        try:
            kor = waveform_correlation(args.korelasi_ref, args.file)
        except (OSError, ValueError) as exc:
            print(f"UNVERIFIABLE korelasi waveform: {exc}")
            return 1
        ok = kor >= 0.90
        print(json.dumps({"korelasi_waveform": kor, "ambang": 0.90,
                          "verdict": "pass" if ok else "fail"})
              if args.json else
              f"korelasi_waveform={kor:.4f} ambang>=0.90 "
              f"{'LULOS' if ok else 'GAGAL dialog asli berubah'}")
        return 0 if ok else 1
    if args.file:
        measured = measure_loudness(args.file)
        lufs, peak = measured["integrated_lufs"], measured["true_peak_dbtp"]
    elif args.lufs is not None or args.true_peak is not None:
        lufs, peak = args.lufs, args.true_peak
    else:
        ap.error("beri FILE atau --lufs/--true-peak")
    gates = gate_audio(lufs, peak, mode=args.mode)
    status = overall_status(gates, release=args.release)
    report = {"status": status, "release": bool(args.release),
              "mode": args.mode, "gates": gates,
              "verdict": ("pass" if status == LULOS else
                          "unverifiable" if status == UNVERIFIABLE
                          else "fail")}
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        for g in gates:
            label = (f"{g['status']}/{UNVERIFIABLE}"
                     if g["unverifiable"] else g["status"])
            print(f"[{label}] {g['gerbang']}: terukur {g['terukur']} "
                  f"(ambang {g['ambang']})")
        print(f"{status} (mode {args.mode}"
              f"{', rilis' if args.release else ''})")
    return release_exit_code(gates, release=args.release)


if __name__ == "__main__":
    raise SystemExit(main())
