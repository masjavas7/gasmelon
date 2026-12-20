#!/usr/bin/env python3
"""Estimasi kuota generate sebelum batch, dari manifest.

Menghitung kebutuhan generate video (klip + cadangan retake),
gambar aset (sheet multi-angle, plate zona, first-frame), dan
jumlah batch pesan pemilik pada batas sukses per pesan. Angka
adalah rencana, bukan janji hasil; tampilkan sebelum approval
batch agar kuota tidak terbakar tanpa persetujuan.

Contoh:
  python3 tools/estimate_quota.py manifest.json
  python3 tools/estimate_quota.py manifest.json --retake-pct 50 --json
"""
import argparse
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from manifest_lib import load_manifest  # noqa: E402

DEFAULT_MAX_PER_MESSAGE = 6


def estimate(manifest, retake_pct=34,
             max_per_message=DEFAULT_MAX_PER_MESSAGE):
    clips = [c for c in manifest.get("clips", [])
             if isinstance(c, dict)]
    assets = manifest.get("assets", {}) or {}
    n_clips = len(clips)
    retake_reserve = math.ceil(n_clips * retake_pct / 100)
    video_total = n_clips + retake_reserve
    batches = math.ceil(video_total / max_per_message) \
        if video_total else 0
    angle_images = sum(
        len(a.get("reference_angles") or {})
        for a in assets.values() if isinstance(a, dict))
    plate_images = sum(
        len(a.get("zone_plan") or {})
        for a in assets.values() if isinstance(a, dict)
        and a.get("type") == "location")
    first_frames = sum(1 for c in clips if c.get("first_frame"))
    pilot = (manifest.get("project") or {}).get("pilot_clip_id")
    return {
        "clips": n_clips,
        "pilot_clip_id": pilot,
        "retake_pct": retake_pct,
        "retake_reserve": retake_reserve,
        "video_generations_planned": video_total,
        "max_success_per_owner_message": max_per_message,
        "owner_message_batches": batches,
        "image_assets": {
            "character_angle_sheets": angle_images,
            "location_zone_plates": plate_images,
            "first_frames": first_frames,
            "total": angle_images + plate_images + first_frames,
        },
    }


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("manifest")
    ap.add_argument("--retake-pct", type=int, default=34,
                    help="cadangan retake persen dari jumlah klip")
    ap.add_argument("--max-per-message", type=int,
                    default=DEFAULT_MAX_PER_MESSAGE,
                    help="batas generate video sukses per pesan")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    result = estimate(load_manifest(args.manifest),
                      retake_pct=args.retake_pct,
                      max_per_message=args.max_per_message)
    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        print(f"Klip: {result['clips']} "
              f"(pilot: {result['pilot_clip_id']})")
        print(f"Generate video direncanakan: "
              f"{result['video_generations_planned']} "
              f"({result['clips']} klip + "
              f"{result['retake_reserve']} cadangan retake "
              f"{result['retake_pct']}%)")
        print(f"Batch pesan pemilik: "
              f"{result['owner_message_batches']} "
              f"(maks {result['max_success_per_owner_message']} "
              "sukses per pesan, pilot+retake terhitung)")
        img = result["image_assets"]
        print(f"Aset gambar: {img['total']} "
              f"({img['character_angle_sheets']} sheet angle, "
              f"{img['location_zone_plates']} plate zona, "
              f"{img['first_frames']} first-frame)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
