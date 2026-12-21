#!/usr/bin/env python3
"""Paket posting Attention War dari manifest + attention brief.

Menghasilkan caption panjang, varian pendek, komentar pin,
thumbnail 3 kata dari field project.attention dan judul —
bukan ditulis bebas sesudah film jadi.

Brand promosi hanya dari ``project.brand`` manifest (null = tanpa
baris promosi/ajakan ikuti; inti tidak membawa brand pemilik).
Placeholder contoh ("NamaBrandAnda") ditolak.

Gerbang rilis: paket posting hanya untuk film berlabel final —
CLI menolak (exit 1) bila ``outputs.release_verdict.status``
bukan "pass" (termasuk belum ada vonis), dan memverifikasi
``outputs.final_sha256`` terhadap ``outputs.final_path`` bila
keduanya tercatat. ``--draft`` menghasilkan paket berlabel
DRAFT/BUKAN RILIS untuk persiapan, bukan untuk diposting.
Pakai: python3 tools/paket_posting.py MANIFEST.json [--draft]
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path


def _is_placeholder(text) -> bool:
    if not text:
        return False
    t = str(text).strip().lower()
    return ("namabrandanda" in t.replace(" ", "")
            or "contoh.invalid" in t
            or (t.startswith("<") and t.endswith(">")))


def brand_lines(manifest) -> list[str]:
    """Baris promosi dari project.brand; brand null = tanpa baris."""
    brand = ((manifest.get("project") or {}).get("brand")) or {}
    for value in brand.values():
        if _is_placeholder(value):
            raise ValueError(
                f"brand placeholder {value!r} belum diganti brand "
                "proyek; placeholder tidak lolos paket posting")
    lines = []
    url = brand.get("url") or brand.get("credit_text")
    name = brand.get("name") or brand.get("watermark_text")
    if url:
        lines.append(f"🎬 Saksikan kisahnya di: {url}")
    if name:
        lines.append(f"📌 Ikuti {name} agar tidak ketinggalan "
                     "episode berikutnya!")
    return lines


def release_blockers(manifest, manifest_dir: Path) -> list[str]:
    """Alasan paket posting rilis ditolak (kosong = boleh rilis)."""
    outputs = manifest.get("outputs") or {}
    verdict = outputs.get("release_verdict") or {}
    blockers = []
    if verdict.get("status") != "pass":
        blockers.append(
            "outputs.release_verdict.status="
            f"{verdict.get('status')!r} (wajib 'pass' terikat hash "
            "file final; tanpa vonis bukan label final/rilis)")
        return blockers
    posting = (manifest.get("project") or {}).get("posting")
    entries = posting if isinstance(posting, list) else \
        ([posting] if isinstance(posting, dict) else [])
    for entry in entries:
        if entry.get("status_koneksi") not in (None, "terhubung"):
            blockers.append(
                f"posting {entry.get('platform')}: status_koneksi="
                f"{entry.get('status_koneksi')!r} belum terhubung; "
                "paket rilis tidak bisa diterbitkan")
        caption = str(entry.get("caption_final") or "")
        for url in entry.get("tautan_wajib_di_caption") or []:
            if str(url) not in caption:
                blockers.append(
                    f"posting {entry.get('platform')}: tautan "
                    f"{url} tidak di dalam caption_final")
    final_path, final_sha = (outputs.get("final_path"),
                             outputs.get("final_sha256"))
    if final_path and final_sha:
        path = Path(final_path)
        if not path.is_absolute():
            path = manifest_dir / path
        if not path.is_file():
            blockers.append(f"outputs.final_path tidak ditemukan: "
                            f"{final_path}")
        else:
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            if digest != str(final_sha).lower():
                blockers.append(
                    "outputs.final_sha256 tidak cocok dengan file "
                    f"final ({final_path}): vonis terikat file lain")
    return blockers


def build(manifest):
    p = manifest.get("project", {})
    a = p.get("attention") or {}
    title = p.get("title", "EPISODE BARU")
    hook = a.get("hook_text", title.upper())
    anchor = a.get("anchor_line", "")
    choice = a.get("binary_choice") or {}
    nxt = a.get("next_episode_title", "")
    lines = [f"🚨 {hook} 😱", "", title.upper(), ""]
    if a.get("synopsis"):
        lines += [a["synopsis"], ""]
    if anchor:
        lines += [f'"{anchor.upper()}"', ""]
    if a.get("cliffhanger"):
        lines += ["TAPI ADA YANG SALAH!", a["cliffhanger"], ""]
    if choice.get("a") and choice.get("b"):
        lines += ["🔥 SEKARANG KAMU HARUS MEMILIH!",
                  f"🅰️ {choice['a']}", f"🅱️ {choice['b']}",
                  "Tulis A atau B di komentar. Jangan cuma jadi "
                  "penonton, tentukan teori kamu!", ""]
    if nxt:
        lines.append(f"⚠️ EPISODE BERIKUTNYA: {nxt.upper()}!")
    lines += brand_lines(manifest)
    if a.get("hashtags"):
        lines.append(" ".join("#" + h.lstrip("#")
                              for h in a["hashtags"]))
    short = (f"{hook} {anchor} "
             + ("A atau B? Pilih di komentar!"
                if choice.get("a") else "")).strip()
    pin = (a.get("discussion_question", "")
           + " A atau B — pilihan terbanyak jadi arah teori "
             "episode berikutnya. 👇").strip()
    thumb = " ".join(hook.replace("!", "").split()[:3]).upper() + "!"
    return {"caption": "\n".join(lines), "varian_pendek": short,
            "komentar_pin": pin, "thumbnail_3_kata": thumb}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("manifest", type=Path)
    ap.add_argument("--draft", action="store_true",
                    help="paket persiapan berlabel DRAFT/BUKAN RILIS "
                         "tanpa vonis rilis pass; jangan diposting")
    args = ap.parse_args(argv)
    try:
        manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        print(f"Manifest tidak terbaca: {exc}", file=sys.stderr)
        return 2
    if not args.draft:
        blockers = release_blockers(manifest,
                                    args.manifest.resolve().parent)
        if blockers:
            for b in blockers:
                print(f"DITOLAK PAKET POSTING RILIS: {b}",
                      file=sys.stderr)
            print("Pakai --draft hanya untuk persiapan berlabel "
                  "DRAFT/BUKAN RILIS.", file=sys.stderr)
            return 1
    try:
        package = build(manifest)
    except ValueError as exc:
        print(f"DITOLAK: {exc}", file=sys.stderr)
        return 1
    if args.draft:
        print("DRAFT/BUKAN RILIS — paket persiapan, jangan diposting "
              "sebelum outputs.release_verdict.status='pass'.")
    for k, v in package.items():
        print(f"\n## {k}\n{v}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
