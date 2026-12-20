#!/usr/bin/env python3
"""Validator paket gasmelon.

Cek: file wajib, 13 skill (frontmatter name=folder, description
berpemicu negatif, Kontrak pemakaian lengkap), nama tiap skill di
AGENTS.md/README.md/INSTALL.md, tautan internal markdown utuh,
tidak ada placeholder, tidak ada pola rahasia, tidak ada string
canon series terlarang, skills.lock.json cocok sha256 SKILL.md,
semua tools/*.py + tools/tests/*.py lolos kompilasi sintaks.
Keluar 1 bila ada kegagalan.

Pakai: python3 tools/validate_skills.py [akar-repo]
"""
import hashlib
import json
import re
import sys
from pathlib import Path

if len(sys.argv) > 1 and sys.argv[1] in ("-h", "--help"):
    print(__doc__)
    raise SystemExit(0)
ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
REQUIRED = ["AGENTS.md", "README.md", "INSTALL.md", "LICENSE",
            "requirements.txt", "CHANGELOG.md", "skills.lock.json",
            "contract/manifest.schema.json", "contract/rules.yaml",
            "scripts/install.sh", "scripts/install.ps1",
            ".github/workflows/validasi.yml",
            "examples/onboarding-smoke-test.json",
            "examples/contoh-manifest-episode.json",
            "examples/contoh-manifest-tempur.json",
            "examples/contoh-manifest-ensemble.json"]
ROUTING_DOCS = ["AGENTS.md", "README.md", "INSTALL.md"]
EXPECTED_SKILL_COUNT = 13
PLACEHOLDER = re.compile(r"(\[TODO\]|\bTODO:|\bTBD\b|\bFIXME\b|Lorem ipsum|\{\{[^}]+\}\}|<isi[^>]*>)", re.I)
SECRET = re.compile(r"(ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|"
                    r"sk-[A-Za-z0-9]{20,}|-----BEGIN [A-Z ]*PRIVATE KEY-----)")
# String canon series tertentu tidak boleh bocor ke paket generik.
# Dipecah agar validator sendiri tidak memuat string utuhnya.
FORBIDDEN = [a + b for a, b in [("mas", "javas"), ("mas ", "javas"),
             ("kir", "ana"), ("kala ger", "hana"),
             ("tombak sur", "ya"), ("laju", "tube")]]
LINK = re.compile(r"\[[^\]]*\]\(([^)#\s]+)(?:#[^)]*)?\)")
TEXT_EXT = {".md", ".py", ".json", ".yml", ".yaml", ".txt", ".sh", ".ps1"}
SKIP = {".git", "venv", ".venv", "node_modules", "__pycache__"}

errors, warnings = [], []
for rel in REQUIRED:
    if not (ROOT / rel).is_file():
        errors.append(f"file wajib hilang: {rel}")
for pat in ("examples/contoh-*narasi*", "examples/contoh-*manifest*"):
    if not any(p.is_file() for p in ROOT.glob(pat)):
        errors.append(f"contoh wajib hilang: {pat}")
for py in sorted(list((ROOT / "tools").glob("*.py"))
                 + list((ROOT / "tools" / "tests").glob("*.py"))):
    try:
        compile(py.read_text(encoding="utf-8"), str(py), "exec")
    except SyntaxError as exc:
        errors.append(f"{py.relative_to(ROOT)}: gagal kompilasi: {exc}")

skills = sorted((ROOT / "skills").glob("*/SKILL.md"))
if len(skills) != EXPECTED_SKILL_COUNT:
    errors.append(f"jumlah skill {len(skills)} != {EXPECTED_SKILL_COUNT}")
routing = {}
for rel in ROUTING_DOCS:
    doc = ROOT / rel
    routing[rel] = doc.read_text(encoding="utf-8", errors="replace") if doc.is_file() else ""
for skill in skills:
    for rel, text in routing.items():
        if skill.parent.name not in text:
            errors.append(f"{rel}: skill '{skill.parent.name}' tidak di routing")
    text = skill.read_text(encoding="utf-8")
    m = re.match(r'^---\nname:\s*"?([^"\n]+)"?\ndescription:\s*"?(.+?)"?\n---\n', text, re.S)
    if not m:
        errors.append(f"{skill.relative_to(ROOT)}: frontmatter tidak valid")
        continue
    if m.group(1).strip() != skill.parent.name:
        errors.append(f"{skill.relative_to(ROOT)}: name != folder")
    if "Jangan pakai" not in m.group(2):
        errors.append(f"{skill.relative_to(ROOT)}: description tanpa 'Jangan pakai'")
    if "## Kontrak pemakaian" not in text:
        errors.append(f"{skill.relative_to(ROOT)}: Kontrak pemakaian hilang")
    for wajib in ("Input wajib", "Keluaran wajib", "Larangan mutlak", "Gerbang lolos"):
        if wajib not in text:
            errors.append(f"{skill.relative_to(ROOT)}: kontrak tanpa '{wajib}'")

lock_path = ROOT / "skills.lock.json"
if lock_path.is_file():
    try:
        lock = json.loads(lock_path.read_text(encoding="utf-8"))
        locked = lock.get("skills", {})
        rules_text = (ROOT / "contract/rules.yaml").read_text(encoding="utf-8")
        m = re.search(r'^version:\s*"?([0-9]+\.[0-9]+\.[0-9]+)"?',
                      rules_text, re.M)
        rules_version = m.group(1) if m else None
        if lock.get("version") != rules_version:
            errors.append(
                f"skills.lock.json version={lock.get('version')} != "
                f"contract/rules.yaml version={rules_version}")
        for skill in skills:
            entry = locked.get(skill.parent.name)
            if not entry:
                errors.append(f"skills.lock.json: {skill.parent.name} tidak terkunci")
                continue
            digest = hashlib.sha256(skill.read_bytes()).hexdigest()
            if entry.get("sha256") != digest:
                errors.append(f"skills.lock.json: sha256 {skill.parent.name} tidak cocok")
    except ValueError as exc:
        errors.append(f"skills.lock.json tidak terbaca: {exc}")

for md in sorted(ROOT.rglob("*.md")):
    if SKIP & set(md.parts):
        continue
    text = md.read_text(encoding="utf-8", errors="replace")
    rel = md.relative_to(ROOT)
    for target in LINK.findall(text):
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        if not (md.parent / target).exists():
            errors.append(f"{rel}: tautan internal rusak -> {target}")
    if PLACEHOLDER.search(text):
        errors.append(f"{rel}: mengandung placeholder")

for path in sorted(ROOT.rglob("*")):
    if not path.is_file() or path.suffix.lower() not in TEXT_EXT:
        continue
    if SKIP & set(path.parts):
        continue
    text = path.read_text(encoding="utf-8", errors="replace")
    if SECRET.search(text):
        errors.append(f"{path.relative_to(ROOT)}: mengandung pola rahasia")
    low = text.lower()
    for bad in FORBIDDEN:
        if bad in low:
            errors.append(f"{path.relative_to(ROOT)}: string canon terlarang '{bad}'")

for w in warnings:
    print("PERINGATAN:", w)
if errors:
    print(f"GAGAL: {len(errors)} masalah")
    for e in errors:
        print("-", e)
    sys.exit(1)
print(f"LULOS: {len(skills)} skill valid, file wajib lengkap, hash terkunci, "
      "tautan internal utuh, tanpa placeholder/rahasia/canon.")
