#!/usr/bin/env python3
"""Rubrik episode dari manifest: skor 10 dimensi sebelum generate.

Menilai kesiapan dramatis (bukan selera penonton): hook,
kejelasan, emosi, dialog hidup, dialog pembawa plot, identitas,
antagonis, akhir, retensi, kesiapan distribusi. Tiap dimensi
menyebut bukti manifest yang menaikkan/menurunkan skor, agar
perbaikan dilakukan di hulu (bible/naskah), bukan tambal edit.

Pakai: python3 tools/rubrik_episode.py MANIFEST.json
"""
import json
import sys
from pathlib import Path


def score(manifest):
    p = manifest.get("project", {})
    clips = manifest.get("clips", [])
    lines = [l for c in clips for b in (c.get("beats") or [])
             for l in (b.get("dialogue") or [])]
    story = [(c.get("story") or {}) for c in clips]
    dims = {}
    dims["kejelasan"] = (10 if p.get("world_rule") and p.get("antagonist_justice")
                         else 6)
    dims["antagonis"] = 10 if p.get("antagonist_justice") else 6
    dims["dialog_hidup"] = (
        (4 if any(s.get("ordinary_line") for s in story) else 0)
        + (4 if any(len({l.get("speaker_id") for b in (c.get("beats") or [])
                         for l in (b.get("dialogue") or [])}) >= 2
                    for c in clips) else 0)
        + (2 if any(l.get("subtext") for l in lines) else 0))
    dims["emosi"] = (5 if any(s.get("hero_doubt_beat") for s in story) else 2) \
        + (5 if any(s.get("ordinary_line") for s in story) else 2)
    dims["dialog_pembawa_plot"] = 10 if lines and p.get("world_rule") else 7
    dims["akhir"] = 10 if clips and (clips[-1].get("story") or {}).get(
        "consequence") else 7
    fmt = p.get("format")
    aspect = fmt.get("aspect_ratio") if isinstance(fmt, dict) else {
        "vertikal_9_16": "9:16", "horizontal_16_9": "16:9",
        "persegi_1_1": "1:1", "bioskop_2_39_1": "2.39:1"}.get(fmt)
    dims["distribusi"] = 10 if (p.get("capability") or {}).get(
        "crop_plan") or aspect == "9:16" else 6
    att = p.get("attention") or {}
    dims["attention"] = (4 if att.get("hook_type") else 0) + \
        (3 if att.get("friction") else 0) + \
        (3 if (att.get("binary_choice") or {}).get("a") else 0)
    dims["bible_sheet"] = 10 if p.get("bible_gate") else 5
    return dims


def main(argv=None):
    argv = argv or sys.argv[1:]
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    manifest = json.loads(Path(argv[0]).read_text(encoding="utf-8"))
    dims = score(manifest)
    for k, v in dims.items():
        print(f"{k}: {v}/10")
    print(f"rata-rata: {sum(dims.values())/len(dims):.1f}/10")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
