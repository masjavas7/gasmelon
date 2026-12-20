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
"""
from __future__ import annotations

import json
import math
import re
import subprocess
from pathlib import Path

LULOS, PERINGATAN, GAGAL = "LULOS", "PERINGATAN", "GAGAL"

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
    return [
        {"gerbang": "loudness", "status": classify_loudness(lufs, mode),
         "terukur": _finite(lufs),
         "ambang": f"target {TARGET_LUFS:g} LUFS, lulus "
                   f"{LUFS_MIN:g}..{LUFS_MAX:g} LUFS (mode {mode})"},
        {"gerbang": "true_peak",
         "status": classify_true_peak(true_peak, mode),
         "terukur": _finite(true_peak),
         "ambang": f"<= {TRUE_PEAK_MAX:g} dBTP (mode {mode})"},
    ]


def overall_status(gates: list[dict]) -> str:
    st = {g["status"] for g in gates}
    if GAGAL in st:
        return GAGAL
    if PERINGATAN in st:
        return "LULOS DENGAN PERINGATAN"
    return LULOS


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
                    "status": "TENGGELAM" if buried else "LULOS"})
    return out


if __name__ == "__main__":
    raise SystemExit("audio_gate adalah pustaka; pakai qc_video.py / "
                     "qc_episode.py / rakit_episode.py")
