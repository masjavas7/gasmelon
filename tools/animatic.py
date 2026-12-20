#!/usr/bin/env python3
"""Animatic murah dari manifest sebelum pilot video digenerate.

Satu segmen per klip: first-frame bila ada, jika tidak sheet
tokoh utama pertama, jika tidak kartu warna. Zoom lambat,
subtitle dialog terbakar sesuai jendela manifest, audio senyap.
Tujuannya menguji pacing/hook/kepadatan dialog dalam bentuk
tontonan 120 detik (360x640, 12fps: murah dan cepat) tanpa membakar kuota generator.

Contoh:
  python3 tools/animatic.py manifest.json --out animatic.mp4
"""
import argparse
import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from manifest_lib import load_manifest  # noqa: E402

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def ass_time(sec):
    h = int(sec // 3600)
    m = int(sec % 3600 // 60)
    s = sec % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def build_ass(manifest, path):
    lines = [
        "[Script Info]", "ScriptType: v4.00+",
        "PlayResX: 360", "PlayResY: 640", "",
        "[V4+ Styles]",
        "Format: Name, Fontname, Fontsize, PrimaryColour, "
        "OutlineColour, BorderStyle, Outline, Alignment, MarginV",
        "Style: Dialog,DejaVu Sans,24,&H00FFFFFF,&H00000000,1,3,2,90",
        "Style: Clip,DejaVu Sans,20,&H0000FFFF,&H00000000,1,3,8,40",
        "", "[Events]",
        "Format: Layer, Start, End, Style, Text",
    ]
    offset = 0.0
    for clip in manifest.get("clips", []):
        dur = float(clip.get("duration_sec") or 10)
        lines.append(
            f"Dialogue: 0,{ass_time(offset)},{ass_time(offset+dur)},"
            f"Clip,{clip.get('clip_id','')} — "
            f"{clip.get('function','')}")
        for beat in clip.get("beats", []):
            for line in beat.get("dialogue", []):
                start = offset + float(line.get("start_sec") or 0)
                end = offset + float(line.get("end_sec") or dur)
                text = str(line.get("text") or "").replace(
                    "\n", " ")
                lines.append(
                    f"Dialogue: 0,{ass_time(start)},"
                    f"{ass_time(end)},Dialog,{text}")
        offset += dur
    Path(path).write_text("\n".join(lines) + "\n", encoding="utf-8")
    return offset


def clip_image(manifest, clip, manifest_dir):
    ff = (clip.get("first_frame") or {}).get("reference_file")
    candidates = [ff] if ff else []
    assets = manifest.get("assets", {})
    for aid in (clip.get("ensemble") or {}).get("tier_a", []):
        candidates.append((assets.get(aid) or {}).get(
            "reference_file"))
    for rel in candidates:
        if rel and (manifest_dir / rel).exists():
            return manifest_dir / rel
    return None


def build(manifest_path, out_path):
    manifest = load_manifest(manifest_path)
    manifest_dir = Path(manifest_path).resolve().parent
    clips = manifest.get("clips", [])
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        ass = tmp / "animatic.ass"
        total = build_ass(manifest, ass)
        segments = []
        for i, clip in enumerate(clips):
            dur = float(clip.get("duration_sec") or 10)
            image = clip_image(manifest, clip, manifest_dir)
            seg = tmp / f"seg{i:02d}.mp4"
            if image:
                cmd = ["ffmpeg", "-y", "-v", "error", "-loop", "1",
                       "-i", str(image)]
                vf = ("scale=360:640:force_original_aspect_ratio="
                      "increase,crop=360:640,"
                      f"zoompan=z='min(zoom+0.0008,1.08)':d={int(dur*12)}"
                      ":s=360x640:fps=12")
            else:
                cmd = ["ffmpeg", "-y", "-v", "error", "-f", "lavfi",
                       "-i", f"color=c=0x2b2118:s=360x640:r=12:"
                             f"d={dur}"]
                vf = "null"
            cmd += ["-vf", vf, "-t", str(dur), "-c:v", "libx264",
                    "-pix_fmt", "yuv420p", str(seg)]
            subprocess.run(cmd, check=True)
            segments.append(seg)
        concat = tmp / "concat.txt"
        concat.write_text("".join(
            f"file '{s}'\n" for s in segments), encoding="utf-8")
        subprocess.run(
            ["ffmpeg", "-y", "-v", "error", "-f", "concat",
             "-safe", "0", "-i", str(concat),
             "-f", "lavfi", "-i",
             "anullsrc=channel_layout=stereo:sample_rate=48000",
             "-vf", f"ass={ass}", "-t", str(total),
             "-c:v", "libx264", "-pix_fmt", "yuv420p",
             "-c:a", "aac", "-shortest", str(out_path)],
            check=True)
    digest = hashlib.sha256(Path(out_path).read_bytes()).hexdigest()
    return {"animatic": str(out_path), "duration_sec": total,
            "clips": len(clips), "sha256": digest}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("manifest")
    ap.add_argument("--out", default="animatic.mp4")
    args = ap.parse_args(argv)
    print(json.dumps(build(args.manifest, args.out),
                     indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
