#!/usr/bin/env python3
"""Motion index: ukur tempo gerak video secara terukur dan dapat diulang.

Definisi resmi repo (satu angka, jangan ditafsir lain):
  - video di-sampling 12 fps, di-scale ke 160x90 grayscale;
  - motion index satu pasangan frame = rata-rata selisih absolut
    nilai abu antar-frame (mean absolute difference), skala 0-255
    tingkat abu. 0 = frame identik; makin besar makin banyak gerak
    dan/atau perubahan gambar (termasuk potongan scene);
  - motion index klip/film = rata-rata nilai pasangan frame di
    rentang itu; median dan persentase frame di atas ambang ikut
    dilaporkan agar satu ledakan sesaat tidak menipu rata-rata.

Ambang serial PAHLAWAN (dari distribusi Episode 1 yang disetujui
pemilik): klip keroyokan >= 18, klip tempur biasa >= 15. Klip
emosi/pendaratan/penutup memang di bawah itu dan bukan kegagalan;
ambang hanya berlaku untuk klip yang ditandai keroyokan/tempur.

Kalibrasi pada film Episode 1 (versi smooth, 119,5 dtk):
rata-rata keseluruhan 15,95; per 10 detik: 18,28 / 24,17 / 16,93 /
10,19 / 16,37 / 15,14 / 17,74 / 11,08 / 15,78 / 17,90 / 17,59 /
9,84. Segmen keroyokan tercepat (10-20 dtk) 24,17, sejalan dengan
pengukuran ad-hoc lama 24,58 untuk Klip 2 sebelum penghalusan
transisi. Referensi aksi cepat pemilik terukur 28,08 dengan
definisi yang sama.

Hanya stdlib + ffmpeg/ffprobe. Contoh:
  python3 tools/motion_index.py film.mp4
  python3 tools/motion_index.py klip.mp4 --segment 10 --json
  python3 tools/motion_index.py klip.mp4 --min 18   # exit 1 bila di bawah
"""
from __future__ import annotations

import argparse
import json
import statistics
import subprocess
import sys
from pathlib import Path

FPS = 12
W, H = 160, 90
AMBANG_KEROYOKAN = 18.0
AMBANG_TEMPUR = 15.0


def probe_duration(path: Path) -> float:
    p = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", str(path)], capture_output=True, text=True)
    if p.returncode != 0:
        raise SystemExit(f"ffprobe gagal untuk {path}: {p.stderr.strip()}")
    return float(p.stdout.strip())


def frame_diffs(path: Path, start: float = 0.0, duration: float | None = None) -> list[float]:
    """Daftar mean-abs-diff per pasangan frame hasil sampling 12 fps."""
    cmd = ["ffmpeg", "-v", "error", "-nostdin"]
    if start:
        cmd += ["-ss", f"{start:.3f}"]
    cmd += ["-i", str(path)]
    if duration:
        cmd += ["-t", f"{duration:.3f}"]
    cmd += ["-an", "-vf", f"fps={FPS},scale={W}:{H},format=gray",
            "-f", "rawvideo", "-"]
    proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    size = W * H
    prev: bytes | None = None
    vals: list[float] = []
    assert proc.stdout is not None
    while True:
        frame = proc.stdout.read(size)
        if len(frame) < size:
            break
        if prev is not None:
            vals.append(sum(abs(a - b) for a, b in zip(frame, prev)) / size)
        prev = frame
    err = proc.stderr.read().decode(errors="replace") if proc.stderr else ""
    if proc.wait() != 0:
        raise SystemExit(f"ffmpeg gagal membaca {path}: {err.strip()[-300:]}")
    return vals


def summarize(vals: list[float]) -> dict:
    if not vals:
        return {"frames": 0, "mean": None, "median": None,
                "pct_above_15": None, "pct_above_5": None, "max": None}
    return {
        "frames": len(vals),
        "mean": round(statistics.mean(vals), 2),
        "median": round(statistics.median(vals), 2),
        "pct_above_15": round(100 * sum(1 for v in vals if v > 15) / len(vals), 1),
        "pct_above_5": round(100 * sum(1 for v in vals if v > 5) / len(vals), 1),
        "max": round(max(vals), 2),
    }


def measure(path: Path, segment: float = 10.0) -> dict:
    """Ukur satu file: ringkasan total + per segmen `segment` detik."""
    dur = probe_duration(path)
    vals = frame_diffs(path)
    per = max(1, round(segment * FPS))
    segments = []
    for i in range(0, len(vals), per):
        seg = vals[i:i + per]
        if not seg:
            continue
        s = summarize(seg)
        s["start_s"] = round(i / FPS, 2)
        s["end_s"] = round(min(dur, (i + len(seg)) / FPS), 2)
        segments.append(s)
    return {"file": str(path), "duration_s": round(dur, 3),
            "definition": f"mean abs diff grayscale {W}x{H} @ {FPS} fps, skala 0-255",
            "overall": summarize(vals), "segments": segments}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        description="Motion index video (beda-frame 12 fps 160x90 grayscale, skala 0-255).",
        epilog="Ambang serial: keroyokan >= 18, tempur biasa >= 15.")
    ap.add_argument("video", nargs="+", type=Path)
    ap.add_argument("--segment", type=float, default=10.0,
                    help="panjang segmen laporan dalam detik (default 10)")
    ap.add_argument("--min", type=float, default=None,
                    help="exit 1 bila motion rata-rata file di bawah nilai ini")
    ap.add_argument("--json", action="store_true", help="keluaran JSON")
    args = ap.parse_args(argv)

    results = []
    gagal = False
    for path in args.video:
        if not path.is_file():
            print(f"File tidak ditemukan: {path}", file=sys.stderr)
            return 2
        r = measure(path, args.segment)
        results.append(r)
        if args.min is not None and (r["overall"]["mean"] or 0) < args.min:
            gagal = True
    if args.json:
        print(json.dumps(results, indent=2, ensure_ascii=False))
    else:
        for r in results:
            o = r["overall"]
            print(f"{Path(r['file']).name}: durasi {r['duration_s']:.2f} dtk, "
                  f"motion rata-rata {o['mean']}, median {o['median']}, "
                  f"{o['pct_above_15']}% frame >15, {o['pct_above_5']}% frame >5")
            for s in r["segments"]:
                print(f"  {s['start_s']:6.1f}-{s['end_s']:6.1f} dtk: "
                      f"rata-rata {s['mean']:6.2f}  median {s['median']:6.2f}  "
                      f">15: {s['pct_above_15']}%")
            if args.min is not None:
                status = "LULOS" if (o["mean"] or 0) >= args.min else "GAGAL"
                print(f"  ambang >= {args.min:g}: {status}")
    return 1 if gagal else 0


if __name__ == "__main__":
    sys.exit(main())
