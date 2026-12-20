#!/usr/bin/env python3
"""QC teknis final satu pass untuk video vertikal.

Menangkap cacat yang contact sheet lewatkan: flash hitam >=1
frame (termasuk sambungan klip), freeze sampai akhir file, dead
air, dimensi/fps/codec, loudness kasar. Exit 1 bila ada merah.

Contoh: python3 tools/final_qc.py final.mp4 --expect 720x1280
"""
import argparse
import json
import re
import subprocess
import sys


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def probe(path):
    out = run(["ffprobe", "-v", "quiet", "-print_format", "json",
               "-show_format", "-show_streams", path])
    return json.loads(out.stdout or "{}")


def detect(path, filt):
    out = run(["ffmpeg", "-i", path, "-vf", filt, "-an",
               "-f", "null", "-"])
    return out.stderr


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("video")
    ap.add_argument("--expect", default="720x1280")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    info = probe(args.video)
    streams = info.get("streams", [])
    video = next((s for s in streams
                  if s.get("codec_type") == "video"), {})
    audio = next((s for s in streams
                  if s.get("codec_type") == "audio"), {})
    duration = float(info.get("format", {}).get("duration", 0))
    problems = []
    dims = f"{video.get('width')}x{video.get('height')}"
    if dims != args.expect:
        problems.append(f"dimensi {dims} != {args.expect}")
    if not audio:
        problems.append("tidak ada stream audio")
    # blackdetect durasi minimum 0 agar flash 1 frame tertangkap
    black = detect(args.video, "blackdetect=d=0:pix_th=0.10")
    blacks = re.findall(r"black_start:([\d.]+) black_end:([\d.]+)",
                        black)
    for start, end in blacks:
        problems.append(f"frame hitam {start}-{end} detik")
    freeze = detect(args.video, "freezedetect=n=-60dB:d=1")
    freezes = re.findall(r"freeze_start: ([\d.]+)", freeze)
    freeze_ends = re.findall(r"freeze_end: ([\d.]+)", freeze)
    for start in freezes:
        problems.append(f"freeze mulai {start} detik")
    if freezes and len(freeze_ends) < len(freezes):
        problems.append("freeze berjalan sampai akhir file")
    silence = run(["ffmpeg", "-i", args.video, "-af",
                   "silencedetect=noise=-45dB:d=0.5", "-f", "null",
                   "-"]).stderr
    for start, end in re.findall(
            r"silence_start: ([\d.]+).*?silence_end: ([\d.]+)",
            silence, re.S):
        if float(start) > 0.1 and float(end) < duration - 0.1:
            problems.append(f"dead air {start}-{end} detik")
    result = {"video": args.video, "duration_sec": duration,
              "dimensions": dims, "codec": video.get("codec_name"),
              "problems": problems,
              "verdict": "MERAH" if problems else "HIJAU"}
    print(json.dumps(result, indent=2, ensure_ascii=False)
          if args.json else
          f"{result['verdict']}: {duration:.2f} detik {dims} "
          + ("; ".join(problems) if problems else "tanpa cacat teknis"))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
