#!/usr/bin/env python3
"""Paket generate per klip dari manifest: prompt + file referensi persis.

Menutup celah konsistensi tokoh yang bergantung ingatan agent:
untuk setiap klip di manifest, tool ini mengeluarkan folder berisi
  - PROMPT.txt    prompt hasil render manifest (manifest_lib,
                  sama persis dengan compile_prompts.py);
  - REFERENSI.txt daftar file sheet referensi yang WAJIB
                  dilampirkan saat generate klip itu, beserta
                  peran tiap asset (wajah/kostum/arena);
  - INFO.txt      fungsi klip, durasi, dialog terkunci, transisi
                  masuk/keluar bila tercatat di manifest.
Plus indeks paket.json + paket.md di folder keluaran.

Pemetaan asset -> file: field `reference_file` di manifest bila
ada (jalur relatif terhadap manifest atau repo); bila belum ada,
dipakai pemetaan nama tokoh serial ke
referensi-tokoh/ proyek. Asset tanpa sheet (warga,
narator, prop) ditandai eksplisit "tanpa sheet" agar tidak ada
yang mengira file-nya hilang. File referensi yang disebut tetapi
tidak ada di disk = GAGAL (exit 1), bukan peringatan diam-diam.

v1.18: checker wajib jalan dulu; manifest merah tidak
menghasilkan paket/prompt bersih. --force hanya diagnostik:
PROMPT.txt dan indeks diawali penanda TIDAK LOLOS dan exit
tetap 1. Render memakai manifest efektif (gate default
menyala) yang sama dengan yang dicek checker.

Hanya stdlib. Contoh:
  python3 tools/paket_generate.py proyek/episode-02/manifest.json
  python3 tools/paket_generate.py manifest.json --out paket-ep2 --clip C02
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from manifest_lib import (check_manifest, effective_manifest,  # noqa: E402
                          load_manifest, render_clip)

FORCE_MARKER = ("TIDAK LOLOS — DIAGNOSTIK SAJA (--force), "
                "CHECKER MERAH, JANGAN DIGENERATE")

REPO = Path(__file__).resolve().parent.parent
SHEET_DIR = REPO / "referensi-tokoh"
# Pemetaan nama asset serial -> sheet terkunci (bila manifest belum
# memuat reference_file). Nama dicocokkan persis, huruf kecil.
SHEET_BY_NAME = {
    "sang pahlawan": "sang-pahlawan-hero.jpg",
    "penguasa-bayangan": "penguasa-bayangan.webp",
    "bara": "petarung-api.webp",
    "penyihir-petir": "penyihir-petir.webp",
    "goro baja": "raksasa-baja.webp",
    "siluet": "siluet.webp",
    "balai desa gunung": "arena-balai-desa-gunung.webp",
}


def resolve_reference(asset: dict, manifest_dir: Path) -> Path | None:
    """File sheet untuk satu asset, atau None bila memang tanpa sheet."""
    ref = asset.get("reference_file")
    if ref:
        for base in (manifest_dir, REPO, Path.cwd()):
            candidate = (base / ref).resolve()
            if candidate.is_file():
                return candidate
        return Path(ref)  # disebut manifest tapi tidak ketemu: biar GAGAL di pemanggil
    name = (asset.get("name") or "").strip().lower()
    sheet = SHEET_BY_NAME.get(name)
    return (SHEET_DIR / sheet) if sheet else None


def clip_dialogue(clip: dict) -> list[str]:
    lines = []
    for beat in clip.get("beats", []):
        for d in beat.get("dialogue", []):
            lines.append(f"{d.get('speaker_id', '?')}: \"{d.get('text', '')}\" "
                         f"({d.get('start_sec', '?')}-{d.get('end_sec', '?')} dtk)")
    return lines


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        description="Keluarkan paket generate per klip: prompt + daftar file referensi wajib lampir.")
    ap.add_argument("manifest", type=Path)
    ap.add_argument("--out", type=Path, default=None,
                    help="folder keluaran (default: <folder manifest>/paket-generate)")
    ap.add_argument("--clip", default=None, help="hanya clip_id ini, mis. C02")
    ap.add_argument("--force", action="store_true",
                    help="paket diagnostik berpenanda TIDAK LOLOS "
                         "walau checker merah (exit tetap 1)")
    args = ap.parse_args(argv)

    if not args.manifest.is_file():
        print(f"Manifest tidak ditemukan: {args.manifest}", file=sys.stderr)
        return 2
    try:
        manifest = load_manifest(str(args.manifest))
    except (OSError, ValueError) as exc:
        print(f"Manifest tidak terbaca: {exc}", file=sys.stderr)
        return 2
    errors, warnings = check_manifest(
        manifest, manifest_path=str(args.manifest))
    for w in warnings:
        print(f"PERINGATAN: {w}", file=sys.stderr)
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        if not args.force:
            print("GAGAL: checker merah; paket generate tidak "
                  "dibuat dari manifest yang tidak lolos.",
                  file=sys.stderr)
            return 1
        print(f"{FORCE_MARKER}: {len(errors)} error checker; "
              "paket berpenanda dan exit tetap 1.",
              file=sys.stderr)
    manifest, _gate_errors = effective_manifest(manifest)
    assets = manifest.get("assets", {})
    clips = manifest.get("clips", [])
    if args.clip:
        clips = [c for c in clips if c.get("clip_id") == args.clip]
        if not clips:
            print(f"clip_id {args.clip} tidak ada di manifest.", file=sys.stderr)
            return 2
    out_dir = args.out or args.manifest.parent / "paket-generate"
    out_dir.mkdir(parents=True, exist_ok=True)

    index, missing = [], []
    for clip in clips:
        cid = clip.get("clip_id", "?")
        folder = out_dir / cid
        folder.mkdir(parents=True, exist_ok=True)
        prompt = render_clip(manifest, clip)
        if errors:
            prompt = f"{FORCE_MARKER}\n{prompt}"
        (folder / "PROMPT.txt").write_text(prompt + "\n", encoding="utf-8")

        refs = []
        for ref_id in clip.get("asset_refs", []):
            asset = assets.get(ref_id, {})
            sheet = resolve_reference(asset, args.manifest.parent)
            entry = {"asset_id": ref_id, "name": asset.get("name", ref_id),
                     "type": asset.get("type", "?"),
                     "reference_role": asset.get("reference_role", ""),
                     "file": str(sheet) if sheet else None,
                     "exists": bool(sheet and sheet.is_file())}
            if sheet and not sheet.is_file():
                missing.append(f"{cid}/{ref_id}: {sheet}")
            refs.append(entry)
        lines = [f"Referensi wajib lampir untuk klip {cid} "
                 f"({clip.get('function', '')}):", ""]
        for r in refs:
            if r["file"]:
                status = "ADA" if r["exists"] else "HILANG!"
                lines.append(f"- [{status}] {r['asset_id']} {r['name']}: {r['file']}")
                if r["reference_role"]:
                    lines.append(f"    peran: {r['reference_role']}")
            else:
                lines.append(f"- [tanpa sheet] {r['asset_id']} {r['name']} "
                             f"({r['type']}): cukup passport teks di prompt")
        (folder / "REFERENSI.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")

        info = [f"Klip {cid}: {clip.get('function', '')}",
                f"Durasi: {clip.get('duration_sec', '?')} detik",
                f"Status: {clip.get('status', '?')}",
                f"Prompt: {len(prompt)} karakter (PROMPT.txt)"]
        transisi = clip.get("transition") or clip.get("transisi")
        if transisi:
            info.append(f"Transisi: {transisi}")
        dialogue = clip_dialogue(clip)
        info.append("Dialog terkunci:" if dialogue else "Dialog terkunci: (tidak ada)")
        info += [f"  - {d}" for d in dialogue]
        (folder / "INFO.txt").write_text("\n".join(info) + "\n", encoding="utf-8")

        index.append({"clip_id": cid, "function": clip.get("function", ""),
                      "folder": str(folder), "prompt_chars": len(prompt),
                      "references": refs, "dialogue": dialogue})
        n_file = sum(1 for r in refs if r["file"])
        print(f"{cid}: prompt {len(prompt)} karakter, {n_file} file referensi "
              f"wajib lampir -> {folder}")

    (out_dir / "paket.json").write_text(
        json.dumps(index, indent=2, ensure_ascii=False), encoding="utf-8")
    md = (["# " + FORCE_MARKER, ""] if errors else []) + [
          "# Paket generate", "",
          f"Manifest: `{args.manifest}`", ""]
    for item in index:
        md.append(f"- **{item['clip_id']}** {item['function']} — "
                  f"{sum(1 for r in item['references'] if r['file'])} file referensi, "
                  f"prompt {item['prompt_chars']} karakter (`{item['clip_id']}/`)")
    (out_dir / "paket.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"Indeks: {out_dir}/paket.json + paket.md ({len(index)} klip)")
    if missing:
        print("GAGAL: file referensi disebut tetapi tidak ada:", file=sys.stderr)
        for m in missing:
            print(f"  - {m}", file=sys.stderr)
        return 1
    # Diagnostik --force tetap tidak lolos (exit 1).
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
