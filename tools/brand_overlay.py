#!/usr/bin/env python3
"""Overlay brand proyek: watermark pill kaca + kartu kredit.

Inti repo default brand null: tool ini tidak membawa nama, URL,
judul, atau teks promosi pemilik mana pun. Brand datang dari
manifest proyek (``project.brand`` = null | {name, watermark_text,
credit_text, url}) atau argumen CLI eksplisit; profil pemilik
terpisah: ``examples/owner-profile.example.json``. Brand null /
placeholder contoh ("NamaBrandAnda") ditolak (exit 1) — tidak ada
overlay yang difabrikasi diam-diam.

Standar desain: PNG alpha dirender Pillow, bukan drawtext mentah;
satu warna aksen, tipografi dua bobot, emblem geometris netral,
pill gelap translusen, margin safe-zone, fade in/out saat overlay.

Pakai:
  python3 tools/brand_overlay.py --manifest manifest.json [--outdir DIR]
  python3 tools/brand_overlay.py --name NamaBrand --url https://brand.example/
      [--title "JUDUL FILM"] [--subtitle "Subjudul"] [--credit-text "..."]
"""
import argparse
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

GOLD = (212, 175, 55)
WHITE = (244, 245, 247)
GREY = (160, 166, 178)
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
# Default inti: brand null. Jangan isi dengan brand pemilik.
MAIN_URL = None
CREDIT_URL = None


def _is_placeholder(text) -> bool:
    if not text:
        return False
    t = str(text).strip().lower()
    return ("namabrandanda" in t.replace(" ", "")
            or "contoh.invalid" in t
            or (t.startswith("<") and t.endswith(">")))


def _require_brand(*texts):
    """Tolak brand kosong/placeholder: overlay tidak difabrikasi."""
    present = [t for t in texts if t]
    if not present:
        raise ValueError(
            "brand null: tidak ada overlay untuk dirender. Isi "
            "project.brand di manifest atau beri --name/--url.")
    for t in present:
        if _is_placeholder(t):
            raise ValueError(
                f"brand placeholder {t!r} belum diganti brand "
                "proyek; placeholder tidak lolos render")


def font(path, size):
    return ImageFont.truetype(path, size)


def spaced(draw, xy, text, fnt, fill, spacing=3, anchor=None):
    x, y = xy
    widths = [draw.textlength(c, font=fnt) for c in text]
    total = sum(widths) + spacing * (len(text) - 1) if text else 0
    if anchor == "center":
        x -= total / 2
    for c, w in zip(text, widths):
        draw.text((x, y), c, font=fnt, fill=fill)
        x += w + spacing
    return total


def emblem(draw, cx, cy, r, gold=GOLD):
    """Emblem geometris netral (lingkaran + segitiga putar)."""
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=gold, width=3)
    draw.polygon([(cx - r * 0.28, cy - r * 0.42),
                  (cx - r * 0.28, cy + r * 0.42),
                  (cx + r * 0.45, cy)], fill=gold)


