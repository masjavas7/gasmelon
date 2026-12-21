#!/usr/bin/env python3
"""Diff koreksi publik HOTNEWS antara dua versi brief.

Pakai: python3 tools/hotnews_diff.py LAMA.json BARU.json [--out CATATAN.md]
Menghasilkan catatan apa yang berubah: status klaim, skor,
mode, kedaluwarsa, aset visual, dan keadaan brief.
"""
import argparse
import json
import sys
from pathlib import Path


def brief_of(data):
    if isinstance(data, dict) and isinstance(
            data.get("news_attention"), dict):
        return data["news_attention"]
    return data if isinstance(data, dict) else {}


def by_id(rows, key):
    return {r.get(key): r for r in rows or []
            if isinstance(r, dict) and r.get(key)}


def build_diff(old, new):
    lines = [f"# Catatan Koreksi HOTNEWS — {new.get('brief_id', '-')}",
             "",
             f"Versi {old.get('brief_version', '-')} ke "
             f"{new.get('brief_version', '-')}; diperiksa "
             f"{new.get('checked_at', '-')}.",
             ""]
    changes = []
    for field in ("mode", "triage_class", "lifecycle_state",
                  "berlaku_sampai", "friction_question", "promise"):
        if old.get(field) != new.get(field):
            changes.append(f"- {field}: {old.get(field, '-')} "
                           f"menjadi {new.get(field, '-')}")
    old_scores, new_scores = old.get("scores") or {}, \
        new.get("scores") or {}
    for group in ("momentum", "bukti", "adaptasi", "risiko"):
        if old_scores.get(group) != new_scores.get(group):
            changes.append(f"- Skor {group}: "
                           f"{old_scores.get(group, '-')} menjadi "
                           f"{new_scores.get(group, '-')}")
    old_claims = by_id(old.get("claims"), "claim_id")
    new_claims = by_id(new.get("claims"), "claim_id")
    for cid in sorted(set(old_claims) | set(new_claims)):
        before, after = old_claims.get(cid), new_claims.get(cid)
        if before is None:
            changes.append(f"- Klaim {cid} ditambahkan "
                           f"({after.get('status', '-')}).")
        elif after is None:
            changes.append(f"- Klaim {cid} dihapus "
                           f"(sebelumnya {before.get('status', '-')}).")
        elif before.get("status") != after.get("status"):
            changes.append(f"- Klaim {cid}: status "
                           f"{before.get('status', '-')} menjadi "
                           f"{after.get('status', '-')}.")
    old_assets = by_id(old.get("visual_evidence"), "asset_id")
    new_assets = by_id(new.get("visual_evidence"), "asset_id")
    for aid in sorted(set(old_assets) | set(new_assets)):
        before, after = old_assets.get(aid), new_assets.get(aid)
        if before is None:
            changes.append(f"- Aset {aid} ditambahkan "
                           f"({after.get('verification_status', '-')}).")
        elif after is None:
            changes.append(f"- Aset {aid} dihapus dari papan.")
        elif before.get("verification_status") != \
                after.get("verification_status"):
            changes.append(
                f"- Aset {aid}: verifikasi "
                f"{before.get('verification_status', '-')} menjadi "
                f"{after.get('verification_status', '-')}.")
    lines.append("## Yang berubah")
    lines.append("")
    lines.extend(changes or ["- Tidak ada perubahan material."])
    lines.append("")
    lines.append("Catatan ini diterbitkan bersama pembaruan caption "
                 "dan ledger satu halaman.")
    lines.append("")
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("old")
    parser.add_argument("new")
    parser.add_argument("--out")
    args = parser.parse_args(argv)
    try:
        old = brief_of(json.loads(
            Path(args.old).read_text(encoding="utf-8")))
        new = brief_of(json.loads(
            Path(args.new).read_text(encoding="utf-8")))
    except (OSError, ValueError) as exc:
        print(f"GAGAL: brief tidak terbaca: {exc}", file=sys.stderr)
        return 1
    report = build_diff(old, new)
    if args.out:
        Path(args.out).write_text(report, encoding="utf-8")
        print(f"Catatan koreksi ditulis: {args.out}")
    else:
        print(report)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
