#!/usr/bin/env python3
"""Paket posting Attention War dari manifest + attention brief.

Menghasilkan caption panjang, varian pendek, komentar pin,
thumbnail 3 kata dari field project.attention dan judul —
bukan ditulis bebas sesudah film jadi.
Pakai: python3 tools/paket_posting.py MANIFEST.json
"""
import argparse
import json
from pathlib import Path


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
    lines += ["🎬 Saksikan kisahnya di: https://lajutube.my.id/",
              "📌 Ikuti https://www.facebook.com/masjavas agar "
              "tidak ketinggalan episode berikutnya!"]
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
    args = ap.parse_args(argv)
    manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    for k, v in build(manifest).items():
        print(f"\n## {k}\n{v}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
