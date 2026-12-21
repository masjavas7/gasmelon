#!/usr/bin/env python3
"""Subtitle berjalan ASS karaoke dari project.subtitle_profile.

Profil v1.19: chunk maks 3 kata vertikal narasi-led, ALL CAPS,
satu kata aktif berwarna aksen lalu kembali dasar
(active_word_only), alignment center margin kiri=kanan, posisi
default 83% tinggi frame vertikal, PlayRes mengikuti format
proyek. Timing final wajib word_timestamp/alignment dari audio
terucap; interpolasi merata hanya DRAFT dan --final menolaknya.

Pakai: python3 tools/subtitle_berjalan.py MANIFEST.json -o out.ass [--final]
"""
import argparse
import json
import sys
from pathlib import Path

FORMAT_SIZE = {"vertikal_9_16": (720, 1280),
               "horizontal_16_9": (1280, 720),
               "persegi_1_1": (1080, 1080),
               "bioskop_2_39_1": (1920, 804)}
COLORS = {"cyan": "&H00FFFF00", "kuning": "&H0000FFFF",
          "yellow": "&H0000FFFF", "putih": "&H00FFFFFF",
          "white": "&H00FFFFFF"}


def ass_time(t):
    return f"{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}"


def _color(value, default):
    if not value:
        return default
    text = str(value).strip().lower()
    if text in COLORS:
        return COLORS[text]
    if text.startswith("&h"):
        return str(value).upper()
    if text.startswith("#") and len(text) == 7:
        r, g, b = text[1:3], text[3:5], text[5:7]
        return f"&H00{b}{g}{r}".upper()
    return default


def build_ass(manifest, width=None, height=None, final=False):
    project = manifest.get("project") or {}
    profile = project.get("subtitle_profile") or {}
    fmt = project.get("format")
    if isinstance(fmt, dict):
        ratio = str(fmt.get("aspect_ratio") or "9:16")
        fmt = {"9:16": "vertikal_9_16", "16:9": "horizontal_16_9",
               "1:1": "persegi_1_1"}.get(ratio, "vertikal_9_16")
    if width is None or height is None:
        dw, dh = FORMAT_SIZE.get(fmt, (720, 1280))
        width, height = width or dw, height or dh
    chunk_max = int(profile.get("chunk_max_kata") or 3)
    all_caps = profile.get("all_caps", True)
    active_only = profile.get("active_word_only", True)
    pos_y = float(profile.get("posisi_y_persen") or 83)
    margin = int(profile.get("margin_l") or 60)
    margin_v = max(20, int(height * (100 - pos_y) / 100))
    font = profile.get("font") or "Arial"
    font_size = int(profile.get("ukuran_px")
                    or max(36, round(height * 0.042)))
    active = _color(profile.get("warna_aktif"), COLORS["cyan"])
    base = _color(profile.get("warna_dasar"), COLORS["putih"])
    timing = str(profile.get("timing_sumber") or "interpolasi_draft")
    lines = [
        "[Script Info]", "ScriptType: v4.00+",
        f"PlayResX: {width}", f"PlayResY: {height}",
        f"; timing_sumber={timing}"
        + ("" if timing in ("word_timestamp", "alignment")
           else " DRAFT-INTERPOLASI-BUKAN-FINAL"), "",
        "[V4+ Styles]",
        "Format: Name, Fontname, Fontsize, PrimaryColour, "
        "SecondaryColour, OutlineColour, BackColour, Bold, Italic, "
        "Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, "
        "BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, "
        "MarginV, Encoding",
        f"Style: Default,{font},{font_size},{base},{active},"
        f"&H00000000,&H80000000,1,0,0,0,100,100,0,0,1,4,1,2,"
        f"{margin},{margin},{margin_v},1", "",
        "[Events]",
        "Format: Layer, Start, End, Style, Name, MarginL, MarginR, "
        "MarginV, Effect, Text",
    ]
    for ci, clip in enumerate(manifest.get("clips", [])):
        offset = ci * float(clip.get("duration_sec") or 10)
        for beat in clip.get("beats", []) or []:
            for line in beat.get("dialogue", []) or []:
                words = (line.get("text") or "").split()
                if not words:
                    continue
                stamps = line.get("word_timestamps") or []
                timed = []
                if len(stamps) == len(words) and all(
                        isinstance(s, dict) for s in stamps):
                    for word, stamp in zip(words, stamps):
                        timed.append((word,
                                      offset + float(stamp["start_s"]),
                                      offset + float(stamp["end_s"])))
                else:
                    if final:
                        raise ValueError(
                            "subtitle final wajib word_timestamps "
                            "per kata dari audio terucap; interpolasi "
                            "naskah hanya DRAFT")
                    start = offset + float(line.get("start_sec", 0))
                    end = offset + float(line.get("end_sec", 0))
                    if end <= start:
                        continue
                    per = (end - start) / len(words)
                    timed = [(w, start + i * per,
                              start + (i + 1) * per)
                             for i, w in enumerate(words)]
                for i in range(0, len(timed), chunk_max):
                    chunk = timed[i:i + chunk_max]
                    if active_only:
                        for j, (_w, ws, we) in enumerate(chunk):
                            rendered = []
                            for k, (word, _s, _e) in enumerate(chunk):
                                text = word.upper() if all_caps else word
                                color = active if k == j else base
                                rendered.append(
                                    f"{{\\1c{color}}}{text}")
                            lines.append(
                                f"Dialogue: 0,{ass_time(ws)},"
                                f"{ass_time(we)},Default,,0,0,0,,"
                                + " ".join(rendered))
                    else:
                        text = " ".join(
                            w.upper() if all_caps else w
                            for w, _s, _e in chunk)
                        lines.append(
                            f"Dialogue: 0,{ass_time(chunk[0][1])},"
                            f"{ass_time(chunk[-1][2])},"
                            f"Default,,0,0,0,,{text}")
    return "\n".join(lines) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("manifest", type=Path)
    ap.add_argument("-o", "--out", type=Path, required=True)
    ap.add_argument("--width", type=int)
    ap.add_argument("--height", type=int)
    ap.add_argument("--final", action="store_true",
                    help="tolak timing interpolasi; wajib "
                         "word_timestamps")
    args = ap.parse_args(argv)
    manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    try:
        text = build_ass(manifest, args.width, args.height,
                         final=args.final)
    except ValueError as exc:
        print(f"DITOLAK: {exc}", file=sys.stderr)
        return 1
    args.out.write_text(text, encoding="utf-8")
    print(f"Subtitle berjalan: {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
