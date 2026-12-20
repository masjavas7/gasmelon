#!/usr/bin/env python3
"""Contact sheet bertimecode dari video memakai ffmpeg (tile frame).

Pakai: python3 tools/contact_sheet.py KLIP.mp4 KELUARAN.jpg
       [--frames 12] [--cols 4] [--width 270]
Frame diambil merata sepanjang durasi; tiap frame diberi label timecode
agar QC entrance/kontak/identitas punya bukti bertimestamp.
Keluar 0 sukses, 1 gagal (ffmpeg/ffprobe tidak ada, video tak terbaca).
"""
import argparse
import shutil
import subprocess
import sys
from pathlib import Path

FONT_CANDIDATES = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
]


def probe_duration(video):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", str(video)],
        capture_output=True, text=True)
    if out.returncode != 0:
        raise RuntimeError(f"ffprobe gagal: {out.stderr.strip()}")
    return float(out.stdout.strip())


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("video")
    ap.add_argument("output")
    ap.add_argument("--frames", type=int, default=12)
    ap.add_argument("--cols", type=int, default=4)
    ap.add_argument("--width", type=int, default=270, help="lebar tiap frame px")
    args = ap.parse_args()
    if args.frames < 1 or args.cols < 1:
        ap.error("--frames dan --cols harus >= 1")
    for tool in ("ffmpeg", "ffprobe"):
        if not shutil.which(tool):
            print(f"GAGAL: {tool} tidak ditemukan di PATH", file=sys.stderr)
            return 1
    video, output = Path(args.video), Path(args.output)
    if not video.is_file():
        print(f"GAGAL: video tidak ada: {video}", file=sys.stderr)
        return 1
    try:
        duration = probe_duration(video)
    except (RuntimeError, ValueError) as exc:
        print(f"GAGAL: {exc}", file=sys.stderr)
        return 1
    if duration <= 0:
        print("GAGAL: durasi video nol", file=sys.stderr)
        return 1
    rows = (args.frames + args.cols - 1) // args.cols
    fps = args.frames / duration
    filters = [f"fps={fps:.6f}", f"scale={args.width}:-2"]
    font = next((f for f in FONT_CANDIDATES if Path(f).is_file()), None)
    if font:
        filters.append(
            f"drawtext=fontfile={font}:text='%{{pts\\:hms}}':fontsize=20:"
            "fontcolor=white:box=1:boxcolor=black@0.6:boxborderw=4:x=6:y=6")
    filters.append(f"tile={args.cols}x{rows}:margin=4:padding=4")
    output.parent.mkdir(parents=True, exist_ok=True)
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", str(video),
           "-vf", ",".join(filters), "-frames:v", "1", str(output)]
    run = subprocess.run(cmd, capture_output=True, text=True)
    if run.returncode != 0 or not output.is_file():
        print(f"GAGAL: ffmpeg: {run.stderr.strip()}", file=sys.stderr)
        return 1
    print(f"OK: {output} ({args.frames} frame, {args.cols}x{rows}, "
          f"durasi {duration:.2f}s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
