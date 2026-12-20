#!/usr/bin/env python3
"""Overlay brand profesional: watermark pill kaca + kartu kredit.

Standar desain (riset 2026-12-20): PNG alpha dirender Pillow,
bukan drawtext mentah; satu warna aksen emas, tipografi dua
bobot, ikon emblem matahari-di-atas-gunung, pill gelap
translusen, margin safe-zone, fade in/out saat overlay.
Watermark/kredit wajib pemilik dua baris.
"""
import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

GOLD = (212, 175, 55)
WHITE = (244, 245, 247)
GREY = (160, 166, 178)
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
MAIN_URL = "facebook.com/masjavas"
CREDIT_URL = "lajutube.my.id"


def font(path, size):
    return ImageFont.truetype(path, size)


def spaced(draw, xy, text, fnt, fill, spacing=3, anchor=None):
    x, y = xy
    widths = [draw.textlength(c, font=fnt) for c in text]
    total = sum(widths) + spacing * (len(text) - 1)
    if anchor == "center":
        x -= total / 2
    for c, w in zip(text, widths):
        draw.text((x, y), c, font=fnt, fill=fill)
        x += w + spacing
    return total


def emblem(draw, cx, cy, r, gold=GOLD):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=gold, width=3)
    draw.ellipse([cx - r * 0.32, cy - r * 0.55, cx + r * 0.32,
                  cy + r * 0.09], fill=gold)
    draw.polygon([(cx - r * 0.75, cy + r * 0.62), (cx - r * 0.2,
                  cy + r * 0.05), (cx + r * 0.25, cy + r * 0.62)],
                 fill=gold)
    draw.polygon([(cx - r * 0.05, cy + r * 0.62), (cx + r * 0.4,
                  cy + r * 0.18), (cx + r * 0.78, cy + r * 0.62)],
                 fill=(160, 125, 35))


def watermark_png(path):
    img = Image.new("RGBA", (380, 92), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([1, 1, 378, 90], radius=18,
                        fill=(8, 10, 16, 165), outline=GOLD + (140,),
                        width=1)
    emblem(d, 48, 46, 30)
    spaced(d, (92, 14), "MASJAVAS", font(SANS_B, 24), WHITE, 4)
    d.text((93, 48), MAIN_URL, font=font(SANS, 17), fill=GREY)
    d.text((93, 68), CREDIT_URL, font=font(SANS, 15), fill=GOLD)
    img.save(path)
    return path


def credit_png(path, title="MASJAVAS", subtitle="TIGA LANGIT RUNTUH"):
    w, h = 1280, 720
    img = Image.new("RGB", (w, h), (5, 7, 13))
    px = img.load()
    for y in range(h):
        t = y / h
        for x in range(0, w, 4):
            glow = max(0.0, 1 - ((x - w / 2) ** 2 + (y - 300) ** 2) ** 0.5 / 620)
            c = (int(5 + 14 * glow + 6 * t), int(7 + 12 * glow + 5 * t),
                 int(13 + 18 * glow + 10 * t))
            for dx in range(4):
                if x + dx < w:
                    px[x + dx, y] = c
    d = ImageDraw.Draw(img)
    emblem(d, w // 2, 168, 54)
    spaced(d, (w // 2, 248), title, font(SERIF, 58), WHITE, 10,
           anchor="center")
    spaced(d, (w // 2, 326), subtitle, font(SANS, 26), GOLD, 8,
           anchor="center")
    d.line([w // 2 - 130, 386, w // 2 + 130, 386], fill=GOLD, width=2)
    spaced(d, (w // 2, 414), "Diproduksi bersama LajuTube — Kelola Channel YouTube Lebih Mudah",
           font(SANS, 23), WHITE, 1, anchor="center")
    spaced(d, (w // 2, 450), "Ingin punya channel, tapi tak punya waktu mengurusnya?",
           font(SANS, 21), GREY, 1, anchor="center")
    spaced(d, (w // 2, 482), "Biar kami yang urus produksi dan upload videonya — Anda terima beres.",
           font(SANS, 21), GREY, 1, anchor="center")
    spaced(d, (w // 2, 528), "https://lajutube.my.id/",
           font(SANS_B, 28), GOLD, 1, anchor="center")
    spaced(d, (w // 2, 570), "https://www.facebook.com/masjavas",
           font(SANS, 20), WHITE, 1, anchor="center")
    spaced(d, (w // 2, 626), "PROMO Rp1.500/POSTING TERBIT  •  PRODUKSI  •  THUMBNAIL  •  PUBLIKASI TERJADWAL",
           font(SANS, 15), GREY, 2, anchor="center")
    img.save(path)
    return path


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--outdir", type=Path, default=Path("."))
    args = ap.parse_args(argv)
    args.outdir.mkdir(parents=True, exist_ok=True)
    print(watermark_png(args.outdir / "watermark-brand.png"))
    print(credit_png(args.outdir / "kredit-brand.png"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
