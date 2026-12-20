#!/usr/bin/env python3
"""Sinkronisasi satu arah skill repo -> salinan terpasang.

Repo `skills/` adalah sumber kebenaran; salinan terpasang (mis.
`~/workspace/custom-skills`) tidak boleh tertinggal atau diedit
searah balik. `--check` hanya melaporkan perbedaan (exit 1 bila
ada), tanpa menulis apa pun.

Contoh:
  python3 tools/sync_skills.py --check
  python3 tools/sync_skills.py --target ~/workspace/custom-skills
"""
import argparse
import filecmp
import shutil
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SOURCE = REPO / "skills"
DEFAULT_TARGET = Path.home() / "workspace" / "custom-skills"


def skill_files(root):
    """Path relatif semua SKILL.md di bawah root.

    Folder cadangan installer (.<nama>.bak-<timestamp>) bukan skill
    terpasang dan tidak boleh dilaporkan sebagai extra.
    """
    return sorted(p.relative_to(root) for p in root.glob("*/SKILL.md")
                  if not p.parent.name.startswith("."))


def diff(source=SOURCE, target=DEFAULT_TARGET):
    """Daftar (status, path relatif): missing|differs|extra."""
    out = []
    src = skill_files(source)
    tgt = skill_files(target) if target.is_dir() else []
    for rel in src:
        if rel not in tgt:
            out.append(("missing", rel))
        elif not filecmp.cmp(source / rel, target / rel, shallow=False):
            out.append(("differs", rel))
    for rel in tgt:
        if rel not in src:
            out.append(("extra", rel))
    return out


def sync(source=SOURCE, target=DEFAULT_TARGET):
    """Salin SKILL.md repo ke target; kembalikan daftar tersalin."""
    copied = []
    for status, rel in diff(source, target):
        if status in ("missing", "differs"):
            dest = target / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source / rel, dest)
            copied.append(rel)
    return copied


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--target", default=str(DEFAULT_TARGET),
                    help="folder salinan terpasang")
    ap.add_argument("--check", action="store_true",
                    help="hanya laporkan perbedaan, jangan menulis")
    args = ap.parse_args(argv)
    target = Path(args.target).expanduser()
    problems = diff(SOURCE, target)
    if args.check:
        for status, rel in problems:
            print(f"{status}: {rel}")
        if problems:
            print(f"TIDAK SINKRON: {len(problems)} skill berbeda "
                  f"dari repo ({SOURCE} -> {target})")
            return 1
        print(f"SINKRON: {len(skill_files(SOURCE))} skill identik "
              f"dengan repo")
        return 0
    copied = sync(SOURCE, target)
    for rel in copied:
        print(f"tersalin: {rel}")
    extras = [rel for status, rel in problems if status == "extra"]
    for rel in extras:
        print(f"extra di target (tidak dihapus): {rel}")
    print(f"SELESAI: {len(copied)} skill disinkronkan ke {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
