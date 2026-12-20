#!/usr/bin/env python3
"""Safe zone vertikal + uji cover terukur (skill standar Bagian 18.2 butir 9).

Untuk gambar cover / frame vertikal (acuan 1080x1920, diskalakan proporsional
untuk ukuran lain), script ini menghasilkan per gambar masukan:

  1. <nama>-safezone.png  overlay zona UI platform di atas gambar asli:
       - atas   ±150 px  (tab/status platform)        -> merah transparan
       - bawah  ±380 px  (caption, tombol, progress)  -> merah transparan
       - kanan  ±120 px  (rel tombol like/komen/share)-> merah transparan
       - zona caption 55-70% tinggi                   -> kuning transparan
       - persegi aman (di luar semua zona di atas)     -> garis hijau
     Setiap zona diberi label teks.
  2. <nama>-crop34.png    crop tengah rasio 3:4 seperti tampilan grid profil.
  3. <nama>-tile120.png   tile kecil lebar tepat 120 px (uji keterbacaan
     headline pada ukuran thumbnail grid).
  4. <nama>-contact.png   contact sheet gabungan ketiganya (+ perbesaran
     tile 3x nearest-neighbor agar piksel tile bisa diperiksa).

Cara pakai:
  ./venv/bin/python tools/safe_zone_cover.py \
      cover1.jpg cover2.jpg -o laporan/safe-zone

Tanpa -o, keluaran ditulis di samping file masukan.
"""
import argparse
import os
import sys

from PIL import Image, ImageDraw, ImageFont

# Acuan pada kanvas 1080x1920; semua diskalakan proporsional.
BASE_W, BASE_H = 1080, 1920
TOP_PX = 150       # zona UI atas
BOTTOM_PX = 380    # zona UI bawah
RIGHT_PX = 120     # rel tombol kanan
CAPTION_TOP = 0.55     # zona caption: 55% .. 70% tinggi
CAPTION_BOTTOM = 0.70
TILE_W = 120

FONT_CANDIDATES = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf",
]


def load_font(size):
    for path in FONT_CANDIDATES:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def zones(w, h):
    """Kembalikan dict batas zona dalam piksel untuk ukuran w x h."""
    sx, sy = w / BASE_W, h / BASE_H
    return {
        "top": round(TOP_PX * sy),
        "bottom": round(BOTTOM_PX * sy),
        "right": round(RIGHT_PX * sx),
        "caption_top": round(CAPTION_TOP * h),
        "caption_bottom": round(CAPTION_BOTTOM * h),
    }


