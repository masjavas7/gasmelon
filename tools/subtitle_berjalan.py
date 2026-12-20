#!/usr/bin/env python3
"""Subtitle berjalan ASS karaoke per kata dari manifest dialog.

Chunk <=4 kata, kata aktif di-highlight \\kf, timing kata
diinterpolasi merata dalam jendela dialog manifest (atau
word-timing transkrip bila tersedia di manifest). Burn dengan
ffmpeg filter ass=; soft-sub SRT dari rakit --subtitle-auto.

Pakai: python3 tools/subtitle_berjalan.py MANIFEST.json -o out.ass
"""
import argparse
import json
from pathlib import Path


def ass_time(t):
    return f"{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}"


def build_ass(manifest, width=1280, height=720):
    lines = [
        "[Script Info]", "ScriptType: v4.00+",
        f"PlayResX: {width}", f"PlayResY: {height}", "",
        "[V4+ Styles]",
        "Format: Name, Fontname, Fontsize, PrimaryColour, "
        "SecondaryColour, OutlineColour, BackColour, Bold, Italic, "
        "Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, "
        "BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, "
        "MarginV, Encoding",
        "Style: Default,Arial,42,&H00FFFFFF,&H0000E0FF,&H00000000,"
        "&H80000000,1,0,0,0,100,100,0,0,1,3,1,2,40,40,60,1", "",
        "[Events]",
        "Format: Layer, Start, End, Style, Name, MarginL, MarginR, "
        "MarginV, Effect, Text",
    ]
    for ci, clip in enumerate(manifest.get("clips", [])):
        for beat in clip.get("beats", []) or []:
            for line in beat.get("dialogue", []) or []:
                start = ci * 10.0 + float(line.get("start_sec", 0))
                end = ci * 10.0 + float(line.get("end_sec", 0))
                words = (line.get("text") or "").split()
                if not words or end <= start:
                    continue
                per = (end - start) / len(words)
                for i in range(0, len(words), 4):
                    chunk = words[i:i + 4]
                    cs, ce = start + i * per, start + (i + len(chunk)) * per
                    karaoke = "".join(
                        f"{{\\kf{max(1, int(per * 100))}}}{w} "
                        for w in chunk).strip()
                    lines.append(
                        f"Dialogue: 0,{ass_time(cs)},{ass_time(ce)},"
                        f"Default,,0,0,0,,{karaoke}")
    return "\n".join(lines) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("manifest", type=Path)
    ap.add_argument("-o", "--out", type=Path, required=True)
    ap.add_argument("--width", type=int, default=1280)
    ap.add_argument("--height", type=int, default=720)
    args = ap.parse_args(argv)
    manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    args.out.write_text(build_ass(manifest, args.width, args.height),
                        encoding="utf-8")
    print(f"Subtitle berjalan: {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
