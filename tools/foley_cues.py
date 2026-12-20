#!/usr/bin/env python3
"""Ekstraktor Auto-Foley Cue Sheet & deteksi dead-air dari manifest.json.

Pakai: python3 tools/foley_cues.py MANIFEST.json [--json]
Membaca beats[].physical_facts dan beats[].sound pada tiap klip untuk
menghasilkan daftar cue foley bertimestamp serta menandai beat tanpa
audio (dead_air_risks).
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from manifest_lib import load_manifest  # noqa: E402


def extract_foley_cues(manifest):
    cues = []
    dead_air_risks = []
    for clip in manifest.get("clips", []):
        cid = clip.get("clip_id") or "?"
        for beat in clip.get("beats", []):
            bid = beat.get("id") or "?"
            start = beat.get("start_sec", 0.0)
            end = beat.get("end_sec", 0.0)
            sounds = [str(s).strip() for s in (beat.get("sound") or []) if str(s).strip()]
            facts = [str(f).strip() for f in (beat.get("physical_facts") or []) if str(f).strip()]
            has_dialogue = bool(beat.get("dialogue"))
            cues.append({
                "clip_id": cid,
                "beat_id": bid,
                "start_sec": start,
                "end_sec": end,
                "physical_facts": facts,
                "sound_cues": sounds,
                "has_dialogue": has_dialogue,
            })
            if not sounds and not has_dialogue:
                dead_air_risks.append(f"{cid}/{bid} ({start}-{end}s): tanpa sound/dialog")
    return {"total_beats": len(cues), "cues": cues, "dead_air_risks": dead_air_risks}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("manifest")
    ap.add_argument("--json", action="store_true", help="keluaran JSON")
    args = ap.parse_args()
    try:
        manifest = load_manifest(args.manifest)
    except (OSError, ValueError) as exc:
        print(f"GAGAL: manifest tidak terbaca: {exc}", file=sys.stderr)
        return 1
    report = extract_foley_cues(manifest)
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(f"# FOLEY CUE SHEET ({report['total_beats']} beats)")
        for c in report["cues"]:
            sfx = "; ".join(c["sound_cues"]) or "[KOSONG]"
            pf = "; ".join(c["physical_facts"]) or "-"
            print(f"- {c['clip_id']} {c['beat_id']} [{c['start_sec']}–{c['end_sec']}s] | SFX: {sfx} | Aksi fisik: {pf}")
        if report["dead_air_risks"]:
            print("\nPERINGATAN DEAD AIR:")
            for r in report["dead_air_risks"]:
                print(f"  - {r}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
