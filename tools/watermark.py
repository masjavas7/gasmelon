#!/usr/bin/env python3
"""Watermark dua baris dari brand PROYEK (inti default brand null).

Inti repo tidak membawa brand pemilik mana pun: tanpa brand,
tidak ada watermark. Brand datang dari manifest proyek
(``project.brand`` = null | {name, watermark_text, credit_text,
url}) atau argumen CLI eksplisit; profil pemilik terpisah ada di
``examples/owner-profile.example.json``. Placeholder contoh
("NamaBrandAnda" dsb.) ditolak: placeholder tidak boleh lolos render.

Spesifikasi visual (basis lebar frame 720px):
  baris 1: watermark_text/name, Noto Sans Bold 30px, putih alpha 0,75
  baris 2: credit_text/url, Noto Sans Regular 19px, putih alpha 0,58
  posisi kanan bawah, margin kanan 24px, bayangan hitam halus +
  border tipis agar terbaca di adegan gelap maupun terang.
Semua ukuran diskalakan proporsional terhadap lebar frame
(faktor = lebar/720) agar identik di 4:5, 9:16, dan 16:9.

CLI mandiri untuk satu video (audio disalin apa adanya):
  python3 tools/watermark.py in.mp4 out.mp4 --manifest manifest.json
  python3 tools/watermark.py in.mp4 out.mp4 --teks NamaBrand \
      --kredit https://brand.example/
  (tanpa brand: keluaran disalin tanpa watermark, berlabel jelas)

rakit_episode.py mengimpor fungsi filter dari modul ini agar
spesifikasi tidak terduplikasi. Hanya stdlib + ffmpeg/ffprobe.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path

BASE_WIDTH = 720
# Default inti: brand null = tanpa watermark/kredit. Jangan isi
# konstanta ini dengan brand pemilik; brand milik proyek/pemilik.
MAIN_TEXT = None
CREDIT_TEXT = None
_PLACEHOLDERS = {"namabrandanda", "nama brand anda", "yourbrand",
                 "your brand", "brandanda", "contohbrand"}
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


def is_placeholder(text) -> bool:
    """Teks brand placeholder contoh yang belum diganti pemilik."""
    if not text:
        return False
    t = str(text).strip().lower()
    return (t in _PLACEHOLDERS or "namabrandanda" in t.replace(" ", "")
            or "contoh.invalid" in t
            or (t.startswith("<") and t.endswith(">")))


def brand_from_manifest(manifest) -> tuple[str | None, str | None]:
    """(watermark_text, credit_text) dari project.brand; null -> None."""
    brand = ((manifest or {}).get("project") or {}).get("brand")
    if not brand:
        return None, None
    main = brand.get("watermark_text") or brand.get("name")
    credit = brand.get("credit_text") or brand.get("url")
    return main or None, credit or None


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


def watermark_filters(tmpdir: Path, width: int,
                      main_text: str | None = MAIN_TEXT,
                      credit_text: str | None = CREDIT_TEXT) -> list[str]:
    """Daftar filter drawtext watermark; teks lewat textfile (aman ':').

    Brand null (main_text dan credit_text kosong) = daftar kosong:
    tidak ada watermark yang dirender.
    """
    for text in (main_text, credit_text):
        if is_placeholder(text):
            raise ValueError(
                f"brand placeholder {text!r} belum diganti brand "
                "proyek; placeholder tidak lolos render")
    if not main_text and not credit_text:
        return []
    sizes = watermark_sizes(width)
    filters = []
    if main_text:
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


def apply_watermark(src: Path, dst: Path,
                    main_text: str | None = MAIN_TEXT,
                    credit_text: str | None = CREDIT_TEXT,
                    crf: int = 18, preset: str = "medium") -> tuple[int, int]:
    width, height = probe_size(src)
    with tempfile.TemporaryDirectory(prefix="watermark-") as td:
        filters = watermark_filters(Path(td), width, main_text,
                                    credit_text)
        if not filters:
            # Brand null: salin tanpa watermark (stream copy).
            cmd = ["ffmpeg", "-y", "-v", "error", "-nostdin",
                   "-i", str(src), "-c", "copy",
                   "-movflags", "+faststart", str(dst)]
        else:
            cmd = ["ffmpeg", "-y", "-v", "error", "-nostdin",
                   "-i", str(src), "-vf", ",".join(filters),
                   "-c:v", "libx264", "-crf", str(crf),
                   "-preset", preset, "-pix_fmt", "yuv420p",
                   "-c:a", "copy", "-movflags", "+faststart", str(dst)]
        p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode != 0:
        raise SystemExit(f"ffmpeg watermark gagal:\n{p.stderr[-2000:]}")
    return width, height


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        description="Watermark dua baris dari brand proyek "
                    "(project.brand manifest / argumen; default brand "
                    "null = tanpa watermark).")
    ap.add_argument("input", type=Path)
    ap.add_argument("output", type=Path)
    ap.add_argument("--manifest", type=Path, default=None,
                    help="manifest.json; brand dari project.brand")
    ap.add_argument("--teks", "--watermark", dest="teks", default=None,
                    help="baris utama bold (menimpa manifest)")
    ap.add_argument("--kredit", default=None,
                    help="baris kredit kecil (menimpa manifest)")
    ap.add_argument("--tanpa-kredit", action="store_true")
    ap.add_argument("--crf", type=int, default=18)
    ap.add_argument("--preset", default="medium")
    args = ap.parse_args(argv)
    if not args.input.is_file():
        print(f"File tidak ditemukan: {args.input}", file=sys.stderr)
        return 2
    main_text = credit_text = None
    if args.manifest:
        try:
            manifest = json.loads(
                args.manifest.read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            print(f"Manifest tidak terbaca: {exc}", file=sys.stderr)
            return 2
        main_text, credit_text = brand_from_manifest(manifest)
    if args.teks is not None:
        main_text = args.teks or None
    if args.kredit is not None:
        credit_text = args.kredit or None
    if args.tanpa_kredit:
        credit_text = None
    try:
        w, h = apply_watermark(args.input, args.output, main_text,
                               credit_text, crf=args.crf,
                               preset=args.preset)
    except ValueError as exc:
        print(f"DITOLAK: {exc}", file=sys.stderr)
        return 1
    if not main_text and not credit_text:
        print(f"Brand null: {args.output} disalin TANPA watermark "
              f"({w}x{h}). Isi project.brand di manifest atau beri "
              "--teks/--kredit untuk watermark brand proyek.")
    else:
        sizes = watermark_sizes(w)
        print(f"Watermark selesai: {args.output} ({w}x{h}, teks "
              f"{sizes['main_size']}px/{sizes['credit_size']}px)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
