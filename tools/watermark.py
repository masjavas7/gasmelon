#!/usr/bin/env python3
"""Watermark dua baris terkunci Sang Pahlawan + kredit situs-pemilik.

Spesifikasi pemilik (terbukti Ep.7, basis lebar frame 720px):
  baris 1: "gasmelon" Noto Sans Bold 30px, putih alpha 0,75
  baris 2: "https://situs-pemilik.example/" Noto Sans Regular 19px,
           putih alpha 0,58
  posisi kanan bawah, margin kanan 24px, bayangan hitam halus +
  border tipis agar terbaca di adegan gelap maupun terang.
Semua ukuran diskalakan proporsional terhadap lebar frame
(faktor = lebar/720) agar identik di 4:5, 9:16, dan 16:9.

CLI mandiri untuk satu video (audio disalin apa adanya):
  python3 tools/watermark.py film-bersih.mp4 film-watermark.mp4
  python3 tools/watermark.py in.mp4 out.mp4 --teks gasmelon \
      --kredit https://situs-pemilik.example/

rakit_episode.py mengimpor fungsi filter dari modul ini agar
spesifikasi tidak terduplikasi. Hanya stdlib + ffmpeg/ffprobe.
"""
from __future__ import annotations

import argparse
import subprocess
import sys
import tempfile
from pathlib import Path

BASE_WIDTH = 720
MAIN_TEXT = "facebook.com/masjavas"
CREDIT_TEXT = "https://lajutube.my.id/"
MAIN_SIZE, CREDIT_SIZE = 30, 19
MAIN_ALPHA, CREDIT_ALPHA = 0.75, 0.58
MARGIN_X, MARGIN_BOTTOM, LINE_GAP = 24, 20, 8

_FONT_CANDIDATES = {
    "bold": ["/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf",
             "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"],
    "regular": ["/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf",
                "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"],
}


def font_path(weight: str) -> str | None:
    for cand in _FONT_CANDIDATES[weight]:
        if Path(cand).exists():
            return cand
    return None


def watermark_sizes(width: int) -> dict:
    """Ukuran/margin proporsional untuk lebar frame tertentu."""
    s = width / BASE_WIDTH
    return {
        "scale": s,
        "main_size": max(10, round(MAIN_SIZE * s)),
        "credit_size": max(8, round(CREDIT_SIZE * s)),
        "margin_x": max(8, round(MARGIN_X * s)),
        "margin_bottom": max(8, round(MARGIN_BOTTOM * s)),
        "line_gap": max(2, round(LINE_GAP * s)),
        "border_w": max(1, round(1 * s)),
        "shadow": max(1, round(2 * s)),
    }


def _drawtext(textfile: Path, weight: str, size: int, alpha: float,
              sizes: dict, y_expr: str) -> str:
    font = font_path(weight)
    font_part = f"fontfile={font}:" if font else ""
    return (
        f"drawtext={font_part}textfile={textfile}:fontsize={size}:"
        f"fontcolor=white@{alpha:g}:borderw={sizes['border_w']}:"
        f"bordercolor=black@0.35:shadowcolor=black@0.65:"
        f"shadowx={sizes['shadow']}:shadowy={sizes['shadow']}:"
        f"x=w-tw-{sizes['margin_x']}:y={y_expr}")


def watermark_filters(tmpdir: Path, width: int, main_text: str = MAIN_TEXT,
                      credit_text: str | None = CREDIT_TEXT) -> list[str]:
    """Daftar filter drawtext watermark; teks lewat textfile (aman ':')."""
    sizes = watermark_sizes(width)
    filters = []
    credit_h = sizes["credit_size"] if credit_text else 0
    gap = sizes["line_gap"] if credit_text else 0
    main_bottom = sizes["margin_bottom"] + credit_h + gap
    tf_main = Path(tmpdir) / "watermark-main.txt"
    tf_main.write_text(main_text, encoding="utf-8")
    filters.append(_drawtext(tf_main, "bold", sizes["main_size"],
                             MAIN_ALPHA, sizes,
                             f"h-th-{main_bottom}"))
    if credit_text:
        tf_credit = Path(tmpdir) / "watermark-credit.txt"
        tf_credit.write_text(credit_text, encoding="utf-8")
        filters.append(_drawtext(tf_credit, "regular",
                                 sizes["credit_size"], CREDIT_ALPHA,
                                 sizes, f"h-th-{sizes['margin_bottom']}"))
    return filters


def probe_size(path: Path) -> tuple[int, int]:
    p = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0",
         "-show_entries", "stream=width,height", "-of", "csv=p=0",
         str(path)], capture_output=True, text=True)
    if p.returncode != 0 or not p.stdout.strip():
        raise SystemExit(f"ffprobe gagal untuk {path}: {p.stderr.strip()}")
    w, h = p.stdout.strip().split(",")[:2]
    return int(w), int(h)


def apply_watermark(src: Path, dst: Path, main_text: str = MAIN_TEXT,
                    credit_text: str | None = CREDIT_TEXT,
                    crf: int = 18, preset: str = "medium") -> tuple[int, int]:
    width, height = probe_size(src)
    with tempfile.TemporaryDirectory(prefix="watermark-") as td:
        vf = ",".join(watermark_filters(Path(td), width, main_text,
                                        credit_text))
        cmd = ["ffmpeg", "-y", "-v", "error", "-nostdin", "-i", str(src),
               "-vf", vf, "-c:v", "libx264", "-crf", str(crf),
               "-preset", preset, "-pix_fmt", "yuv420p",
               "-c:a", "copy", "-movflags", "+faststart", str(dst)]
        p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode != 0:
        raise SystemExit(f"ffmpeg watermark gagal:\n{p.stderr[-2000:]}")
    return width, height


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        description="Watermark dua baris gasmelon + kredit situs-pemilik "
                    "(proporsional lebar frame, kanan bawah).")
    ap.add_argument("input", type=Path)
    ap.add_argument("output", type=Path)
    ap.add_argument("--teks", "--watermark", dest="teks", default=MAIN_TEXT,
                    help=f"baris utama bold (default {MAIN_TEXT!r})")
    ap.add_argument("--kredit", default=CREDIT_TEXT,
                    help=f"baris kredit kecil (default {CREDIT_TEXT!r})")
    ap.add_argument("--tanpa-kredit", action="store_true")
    ap.add_argument("--crf", type=int, default=18)
    ap.add_argument("--preset", default="medium")
    args = ap.parse_args(argv)
    if not args.input.is_file():
        print(f"File tidak ditemukan: {args.input}", file=sys.stderr)
        return 2
    w, h = apply_watermark(args.input, args.output, args.teks,
                           None if args.tanpa_kredit else args.kredit,
                           crf=args.crf, preset=args.preset)
    sizes = watermark_sizes(w)
    print(f"Watermark selesai: {args.output} ({w}x{h}, teks "
          f"{sizes['main_size']}px/{sizes['credit_size']}px)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
