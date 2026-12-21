#!/usr/bin/env python3
"""Intake aset visual HOTNEWS: hash arsip dan baris visual_evidence.

Pakai:
  python3 tools/hotnews_intake.py BERKAS --asset-id V2 --type foto
      --claim-id C1 --source "nama pengunggah pertama"
      --source-url https://... [--archive-dir DIR]

Berkas asli disalin ke folder arsip tanpa diubah bila
--archive-dir diberikan. Keluaran JSON adalah baris
visual_evidence berstatus belum_terverifikasi: intake mencatat,
verifier yang menilai.
"""
import argparse
import hashlib
import json
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path


def sha256_file(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def intake(path, asset_id, asset_type, claim_ids, source,
           source_url, archive_dir=None, now=None):
    path = Path(path)
    digest = sha256_file(path)
    archived = None
    if archive_dir:
        target_dir = Path(archive_dir)
        target_dir.mkdir(parents=True, exist_ok=True)
        target = target_dir / f"{asset_id}-{digest[:12]}-{path.name}"
        if not target.exists():
            shutil.copy2(path, target)
        archived = str(target)
    moment = (now or datetime.now(timezone.utc)).isoformat()
    return {
        "asset_id": asset_id,
        "type": asset_type,
        "claim_ids": claim_ids,
        "source": source,
        "source_url": source_url,
        "captured_at": None,
        "first_seen_at": moment,
        "provenance": "Diarsipkan apa adanya saat intake; "
                      "rantai sebelum intake belum terverifikasi",
        "sha256": digest,
        "archive_file": archived,
        "verification_status": "belum_terverifikasi",
        "geolocation": "belum dinilai",
        "chronolocation": "belum dinilai",
        "rights_status": "belum_jelas",
        "privacy_redaction": "belum dinilai; jangan tampilkan "
                             "sebelum disamarkan bila perlu",
        "used_in_film_as": "tidak_dipakai",
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file")
    parser.add_argument("--asset-id", required=True)
    parser.add_argument("--type", required=True,
                        choices=["foto", "video", "dokumen",
                                 "tangkapan_layar", "peta",
                                 "rekreasi_ai"])
    parser.add_argument("--claim-id", action="append", required=True)
    parser.add_argument("--source", required=True)
    parser.add_argument("--source-url", required=True)
    parser.add_argument("--archive-dir")
    args = parser.parse_args(argv)
    if not Path(args.file).is_file():
        print(f"GAGAL: berkas tidak ada: {args.file}", file=sys.stderr)
        return 1
    row = intake(args.file, args.asset_id, args.type, args.claim_id,
                 args.source, args.source_url,
                 archive_dir=args.archive_dir)
    print(json.dumps(row, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
