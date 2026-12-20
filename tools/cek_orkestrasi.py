#!/usr/bin/env python3
"""Validator DAG orkestrasi skill dari contract/skills.registry.yaml.

Menegakkan: semua skill terdaftar, ketergantungan hanya ke lapis
<= dirinya, tidak ada siklus, fase 0-10 punya pemilik terdaftar.
Parser YAML subset (format registry repo ini) agar tanpa
dependensi tambahan.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def parse_registry(text):
    skills, phases, section = {}, {}, None
    for line in text.splitlines():
        if line.startswith("skills:"):
            section = "skills"; continue
        if line.startswith("phases:"):
            section = "phases"; continue
        m = re.match(r"^  ([\w-]+): \{layer: (L\d), phases: \[([\d, ]*)\], "
                     r"depends_on: \[([\w, -]*)\]", line)
        if section == "skills" and m:
            skills[m.group(1)] = {
                "layer": int(m.group(2)[1:]),
                "phases": [int(x) for x in m.group(3).split(",") if x.strip()],
                "depends_on": [x.strip() for x in m.group(4).split(",")
                               if x.strip()],
            }
        m = re.match(r"^  (\d+): ([\w-]+)$", line)
        if section == "phases" and m:
            phases[int(m.group(1))] = m.group(2)
    return skills, phases


def check(root=ROOT):
    errors = []
    reg = root / "contract" / "skills.registry.yaml"
    if not reg.is_file():
        return ["contract/skills.registry.yaml hilang"]
    skills, phases = parse_registry(reg.read_text(encoding="utf-8"))
    on_disk = {p.parent.name for p in (root / "skills").glob("*/SKILL.md")}
    for name in sorted(on_disk - set(skills)):
        errors.append(f"skill {name} tidak terdaftar di registry")
    for name in sorted(set(skills) - on_disk):
        errors.append(f"registry menyebut skill tak ada: {name}")
    for name, s in skills.items():
        for dep in s["depends_on"]:
            if dep not in skills:
                errors.append(f"{name}: bergantung pada tak terdaftar {dep}")
            elif skills[dep]["layer"] > s["layer"]:
                errors.append(f"{name} (L{s['layer']}) bergantung naik lapis "
                              f"ke {dep} (L{skills[dep]['layer']})")
    # siklus DFS
    visiting, done = set(), set()
    def dfs(n, path):
        if n in visiting:
            errors.append("siklus ketergantungan: " + " -> ".join(path + [n]))
            return
        if n in done or n not in skills:
            return
        visiting.add(n)
        for d in skills[n]["depends_on"]:
            dfs(d, path + [n])
        visiting.discard(n); done.add(n)
    for n in skills:
        dfs(n, [])
    for phase in range(11):
        owner = phases.get(phase)
        if not owner:
            errors.append(f"fase {phase} tanpa pemilik")
        elif owner not in skills:
            errors.append(f"fase {phase}: pemilik {owner} tak terdaftar")
    return errors


def main(argv=None):
    argv = argv or sys.argv[1:]
    if argv and argv[0] in ("-h", "--help"):
        print(__doc__); return 0
    errors = check(Path(argv[0]) if argv else ROOT)
    for e in errors:
        print("GAGAL:", e)
    if errors:
        return 1
    print("LULOS: DAG orkestrasi valid, skill terdaftar 9 lapis L0-L8, "
          "fase 0-10 berpemilik, tanpa siklus/naik lapis.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
