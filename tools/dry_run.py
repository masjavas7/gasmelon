#!/usr/bin/env python3
"""Dry-run pipeline manifest tanpa membakar kuota generate.

Menjalankan checker bertahap (v1.18: --stage plan|pilot|final,
default plan), menghitung prompt ter-render, estimasi kuota,
dan menulis ledger placeholder per klip. Membuktikan manifest
siap pada stage itu sebelum satu pun panggilan generator:
stage plan = rencana (termasuk profil lingkungan/kuota per
request dan preflight transkripsi dialog native), stage pilot
= bukti audio klip pilot, stage final = final-label blocker.
Keluaran menyebut stage dan plan_hash; ready/ready_for_pilot
false + exit 1 bila checker stage itu merah (mis. rencana
generate melebihi quota_per_request tanpa batching tercatat).

Contoh: python3 tools/dry_run.py manifest.json --stage pilot
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from estimate_quota import estimate  # noqa: E402
from manifest_lib import (CHECK_STAGES, check_manifest,  # noqa: E402
                          load_manifest, plan_hash)


def dry_run(manifest_path, stage="plan"):
    manifest = load_manifest(manifest_path)
    errors, warnings = check_manifest(
        manifest, manifest_path=manifest_path, stage=stage)
    clips = manifest.get("clips", [])
    ledger = [{"clip_id": c.get("clip_id"), "attempt": 0,
               "verdict": "dry_run", "failure_class": None}
              for c in clips if isinstance(c, dict)]
    return {"manifest": str(manifest_path),
            "stage": stage,
            "plan_hash": plan_hash(manifest),
            "checker_errors": errors,
            "checker_warnings": warnings,
            "clips": len(clips),
            "quota_estimate": estimate(manifest),
            "placeholder_ledger": ledger,
            "ready": not errors,
            "ready_for_pilot": not errors}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("manifest", help="path manifest.json")
    ap.add_argument("--stage", choices=CHECK_STAGES, default="plan",
                    help="tahap checker: plan (rencana), pilot "
                         "(bukti audio pilot), final (label final)")
    args = ap.parse_args(argv)
    try:
        result = dry_run(args.manifest, stage=args.stage)
    except (OSError, ValueError) as exc:
        print(f"GAGAL: manifest tidak terbaca: {exc}",
              file=sys.stderr)
        return 1
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0 if result["ready"] else 1


if __name__ == "__main__":
    sys.exit(main())