def watermark_png(path, name=None, url=None, credit_text=None):
    """Pill watermark brand proyek; name/url wajib dari brand."""
    _require_brand(name, url, credit_text)
    lines = [(name, SANS_B, 24, WHITE, 4),
             (url, SANS, 17, GREY, 0),
             (credit_text, SANS, 15, GOLD, 0)]
    lines = [ln for ln in lines if ln[0]]
    probe = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
    text_w = 0
    for text, fpath, size, _fill, spacing in lines:
        fnt = font(fpath, size)
        w = sum(probe.textlength(c, font=fnt) for c in text)
        w += spacing * max(0, len(text) - 1)
        text_w = max(text_w, w)
    width = int(92 + text_w + 24)
    height = 16 + sum(size + 6 for _t, _f, size, _c, _s in lines)
    img = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([1, 1, width - 2, height - 2], radius=18,
                        fill=(8, 10, 16, 165), outline=GOLD + (140,),
                        width=1)
    emblem(d, 48, height // 2, min(30, height // 2 - 8))
    y = 12
    for text, fpath, size, fill, spacing in lines:
        if spacing:
            spaced(d, (92, y), text, font(fpath, size), fill, spacing)
        else:
            d.text((93, y), text, font=font(fpath, size), fill=fill)
        y += size + 6
    img.save(path)
    return path


def credit_png(path, title=None, subtitle=None, credit_text=None,
               url=None, lines=None):
    """Kartu kredit akhir generik dari brand/judul proyek."""
    _require_brand(title, subtitle, credit_text, url,
                   *(lines or []))
    w, h = 1280, 720
    img = Image.new("RGB", (w, h), (5, 7, 13))
    px = img.load()
    for yy in range(h):
        t = yy / h
        for x in range(0, w, 4):
            glow = max(0.0, 1 - ((x - w / 2) ** 2
                                 + (yy - 300) ** 2) ** 0.5 / 620)
            c = (int(5 + 14 * glow + 6 * t), int(7 + 12 * glow + 5 * t),
                 int(13 + 18 * glow + 10 * t))
            for dx in range(4):
                if x + dx < w:
                    px[x + dx, yy] = c
    d = ImageDraw.Draw(img)
    emblem(d, w // 2, 168, 54)
    y = 248
    if title:
        spaced(d, (w // 2, y), title, font(SERIF, 58), WHITE, 10,
               anchor="center")
        y += 78
    if subtitle:
        spaced(d, (w // 2, y), subtitle, font(SANS, 26), GOLD, 8,
               anchor="center")
        y += 60
    d.line([w // 2 - 130, y, w // 2 + 130, y], fill=GOLD, width=2)
    y += 28
    for text, size, fill in [(credit_text, 23, WHITE),
                             (url, 28, GOLD)]:
        if text:
            spaced(d, (w // 2, y), text, font(SANS_B, size), fill, 1,
                   anchor="center")
            y += size + 20
    for line in lines or []:
        if line:
            spaced(d, (w // 2, y), line, font(SANS, 20), GREY, 1,
                   anchor="center")
            y += 40
    img.save(path)
    return path


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--outdir", type=Path, default=Path("."))
    ap.add_argument("--manifest", type=Path, default=None,
                    help="manifest.json; brand dari project.brand, "
                         "judul dari project.title")
    ap.add_argument("--name", default=None, help="nama brand proyek")
    ap.add_argument("--url", default=None, help="URL brand proyek")
    ap.add_argument("--credit-text", default=None,
                    help="baris kredit brand proyek")
    ap.add_argument("--title", default=None, help="judul kartu kredit")
    ap.add_argument("--subtitle", default=None)
    ap.add_argument("--line", action="append", default=[],
                    help="baris tambahan kartu kredit; boleh diulang")
    args = ap.parse_args(argv)
    name = url = credit_text = title = None
    if args.manifest:
        try:
            manifest = json.loads(
                args.manifest.read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            print(f"Manifest tidak terbaca: {exc}", file=sys.stderr)
            return 2
        project = manifest.get("project") or {}
        brand = project.get("brand") or {}
        name = brand.get("watermark_text") or brand.get("name")
        url = brand.get("url")
        credit_text = brand.get("credit_text")
        title = project.get("title")
    name = args.name or name
    url = args.url or url
    credit_text = args.credit_text or credit_text
    title = args.title or title
    args.outdir.mkdir(parents=True, exist_ok=True)
    try:
        print(watermark_png(args.outdir / "watermark-brand.png",
                            name=name, url=url,
                            credit_text=credit_text
                            if credit_text != url else None))
        print(credit_png(args.outdir / "kredit-brand.png",
                         title=(title or name), subtitle=args.subtitle,
                         credit_text=credit_text, url=url,
                         lines=args.line))
    except ValueError as exc:
        print(f"DITOLAK: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
