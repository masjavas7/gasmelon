#!/usr/bin/env python3
"""Checker pra-generate manifest: gerbang deterministik sebelum kuota dipakai.

Pakai: python3 tools/check_prompts.py MANIFEST.json [--stage plan|pilot|final] [--json]
Vonis jujur per stage: plan=PLAN_VALID (bukan siap generate),
pilot=READY_TO_GENERATE, final=READY_TO_RELEASE.
Keluar 0 bila lolos, 1 bila ada error. Peringatan tidak menggagalkan.

Episode baru wajib menyalakan project.dialogue_gate_5pintu dan
project.tempur_dialog_gate (salah satu menyalakan keduanya di
manifest_lib): field wajib kosong = error. Manifest lama tanpa gate
hanya peringatan untuk field yang sama; frasa dialog terlarang
pemilik selalu error. Checker merah = perbaiki manifest, jangan
generate dan jangan mengulang permintaan yang ditolak 403/kuota.

Mode horor-aksi menyalakan project.hero_kilat_gate (ledger Hero
Kilat ditegakkan; tanpa gate hanya peringatan). Keluaran --json
memuat clips[] berisi prompt_chars, margin, dan breakdown karakter
per seksi prompt agar pemadatan budget terarah (pelajaran Ep.7:
margin C01 hanya 10 karakter tanpa peringatan dini).
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from manifest_lib import (check_manifest, load_manifest,  # noqa: E402
                          prompt_stats, stage_verdict)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("manifest")
    ap.add_argument("--json", action="store_true", help="keluaran JSON")
    ap.add_argument("--stage", default="plan",
                    choices=("plan", "pilot", "final"),
                    help="stage vonis checker")
    args = ap.parse_args()
    try:
        manifest = load_manifest(args.manifest)
    except (OSError, ValueError) as exc:
        print(f"GAGAL: manifest tidak terbaca: {exc}", file=sys.stderr)
        return 1
    errors, warnings = check_manifest(manifest, manifest_path=args.manifest,
                                      stage=args.stage)
    verdict = stage_verdict(args.stage, errors)
    if args.json:
        max_chars = (manifest.get("project", {}).get("capability")
                     or {}).get("max_prompt_chars")
        clips_stats = []
        for clip in manifest.get("clips", []):
            try:
                clips_stats.append(prompt_stats(manifest, clip,
                                                max_chars=max_chars))
            except Exception as exc:  # render gagal sudah jadi error
                clips_stats.append({"clip_id": clip.get("clip_id"),
                                    "prompt_chars": None,
                                    "margin": None,
                                    "breakdown": {},
                                    "render_error": str(exc)})
        print(json.dumps({"pass": not errors, "stage": args.stage,
                          "verdict": verdict, "errors": errors,
                          "warnings": warnings,
                          "max_prompt_chars": max_chars,
                          "clips": clips_stats},
                         ensure_ascii=False, indent=2))
    else:
        for w in warnings:
            print(f"PERINGATAN: {w}")
        for e in errors:
            print(f"ERROR: {e}")
        clips = len(manifest.get("clips", []))
        if errors:
            print(f"{verdict}: {len(errors)} error, "
                  f"{len(warnings)} peringatan ({clips} klip). "
                  "Perbaiki manifest, jangan generate.")
        else:
            note = (" (rencana valid saja; belum siap generate/rilis)"
                    if args.stage == "plan" else "")
            print(f"{verdict}: {clips} klip, {len(warnings)} "
                  f"peringatan.{note}")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
