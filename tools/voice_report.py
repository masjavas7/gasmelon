#!/usr/bin/env python3
"""VOICE REPORT OTOMATIS per baris narasi/dialog (skill standar Bagian 18.2 butir 4).

Mengukur SEBELUM perbaikan, per baris/frasa:
  durasi, kata/menit, RMS total & RMS aktif (dBFS), peak (dBFS),
  spread level antar-baris (target <= 2,5 dB), tanda baris terlalu
  pelan/keras/lambat/cepat/sunyi, rekomendasi gain koreksi (dB) dan
  atempo terbatas (percepat maks 1,25x, perlambat min 0,92x, beda
  tetangga maks 0,2x, baris emosional dikecualikan, pitch tidak berubah
  karena atempo ffmpeg memang menjaga pitch). Stretch yang dibutuhkan
  di atas +-10% ditandai "tulis ulang teks", sesuai skill.

Dua mode:
  1. Daftar baris --lines file.json|file.csv
     JSON: [{"id":"K1","teks":"...","start":0.18,"end":9.83,"emosional":false}]
           (kunci Inggris id/text/start/end/emotional juga diterima;
            bungkus {"lines":[...]} juga diterima)
     CSV : kolom id,teks,start,end[,emosional]
     start/end opsional: bila kosong, timing diambil dari segmentasi
     sunyi (jumlah segmen harus sama dengan jumlah baris; bila tidak
     sama, waktu dibagi proporsional menurut jumlah kata di rentang
     bersuara dan ditandai timing_perkiraan=true).
  2. Tanpa --lines: segmentasi otomatis per frasa via deteksi sunyi
     (ffmpeg silencedetect); kata/menit tidak dihitung (tidak ada teks).

Keluaran: <out>.md + <out>.json (default: voice-report di cwd).
Exit code: 0 = LULOS/PERINGATAN, 1 = GAGAL, 2 = input tidak valid.
GAGAL bila: ada baris sunyi/hilang, spread > 6 dB, atau peak >= 0 dBFS.
PERINGATAN bila: spread > 2,5 dB, ada baris di luar rentang kata/menit
genre, atau gain koreksi terpotong batas peak -1 dBFS.

Contoh:
  python3 tools/voice_report.py final.mp4 --lines baris.json \
      --genre iklan --out laporan/voice-report
  python3 tools/voice_report.py narasi.wav --out laporan/voice-report

Hanya stdlib + ffmpeg/ffprobe. Audio didecode sekali ke mono float32.
RMS aktif = RMS frame 20 ms yang di atas ambang sunyi (default -50 dBFS),
agar jeda antar-kata tidak menarik level baris ke bawah; spread dan gain
dihitung dari RMS aktif. Pada mix final bermusik, level ikut memuat musik
di bawah narasi — untuk keputusan gain murni, jalankan pada stem narasi.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import re
import shutil
import statistics
import subprocess
import sys
from array import array
from pathlib import Path

SR = 22050  # cukup untuk level/tempo; decode cepat
GENRES = {  # target, min, maks kata/menit
    "edukasi": (137.0, 125.0, 150.0),   # skill: 135-140 kpm padat
    "iklan": (150.0, 130.0, 175.0),     # narator muda semangat
    "drama": (130.0, 100.0, 165.0),     # dialog; emosional dikecualikan
    "umum": (140.0, 115.0, 170.0),
}
SPREAD_TARGET_DB = 2.5
SPREAD_GAGAL_DB = 6.0
ATEMPO_MAKS = 1.25
ATEMPO_MIN = 0.92
ATEMPO_BEDA_TETANGGA = 0.2
STRETCH_TULIS_ULANG = 0.10  # > +-10% = tulis ulang (skill 18.2.4)
GAIN_MAKS_DB = 12.0
PEAK_BATAS_DB = -1.0


def db(x: float) -> float:
    return 20.0 * math.log10(x) if x > 0 else -math.inf


def fmt_db(v: float | None) -> str:
    if v is None or v == -math.inf:
        return "-inf"
    return f"{v:.1f}"


def probe_duration(path: Path) -> float:
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", str(path)],
        capture_output=True, text=True)
    try:
        return float(out.stdout.strip())
    except ValueError:
        raise SystemExit(f"GAGAL: tidak bisa membaca durasi {path} "
                         f"(file rusak / bukan media?): {out.stderr.strip()[:200]}")


def decode_mono(path: Path) -> array:
    """Decode audio pertama ke mono float32 SR Hz."""
    proc = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", str(path), "-map", "0:a:0",
         "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
        capture_output=True)
    if proc.returncode != 0 or not proc.stdout:
        raise SystemExit(f"GAGAL: ffmpeg tidak bisa mendecode audio {path}: "
                         f"{proc.stderr.decode(errors='replace')[:300]}")
    samples = array("f")
    samples.frombytes(proc.stdout[: len(proc.stdout) // 4 * 4])
    return samples


def silence_segments(path: Path, duration: float, noise_db: float,
                     min_silence: float) -> list[tuple[float, float]]:
    """Segmen BERSUARA (kebalikan silencedetect ffmpeg)."""
    proc = subprocess.run(
        ["ffmpeg", "-v", "info", "-i", str(path), "-map", "0:a:0",
         "-af", f"silencedetect=noise={noise_db}dB:d={min_silence}",
         "-f", "null", "-"],
        capture_output=True, text=True)
    silences: list[tuple[float, float]] = []
    start = None
    for line in proc.stderr.splitlines():
        m = re.search(r"silence_start:\s*([\d.]+)", line)
        if m:
            start = float(m.group(1))
        m = re.search(r"silence_end:\s*([\d.]+)", line)
        if m and start is not None:
            silences.append((start, float(m.group(1))))
            start = None
    if start is not None:
        silences.append((start, duration))
    voiced, cursor = [], 0.0
    for s, e in silences:
        if s > cursor:
            voiced.append((cursor, min(s, duration)))
        cursor = max(cursor, e)
    if cursor < duration:
        voiced.append((cursor, duration))
    # buang serpihan < 0,3 dtk (klik/napas), gabung celah < min_silence
    voiced = [(s, e) for s, e in voiced if e - s >= 0.3]
    merged: list[tuple[float, float]] = []
    for s, e in voiced:
        if merged and s - merged[-1][1] < min_silence:
            merged[-1] = (merged[-1][0], e)
        else:
            merged.append((s, e))
    return merged


def load_lines(path: Path) -> list[dict]:
    if path.suffix.lower() == ".csv":
        with path.open(newline="", encoding="utf-8-sig") as fh:
            rows = list(csv.DictReader(fh))
    else:
        data = json.loads(path.read_text(encoding="utf-8"))
        rows = data["lines"] if isinstance(data, dict) else data
    lines = []
    for i, r in enumerate(rows, 1):
        def get(*keys):
            for k in keys:
                if r.get(k) not in (None, ""):
                    return r[k]
            return None
        emo = get("emosional", "emotional")
        lines.append({
            "id": str(get("id") or f"B{i}"),
            "teks": str(get("teks", "text", "dialog", "narasi") or ""),
            "start": float(get("start", "mulai")) if get("start", "mulai") is not None else None,
            "end": float(get("end", "selesai")) if get("end", "selesai") is not None else None,
            "speaker": str(get("speaker", "speaker_id", "pembicara") or ""),
            "emosional": str(emo).lower() in ("1", "true", "ya", "yes") if emo is not None else False,
            "timing_perkiraan": False,
        })
    if not lines:
        raise SystemExit(f"GAGAL: daftar baris kosong di {path}")
    return lines


def assign_timing(lines: list[dict], voiced: list[tuple[float, float]],
                  duration: float) -> None:
    """Isi start/end yang kosong dari segmentasi sunyi."""
    missing = [ln for ln in lines if ln["start"] is None or ln["end"] is None]
    if not missing:
        return
    if len(missing) == len(lines) and len(voiced) == len(lines):
        for ln, (s, e) in zip(lines, voiced):
            ln["start"], ln["end"] = s, e
        return
    # Fallback: bagi rentang bersuara proporsional jumlah kata.
    span_s = voiced[0][0] if voiced else 0.0
    span_e = voiced[-1][1] if voiced else duration
    weights = [max(1, len(ln["teks"].split())) for ln in missing]
    total = sum(weights)
    cursor = span_s
    for ln, w in zip(missing, weights):
        ln["start"] = cursor
        cursor += (span_e - span_s) * w / total
        ln["end"] = cursor
        ln["timing_perkiraan"] = True


def measure(samples: array, start: float, end: float,
            silence_db: float) -> dict:
    a = max(0, int(start * SR))
    b = min(len(samples), int(end * SR))
    seg = samples[a:b]
    dur = max(0.0, end - start)
    if not seg:
        return {"durasi": dur, "rms_db": -math.inf, "rms_aktif_db": -math.inf,
                "peak_db": -math.inf, "durasi_aktif": 0.0}
    peak = max(max(seg), -min(seg))
    rms = math.sqrt(sum(x * x for x in seg) / len(seg))
    frame = int(0.020 * SR)  # 20 ms
    thresh = 10 ** (silence_db / 20.0)
    act_sq, act_n = 0.0, 0
    for i in range(0, len(seg) - frame + 1, frame):
        f = seg[i:i + frame]
        f_rms = math.sqrt(sum(x * x for x in f) / frame)
        if f_rms > thresh:
            act_sq += sum(x * x for x in f)
            act_n += frame
    rms_aktif = math.sqrt(act_sq / act_n) if act_n else 0.0
    return {"durasi": dur, "rms_db": db(rms), "rms_aktif_db": db(rms_aktif),
            "peak_db": db(peak), "durasi_aktif": act_n / SR}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("media", help="file audio/video")
    ap.add_argument("--lines", help="daftar baris JSON/CSV (id,teks,start,end)")
    ap.add_argument("--genre", choices=sorted(GENRES), default="umum")
    ap.add_argument("--target-wpm", type=float, help="timpa target kata/menit genre")
    ap.add_argument("--silence-db", type=float, default=-50.0,
                    help="ambang frame aktif/sunyi dBFS (default -50)")
    ap.add_argument("--seg-noise-db", type=float, default=-40.0,
                    help="ambang silencedetect segmentasi (default -40)")
    ap.add_argument("--seg-min-silence", type=float, default=0.35,
                    help="jeda minimum pemisah frasa detik (default 0.35)")
    ap.add_argument("--out", default="voice-report",
                    help="prefix keluaran .md/.json (default voice-report)")
    args = ap.parse_args()

    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        print("GAGAL: ffmpeg/ffprobe tidak ditemukan di PATH", file=sys.stderr)
        return 2
    media = Path(args.media).expanduser()
    if not media.is_file():
        print(f"GAGAL: file tidak ada: {media}", file=sys.stderr)
        return 2

    duration = probe_duration(media)
    samples = decode_mono(media)
    target_wpm, wpm_min, wpm_max = GENRES[args.genre]
    if args.target_wpm:
        target_wpm = args.target_wpm

    if args.lines:
        lines = load_lines(Path(args.lines).expanduser())
        if any(ln["start"] is None or ln["end"] is None for ln in lines):
            voiced = silence_segments(media, duration, args.seg_noise_db,
                                      args.seg_min_silence)
            assign_timing(lines, voiced, duration)
        mode = "daftar baris"
    else:
        voiced = silence_segments(media, duration, args.seg_noise_db,
                                  args.seg_min_silence)
        if not voiced:
            print("GAGAL: tidak ada segmen bersuara (file sunyi total?)",
                  file=sys.stderr)
            # tetap tulis laporan agar kegagalan terbukti tertulis
            lines = [{"id": "S1", "teks": "", "start": 0.0, "end": duration,
                      "emosional": False, "timing_perkiraan": False}]
        else:
            lines = [{"id": f"F{i}", "teks": "", "start": s, "end": e,
                      "emosional": False, "timing_perkiraan": False}
                     for i, (s, e) in enumerate(voiced, 1)]
        mode = "segmentasi otomatis per frasa (deteksi sunyi)"

    for ln in lines:
        ln.update(measure(samples, ln["start"], ln["end"], args.silence_db))
        words = len(ln["teks"].split())
        ln["kata"] = words
        ln["wpm"] = (words / ln["durasi"] * 60.0
                     if words and ln["durasi"] > 0 else None)
        ln["sunyi"] = ln["rms_aktif_db"] == -math.inf or ln["peak_db"] < -40.0

    # Konsistensi per pembicara: sebaran level antar-baris speaker sama.
    _by_speaker = {}
    for ln in lines:
        if ln.get("speaker") and not ln["sunyi"]:
            _by_speaker.setdefault(ln["speaker"], []).append(ln["rms_aktif_db"])
    speaker_spread = {k: round(max(v) - min(v), 1)
                      for k, v in _by_speaker.items() if len(v) > 1}
    for ln in lines:
        ln["speaker_spread_db"] = speaker_spread.get(ln.get("speaker"))
    audible = [ln for ln in lines if not ln["sunyi"]]
    ref_db = (statistics.median(ln["rms_aktif_db"] for ln in audible)
              if audible else None)
    spread = (max(ln["rms_aktif_db"] for ln in audible)
              - min(ln["rms_aktif_db"] for ln in audible)) if len(audible) > 1 else 0.0

    # --- rekomendasi per baris -------------------------------------------
    for ln in lines:
        flags: list[str] = []
        ln["deviasi_db"] = (ln["rms_aktif_db"] - ref_db
                            if ref_db is not None and not ln["sunyi"] else None)
        if ln["sunyi"]:
            flags.append("SUNYI/HILANG")
            ln["gain_db"] = None
        else:
            if ln["deviasi_db"] < -SPREAD_TARGET_DB / 2:
                flags.append("TERLALU PELAN")
            elif ln["deviasi_db"] > SPREAD_TARGET_DB / 2:
                flags.append("TERLALU KERAS")
            # deviasi < 0,3 dB = derau ukur, jangan koreksi
            gain = (0.0 if abs(ln["deviasi_db"]) < 0.3 else
                    max(-GAIN_MAKS_DB, min(GAIN_MAKS_DB, -ln["deviasi_db"])))
            if abs(ln["deviasi_db"]) > GAIN_MAKS_DB:
                flags.append(f"gain dibatasi {GAIN_MAKS_DB:.0f} dB (butuh {-ln['deviasi_db']:+.1f} dB): rekam/generate ulang baris")
            if gain > 0 and ln["peak_db"] + gain > PEAK_BATAS_DB:
                gain = PEAK_BATAS_DB - ln["peak_db"]
                flags.append("GAIN TERPOTONG BATAS PEAK -1 dBFS (perlu limiter/kompresi)")
            ln["gain_db"] = round(gain, 1)
        if ln["peak_db"] >= 0.0:
            flags.append("PEAK >= 0 dBFS (clipping)")
        elif ln["peak_db"] > -0.3:
            flags.append("peak panas > -0,3 dBFS (cek true peak)")

        ln["atempo"] = 1.0
        ln["atempo_butuh"] = None
        if ln["wpm"] is not None and not ln["sunyi"]:
            if ln["wpm"] < wpm_min:
                flags.append("TERLALU LAMBAT")
            elif ln["wpm"] > wpm_max:
                flags.append("TERLALU CEPAT")
            # atempo hanya untuk membawa baris MASUK rentang genre,
            # bukan memaksa semua baris persis ke target (churn tak perlu)
            if ln["wpm"] > wpm_max:
                butuh = ln["wpm"] / wpm_max
            elif ln["wpm"] < wpm_min:
                butuh = ln["wpm"] / wpm_min
            else:
                butuh = 1.0
            ln["atempo_butuh"] = round(butuh, 3)
            if ln["emosional"]:
                if abs(butuh - 1.0) > 0.02:
                    flags.append("emosional: atempo dikecualikan")
            elif abs(butuh - 1.0) > 0.01:
                ln["atempo"] = max(ATEMPO_MIN, min(ATEMPO_MAKS, butuh))
                if abs(butuh - 1.0) > STRETCH_TULIS_ULANG:
                    flags.append("stretch >10%: TULIS ULANG TEKS, jangan paksa atempo")
        ln["tanda"] = flags

    # beda tetangga maks 0,2x: ratakan maju-mundur sampai stabil
    for _ in range(len(lines) + 2):
        changed = False
        for i in range(1, len(lines)):
            if lines[i]["emosional"]:
                continue  # baris emosional tidak digeser perataan tetangga
            prev, cur = lines[i - 1]["atempo"], lines[i]["atempo"]
            if cur - prev > ATEMPO_BEDA_TETANGGA:
                lines[i]["atempo"] = prev + ATEMPO_BEDA_TETANGGA
                changed = True
            elif prev - cur > ATEMPO_BEDA_TETANGGA:
                lines[i]["atempo"] = prev - ATEMPO_BEDA_TETANGGA
                changed = True
        if not changed:
            break
    for ln in lines:
        ln["atempo"] = round(max(ATEMPO_MIN, min(ATEMPO_MAKS, ln["atempo"])), 3)

    # --- vonis -------------------------------------------------------------
    gagal, peringatan = [], []
    if any(ln["sunyi"] for ln in lines):
        gagal.append("baris sunyi/hilang: " +
                     ", ".join(ln["id"] for ln in lines if ln["sunyi"]))
    if spread > SPREAD_GAGAL_DB:
        gagal.append(f"spread {spread:.1f} dB > {SPREAD_GAGAL_DB:.0f} dB")
    elif spread > SPREAD_TARGET_DB:
        peringatan.append(f"spread {spread:.1f} dB > target {SPREAD_TARGET_DB} dB")
    if any(ln["peak_db"] >= 0.0 for ln in lines):
        gagal.append("peak >= 0 dBFS (clipping)")
    elif any(ln["peak_db"] > -0.3 for ln in lines):
        peringatan.append("peak panas > -0,3 dBFS di: " +
                          ", ".join(ln["id"] for ln in lines if ln["peak_db"] > -0.3))
    for ln in lines:
        if any(t.startswith(("TERLALU LAMBAT", "TERLALU CEPAT", "GAIN TERPOTONG"))
               for t in ln["tanda"]):
            peringatan.append(f"{ln['id']}: {'; '.join(ln['tanda'])}")
    vonis = "GAGAL" if gagal else ("PERINGATAN" if peringatan else "LULOS")

    wpms = [ln["wpm"] for ln in lines if ln["wpm"] is not None]
    report = {
        "file": str(media), "durasi_detik": round(duration, 2), "mode": mode,
        "genre": args.genre, "target_wpm": target_wpm,
        "rentang_wpm": [wpm_min, wpm_max],
        "referensi_level_db": round(ref_db, 2) if ref_db is not None else None,
        "spread_db": round(spread, 2), "spread_target_db": SPREAD_TARGET_DB,
        "wpm_median": round(statistics.median(wpms), 1) if wpms else None,
        "vonis": vonis, "gagal": gagal, "peringatan": peringatan,
        "baris": [{
            "id": ln["id"], "teks": ln["teks"],
            "start": round(ln["start"], 2), "end": round(ln["end"], 2),
            "durasi": round(ln["durasi"], 2), "kata": ln["kata"],
            "wpm": round(ln["wpm"], 1) if ln["wpm"] is not None else None,
            "rms_db": None if ln["rms_db"] == -math.inf else round(ln["rms_db"], 2),
            "rms_aktif_db": None if ln["rms_aktif_db"] == -math.inf else round(ln["rms_aktif_db"], 2),
            "peak_db": None if ln["peak_db"] == -math.inf else round(ln["peak_db"], 2),
            "deviasi_db": round(ln["deviasi_db"], 2) if ln["deviasi_db"] is not None else None,
            "gain_koreksi_db": ln["gain_db"],
            "atempo_rekomendasi": ln["atempo"],
            "atempo_butuh": ln["atempo_butuh"],
            "emosional": ln["emosional"],
            "timing_perkiraan": ln["timing_perkiraan"],
            "tanda": ln["tanda"],
        } for ln in lines],
    }

    out_prefix = Path(args.out).expanduser()
    out_prefix.parent.mkdir(parents=True, exist_ok=True)
    md_path = out_prefix.with_suffix(".md")
    json_path = out_prefix.with_suffix(".json")
    json_path.write_text(json.dumps(report, ensure_ascii=False, indent=2),
                         encoding="utf-8")

    md = [f"# Voice Report — {media.name}", "",
          f"- File: `{media}` ({duration:.2f} dtk) · mode: {mode}",
          f"- Genre: {args.genre} · target {target_wpm:.0f} kata/menit "
          f"(rentang {wpm_min:.0f}–{wpm_max:.0f})",
          f"- Level referensi (median RMS aktif): {fmt_db(ref_db)} dBFS · "
          f"**spread antar-baris: {spread:.1f} dB** (target ≤ {SPREAD_TARGET_DB} dB)",
          f"- Kata/menit median: "
          f"{report['wpm_median'] if report['wpm_median'] is not None else '—'}",
          f"- **Vonis: {vonis}**", ""]
    for g in gagal:
        md.append(f"- ❌ GAGAL: {g}")
    for p in peringatan:
        md.append(f"- ⚠️ PERINGATAN: {p}")
    md += ["", "| ID | Waktu | Durasi | Kata | Kata/mnt | RMS aktif | Peak | "
           "Deviasi | Gain koreksi | atempo | Tanda |",
           "|---|---|---|---|---|---|---|---|---|---|---|"]
    for ln in lines:
        md.append(
            f"| {ln['id']} | {ln['start']:.2f}–{ln['end']:.2f} | "
            f"{ln['durasi']:.2f} dtk | {ln['kata'] or '—'} | "
            f"{ln['wpm']:.0f} | " if ln["wpm"] is not None else
            f"| {ln['id']} | {ln['start']:.2f}–{ln['end']:.2f} | "
            f"{ln['durasi']:.2f} dtk | — | — | ")
        md[-1] += (f"{fmt_db(ln['rms_aktif_db'])} dBFS | {fmt_db(ln['peak_db'])} dBFS | "
                   f"{ln['deviasi_db']:+.1f} dB | " if ln["deviasi_db"] is not None else
                   f"{fmt_db(ln['rms_aktif_db'])} dBFS | {fmt_db(ln['peak_db'])} dBFS | — | ")
        md[-1] += (f"{ln['gain_db']:+.1f} dB | {ln['atempo']:.2f}× | "
                   f"{'; '.join(ln['tanda']) or 'ok'} |" if ln["gain_db"] is not None else
                   f"— | {ln['atempo']:.2f}× | {'; '.join(ln['tanda']) or 'ok'} |")
    md += ["", "Catatan: RMS aktif = frame 20 ms di atas "
           f"{args.silence_db:.0f} dBFS; gain membawa baris ke level referensi "
           "(median), terpotong bila peak melewati -1 dBFS. atempo dibatasi "
           "0,92–1,25×, beda tetangga ≤0,2×, baris emosional dikecualikan; "
           "kebutuhan stretch >10% = tulis ulang teks (skill 18.2.4). "
           "Pada mix bermusik level memuat musik; untuk gain murni ukur stem narasi.",
           ""]
    md_path.write_text("\n".join(md), encoding="utf-8")

    print(f"{vonis}: spread {spread:.1f} dB (target ≤{SPREAD_TARGET_DB}), "
          f"{len(lines)} baris, referensi {fmt_db(ref_db)} dBFS")
    for g in gagal:
        print(f"  ❌ {g}")
    for p in peringatan:
        print(f"  ⚠️ {p}")
    print(f"Laporan: {md_path} + {json_path}")
    return 1 if vonis == "GAGAL" else 0


if __name__ == "__main__":
    sys.exit(main())
