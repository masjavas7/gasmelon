#!/usr/bin/env python3
"""Bersihkan versi superseded berdasarkan registry_selected.

File media di folder proyek yang tidak terdaftar selected wajib
dipindah ke _superseded/ (recoverable, bukan hapus permanen) pada
giliran yang sama agar sesi berikutnya tidak bingung versi mana
yang terpilih.

Pakai: python3 tools/bersih_versi.py MANIFEST.json [--apply]
Tanpa --apply hanya melaporkan.
"""
import argparse
import json
import shutil
import sys
from pathlib import Path

MEDIA_SUFFIXES = {".mp4", ".mov", ".png", ".jpg", ".jpeg", ".webp",
                  ".mp3", ".wav", ".ass", ".srt"}


def unregistered(manifest, base):
    project = manifest.get("project") or {}
    registry = project.get("registry_selected") \
        or manifest.get("registry_selected") or []
    selected = {str(e.get("file")) for e in registry
                if isinstance(e, dict) and e.get("selected") is True}
    found = []
    for path in sorted(base.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in MEDIA_SUFFIXES:
            continue
        rel = str(path.relative_to(base))
        if rel.startswith("_superseded/"):
            continue
        if rel not in selected:
            found.append(rel)
    return found


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("manifest", type=Path)
    ap.add_argument("--apply", action="store_true",
                    help="pindah ke _superseded/ (recoverable)")
    args = ap.parse_args(argv)
    try:
        manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        print(f"Manifest tidak terbaca: {exc}", file=sys.stderr)
        return 2
    base = args.manifest.resolve().parent
    files = unregistered(manifest, base)
    for rel in files:
        print(f"TIDAK TERDAFTAR: {rel}")
        if args.apply:
            dest = base / "_superseded" / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(base / rel), str(dest))
            print(f"DIPINDAH: {rel} -> _superseded/{rel}")
    print(f"{len(files)} file di luar registry_selected"
          + (" dipindah." if args.apply else " (laporan saja)."))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
