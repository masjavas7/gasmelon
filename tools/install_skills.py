#!/usr/bin/env python3
"""Installer skill terverifikasi hash, backup, rollback otomatis.

Pakai: python3 tools/install_skills.py [--target DIR]

Alur: verifikasi sha256 skills/*/SKILL.md terhadap
skills.lock.json SEBELUM menyalin (tidak cocok = berhenti, tidak
ada yang berubah); cadangkan skill lama ke .<nama>.bak-<timestamp>;
salin; verifikasi hash hasil salin; jalankan validate_skills.py +
smoke test checker; gagal sesudah penyalinan = rollback ke
cadangan; sukses menulis <target>/.skill-version.
"""
import argparse
import hashlib
import json
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def detect_default_target() -> Path:
    home = Path.home()
    for cand in (home / ".agents/skills", home / ".claude/skills",
                 home / ".gemini/antigravity/skills",
                 home / "workspace/custom-skills"):
        if cand.is_dir():
            return cand
    return home / ".agents/skills"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify_source(lock: dict) -> list[str]:
    errors = []
    for name, entry in sorted(lock.get("skills", {}).items()):
        skill_md = ROOT / "skills" / name / "SKILL.md"
        if not skill_md.is_file():
            errors.append(f"{name}: SKILL.md hilang di sumber")
        elif sha256(skill_md) != entry.get("sha256"):
            errors.append(f"{name}: sha256 sumber tidak cocok skills.lock.json")
    on_disk = {p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md")}
    for extra in sorted(on_disk - set(lock.get("skills", {}))):
        errors.append(f"{extra}: ada di skills/ tetapi tidak terkunci di lockfile")
    return errors


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--target", help="folder skill tujuan")
    args = ap.parse_args()
    target = Path(args.target).expanduser() if args.target else detect_default_target()

    lock = json.loads((ROOT / "skills.lock.json").read_text(encoding="utf-8"))
    version = lock.get("version", "unknown")
    errors = verify_source(lock)
    if errors:
        for e in errors:
            print("ERROR:", e, file=sys.stderr)
        print("GAGAL: verifikasi hash sumber; tidak ada yang dipasang.",
              file=sys.stderr)
        return 1

    target.mkdir(parents=True, exist_ok=True)
    ts = time.strftime("%Y%m%d-%H%M%S")
    backups: dict[str, Path | None] = {}
    installed: list[str] = []
    try:
        for name in sorted(lock["skills"]):
            dest = target / name
            if dest.exists():
                backup = target / f".{name}.bak-{ts}"
                dest.rename(backup)
                backups[name] = backup
            else:
                backups[name] = None
            shutil.copytree(ROOT / "skills" / name, dest)
            installed.append(name)
            if sha256(dest / "SKILL.md") != lock["skills"][name]["sha256"]:
                raise RuntimeError(f"{name}: sha256 hasil salin tidak cocok")
        for cmd in ([sys.executable, str(ROOT / "tools" / "validate_skills.py")],
                    [sys.executable, str(ROOT / "tools" / "check_prompts.py"),
                     str(ROOT / "examples" / "onboarding-smoke-test.json")]):
            res = subprocess.run(cmd, check=False)
            if res.returncode != 0:
                raise RuntimeError(f"perintah gagal ({res.returncode}): {' '.join(cmd)}")
    except Exception as exc:  # rollback: pulihkan keadaan sebelum install
        print(f"ERROR: {exc}", file=sys.stderr)
        for name in installed:
            dest = target / name
            if dest.exists():
                shutil.rmtree(dest)
            backup = backups.get(name)
            if backup is not None and backup.exists():
                backup.rename(dest)
        print("ROLLBACK: instalasi dibatalkan, salinan lama dipulihkan.",
              file=sys.stderr)
        return 1

    commit = "unknown"
    try:
        res = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "--short", "HEAD"],
                             capture_output=True, text=True, check=False)
        if res.returncode == 0 and res.stdout.strip():
            commit = res.stdout.strip()
    except OSError:
        pass
    (target / ".skill-version").write_text(
        f"version={version}\ncommit={commit}\nskills={len(installed)}\n"
        f"target={target}\ninstalled_at={time.strftime('%Y-%m-%dT%H:%M:%S%z')}\n",
        encoding="utf-8")
    print(f"INSTALLED {len(installed)} SKILLS v{version} @ {commit} -> {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
