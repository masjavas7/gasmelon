#!/usr/bin/env python3
"""Render prompt teks per klip dari manifest (deterministik, < batas capability).

Menjalankan checker dahulu; manifest merah tidak dirender kecuali --force.
Pengecualian mutlak: klip tokoh fotorealistik tanpa reference_file
tokoh + keyframe first_frame approved ditolak render bahkan dengan
--force (gate realisme keyframe-first, vonis pemilik pilot terlihat
AI); --force hanya diagnostik untuk error lain.
Pakai: python3 tools/compile_prompts.py MANIFEST.json [--clip ID]
       [--out-dir DIR] [--force]
Tanpa --out-dir prompt dicetak ke stdout dipisah penanda klip;
jumlah karakter per klip dilaporkan ke stderr.

Selalu menulis prompt-pack.sha256 di samping keluaran (di --out-dir,
atau di folder manifest bila stdout): satu baris "<sha256>  <clip_id>"
per klip dari byte prompt + newline persis seperti file .txt, plus
baris terakhir "<sha256>  PROMPT-PACK" dari gabungan penanda+prompt
seluruh klip yang dirender. Approval pemilik mengikat hash ini;
hash berubah = approval turunan batal (AGENTS Bagian 3).
"""
import argparse
import hashlib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from manifest_lib import (COMBAT_MODES, check_manifest, load_manifest,  # noqa: E402
                          realism_gate_errors, render_clip)

COMBAT_PHYSICS_GUARD = (
    "[COMBAT_PHYSICS: grounded weight transfer, core engaged, "
    "camera orbits contact point, NEVER ragdoll, NEVER limp, NEVER teleport]"
)


def apply_combat_physics_guard(prompt: str, mode: str = "", max_chars: int = 3800) -> str:
    if (mode or "").lower() not in COMBAT_MODES:
        return prompt
    if COMBAT_PHYSICS_GUARD in prompt:
        return prompt
    candidate = f"{prompt}\n{COMBAT_PHYSICS_GUARD}"
    return candidate if len(candidate) <= max_chars else prompt


MODEL_ADAPTERS = {
    "generic": "",
    "kling": "[ADAPTER kling: continuous physics motion, sharp facial lock, motivated camera speed, zero morphing]",
    "seedance": "[ADAPTER seedance: crisp beat timing, dynamic weight transfer, grounded contact impact, clear eyeline]",
    "veo": "[ADAPTER veo: natural cinematic lighting, synchronized environmental foley & dialogue, 35mm film grain]",
    "sora": "[ADAPTER sora: continuous 3-layer spatial depth, realistic fabric & mist physics, coherent temporal flow]",
}


def adapt_prompt_for_model(prompt: str, target_model: str = "generic", max_chars: int = 3800) -> str:
    hint = MODEL_ADAPTERS.get((target_model or "generic").lower(), "")
    if not hint:
        return prompt
    candidate = f"{prompt}\n{hint}"
    if len(candidate) <= max_chars:
        return candidate
    return prompt


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("manifest")
    ap.add_argument("--clip", help="render satu clip_id saja")
    ap.add_argument("--out-dir", help="tulis <clip_id>.txt ke folder ini")
    ap.add_argument("--target-model", choices=sorted(MODEL_ADAPTERS), default="generic",
                    help="adaptor dialek model generator (default: generic)")
    ap.add_argument("--force", action="store_true",
                    help="render walau checker merah (diagnostik saja)")
    args = ap.parse_args()
    try:
        manifest = load_manifest(args.manifest)
    except (OSError, ValueError) as exc:
        print(f"GAGAL: manifest tidak terbaca: {exc}", file=sys.stderr)
        return 1
    errors, warnings = check_manifest(manifest, manifest_path=args.manifest)
    for w in warnings:
        print(f"PERINGATAN: {w}", file=sys.stderr)
    if errors and not args.force:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        print("GAGAL: checker merah; perbaiki manifest sebelum render.",
              file=sys.stderr)
        return 1
    clips = manifest.get("clips", [])
    if args.clip:
        clips = [c for c in clips if c.get("clip_id") == args.clip]
        if not clips:
            print(f"GAGAL: clip_id tidak ditemukan: {args.clip}", file=sys.stderr)
            return 1
    realism_errors = realism_gate_errors(
        manifest, manifest_path=args.manifest,
        clip_ids={c.get("clip_id") for c in clips})
    if realism_errors:
        for e in realism_errors:
            print(f"ERROR realisme: {e}", file=sys.stderr)
        print("GAGAL: render prompt video klip tokoh fotorealistik "
              "ditolak tanpa reference_file + keyframe approved; "
              "--force tidak menembus gate realisme.",
              file=sys.stderr)
        return 1
    out_dir = Path(args.out_dir) if args.out_dir else None
    if out_dir:
        out_dir.mkdir(parents=True, exist_ok=True)
    sha_lines = []
    pack_parts = []
    max_chars = int((manifest.get("project", {}).get("capability") or {}).get("max_prompt_chars") or 3800)
    for clip in clips:
        raw_prompt = render_clip(manifest, clip)
        guarded = apply_combat_physics_guard(raw_prompt, clip.get("mode", ""), max_chars=max_chars)
        prompt = adapt_prompt_for_model(guarded, args.target_model, max_chars=max_chars)
        print(f"{clip.get('clip_id')}: {len(prompt)} karakter", file=sys.stderr)
        digest = hashlib.sha256((prompt + "\n").encode("utf-8")).hexdigest()
        sha_lines.append(f"{digest}  {clip.get('clip_id')}")
        pack_parts.append(f"===== {clip.get('clip_id')} =====\n{prompt}")
        if out_dir:
            (out_dir / f"{clip.get('clip_id')}.txt").write_text(
                prompt + "\n", encoding="utf-8")
        else:
            print(f"===== {clip.get('clip_id')} =====")
            print(prompt)
    pack_digest = hashlib.sha256(
        ("\n".join(pack_parts) + "\n").encode("utf-8")).hexdigest()
    sha_lines.append(f"{pack_digest}  PROMPT-PACK")
    sha_path = (out_dir or Path(args.manifest).resolve().parent) \
        / "prompt-pack.sha256"
    sha_path.write_text("\n".join(sha_lines) + "\n", encoding="utf-8")
    print(f"sha256 prompt pack: {sha_path}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
