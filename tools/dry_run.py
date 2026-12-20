#!/usr/bin/env python3
"""Dry-run pipeline manifest tanpa membakar kuota generate.

Menjalankan checker, menghitung prompt ter-render, estimasi
kuota, dan menulis ledger placeholder per klip. Membuktikan
manifest siap produksi sebelum satu pun panggilan generator.

Contoh: python3 tools/dry_run.py manifest.json
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from estimate_quota import estimate  # noqa: E402
from manifest_lib import check_manifest, load_manifest  # noqa: E402


def dry_run(manifest_path):
    manifest = load_manifest(manifest_path)
    errors, warnings = check_manifest(
        manifest, manifest_path=manifest_path)
    clips = manifest.get("clips", [])
    ledger = [{"clip_id": c.get("clip_id"), "attempt": 0,
               "verdict": "dry_run", "failure_class": None}
              for c in clips if isinstance(c, dict)]
    return {"manifest": str(manifest_path),
            "checker_errors": errors,
            "checker_warnings": warnings,
            "clips": len(clips),
            "quota_estimate": estimate(manifest),
            "placeholder_ledger": ledger,
            "ready_for_pilot": not errors}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("manifest", help="path manifest.json")
    args = ap.parse_args(argv)
    result = dry_run(args.manifest)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0 if result["ready_for_pilot"] else 1


if __name__ == "__main__":
    sys.exit(main())