def _label(draw, xy, text, font, fg=(255, 255, 255, 255)):
    """Label teks dengan latar hitam semi-transparan agar terbaca di foto apa pun."""
    x, y = xy
    bbox = draw.textbbox((x, y), text, font=font)
    pad = max(4, font.size // 6)
    draw.rectangle(
        [bbox[0] - pad, bbox[1] - pad, bbox[2] + pad, bbox[3] + pad],
        fill=(0, 0, 0, 170),
    )
    draw.text((x, y), text, font=font, fill=fg)


def make_overlay(img):
    """Gambar asli + overlay safe zone berlabel."""
    img = img.convert("RGBA")
    w, h = img.size
    z = zones(w, h)
    overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)
    red = (230, 30, 30, 110)      # zona UI platform: jangan taruh elemen penting
    yellow = (250, 200, 0, 80)    # zona caption

    d.rectangle([0, 0, w, z["top"]], fill=red)                          # atas
    d.rectangle([0, h - z["bottom"], w, h], fill=red)                  # bawah
    d.rectangle([w - z["right"], 0, w, h], fill=red)                   # kanan
    d.rectangle([0, z["caption_top"], w - z["right"], z["caption_bottom"]],
                fill=yellow)                                            # caption

    out = Image.alpha_composite(img, overlay)
    d = ImageDraw.Draw(out)
    # Persegi aman: di bawah zona atas, di atas zona bawah, di kiri rel kanan.
    lw = max(3, w // 270)
    d.rectangle([lw, z["top"], w - z["right"], h - z["bottom"]],
                outline=(40, 220, 90, 255), width=lw)

    fs = max(18, round(34 * w / BASE_W))
    font = load_font(fs)
    _label(d, (16, 12), f"UI ATAS ±{z['top']}px", font)
    _label(d, (16, h - z["bottom"] + 12), f"UI BAWAH ±{z['bottom']}px", font)
    # Label rel kanan ditulis vertikal di dalam rel (kanvas selebar teksnya).
    rail_text = f"REL KANAN ±{z['right']}px"
    tw = round(ImageDraw.Draw(Image.new("RGBA", (1, 1))).textlength(rail_text, font=font))
    rail = Image.new("RGBA", (tw + 24, fs * 2), (0, 0, 0, 0))
    rd = ImageDraw.Draw(rail)
    _label(rd, (8, 4), rail_text, font)
    rail = rail.rotate(90, expand=True)
    out.alpha_composite(rail, (w - z["right"] + 8, h // 2 - rail.height // 2))
    d = ImageDraw.Draw(out)
    _label(d, (16, z["caption_top"] + 10),
           f"ZONA CAPTION {int(CAPTION_TOP*100)}-{int(CAPTION_BOTTOM*100)}%",
           font, fg=(255, 235, 150, 255))
    _label(d, (16, z["top"] + 12), "ZONA AMAN", font, fg=(150, 255, 180, 255))
    return out.convert("RGB")


def crop_center_34(img):
    """Crop tengah rasio 3:4 (tampilan grid profil)."""
    w, h = img.size
    target = 3 / 4
    if w / h > target:  # terlalu lebar -> pangkas kiri-kanan
        cw = round(h * target)
        x0 = (w - cw) // 2
        return img.crop((x0, 0, x0 + cw, h))
    ch = round(w / target)
    y0 = (h - ch) // 2
    return img.crop((0, y0, w, y0 + ch))


def make_tile(img, width=TILE_W):
    """Tile kecil lebar tepat `width` px, tinggi proporsional."""
    w, h = img.size
    return img.resize((width, round(h * width / w)), Image.LANCZOS)


def contact_sheet(overlay, crop34, tile, title):
    """Gabungkan overlay + crop 3:4 + tile 120px (+ perbesaran 3x) satu lembar."""
    panel_h = 960
    ov = overlay.resize((round(overlay.width * panel_h / overlay.height), panel_h),
                        Image.LANCZOS)
    cr = crop34.resize((round(crop34.width * panel_h / crop34.height), panel_h),
                       Image.LANCZOS)
    tile_big = tile.resize((tile.width * 3, tile.height * 3), Image.NEAREST)

    pad, header = 24, 110
    col_w = [ov.width, cr.width, max(tile.width, tile_big.width)]
    total_w = sum(col_w) + pad * 4
    total_h = header + panel_h + pad * 2
    sheet = Image.new("RGB", (total_w, total_h), (24, 24, 28))
    d = ImageDraw.Draw(sheet)
    d.text((pad, 18), title, font=load_font(40), fill=(255, 255, 255))

    labels = ["1) SAFE ZONE (overlay)", "2) CROP TENGAH 3:4 (grid)",
              "3) TILE 120px asli + 3x"]
    x = pad
    for i, (panel, label) in enumerate(zip([ov, cr, tile], labels)):
        d.text((x, 68), label, font=load_font(26), fill=(200, 210, 220))
        sheet.paste(panel, (x, header))
        if i == 2:  # tile asli kecil; taruh perbesaran di bawahnya
            sheet.paste(tile_big, (x, header + tile.height + 16))
        x += col_w[i] + pad
    return sheet


def process(path, outdir):
    img = Image.open(path).convert("RGB")
    stem = os.path.splitext(os.path.basename(path))[0]
    overlay = make_overlay(img)
    crop34 = crop_center_34(img)
    tile = make_tile(img)
    sheet = contact_sheet(overlay, crop34, tile,
                          f"{stem}  ({img.width}x{img.height})")
    # Pratinjau crop vertikal 9:16 dari master apa pun (uji safe-zone
    # distribusi Reels/TikTok sebelum generate, bukan sesudah).
    cw = int(img.height * 9 / 16)
    if cw < img.width:
        x0 = (img.width - cw) // 2
        crop916 = make_overlay(img.crop((x0, 0, x0 + cw, img.height)))
    else:
        crop916 = overlay
    outputs = {
        "crop916": crop916,
        "safezone": overlay,
        "crop34": crop34,
        "tile120": tile,
        "contact": sheet,
    }
    written = []
    for suffix, im in outputs.items():
        dest = os.path.join(outdir, f"{stem}-{suffix}.png")
        im.save(dest)
        written.append(dest)
    z = zones(img.width, img.height)
    print(f"{path} ({img.width}x{img.height}) zona: atas={z['top']} "
          f"bawah={z['bottom']} kanan={z['right']} "
          f"caption={z['caption_top']}-{z['caption_bottom']} "
          f"crop34={crop34.width}x{crop34.height} tile={tile.width}x{tile.height}")
    for dest in written:
        print(f"  -> {dest}")
    return written


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("images", nargs="+", help="gambar cover/frame vertikal")
    ap.add_argument("-o", "--outdir", default=None,
                    help="folder keluaran (default: di samping tiap masukan)")
    args = ap.parse_args(argv)
    for path in args.images:
        if not os.path.isfile(path):
            print(f"LEWATI (tidak ditemukan): {path}", file=sys.stderr)
            continue
        outdir = args.outdir or os.path.dirname(os.path.abspath(path))
        os.makedirs(outdir, exist_ok=True)
        process(path, outdir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
