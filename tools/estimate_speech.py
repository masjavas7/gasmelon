#!/usr/bin/env python3
"""Estimasi durasi tuturan Bahasa Indonesia dari suku kata + jeda.

Pakai: python3 tools/estimate_speech.py "Kopinya belum saya bayar."
       [--delivery deadpan] [--window 2.0] [--json]
       python3 tools/estimate_speech.py --file baris.txt
Keluar 1 bila --window diberikan dan estimasi melebihinya.
Angka rate adalah hipotesis kerja; kalibrasi dari pilot generator sendiri.
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from manifest_lib import estimate_speech  # noqa: E402


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("text", nargs="*", help="teks tuturan")
    ap.add_argument("--file", help="baca teks dari file")
    ap.add_argument("--delivery", default="normal",
                    help="pelan/deadpan/normal/cepat/teriak/berbisik/narasi/emosional")
    ap.add_argument("--window", type=float,
                    help="jendela detik tersedia; gagal bila estimasi melebihi")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    text = Path(args.file).read_text(encoding="utf-8") if args.file \
        else " ".join(args.text)
    if not text.strip():
        ap.error("teks kosong")
    est = estimate_speech(text.strip(), args.delivery)
    fits = args.window is None or est["seconds"] <= args.window
    if args.json:
        print(json.dumps({**est, "window_sec": args.window, "fits": fits},
                         ensure_ascii=False, indent=2))
    else:
        print(f"{est['words']} kata, {est['syllables']} suku kata, "
              f"delivery {args.delivery} ({est['rate_syllables_per_sec']} suku/dtk), "
              f"jeda {est['pause_sec']}s -> estimasi {est['seconds']}s")
        if args.window is not None:
            print(f"jendela {args.window:g}s: {'MUAT' if fits else 'TIDAK MUAT'}")
    return 0 if fits else 1


if __name__ == "__main__":
    raise SystemExit(main())
