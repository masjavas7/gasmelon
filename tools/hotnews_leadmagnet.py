#!/usr/bin/env python3
"""Paket lead magnet HOTNEWS dari brief yang lolos checker.

Pakai: python3 tools/hotnews_leadmagnet.py BRIEF.json [--out DIR]
Menghasilkan ledger satu halaman dan kerangka carousel dari
ledger yang sama dengan film/opini, bukan tulisan ulang manual.
Menolak brief yang gagal checker stage brief.
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_hotnews import check_brief, parse_time  # noqa: E402

STATUS_LABEL = {
    "terbukti": "TERBUKTI",
    "resmi_dugaan": "DUGAAN RESMI",
    "bantahan": "BANTAHAN",
    "dilaporkan": "DILAPORKAN",
    "belum_terverifikasi": "BELUM TERVERIFIKASI",
    "hoaks_terbantah": "HOAKS TERBANTAH",
}


def brief_of(data):
    if isinstance(data, dict) and isinstance(
            data.get("news_attention"), dict):
        return data["news_attention"]
    return data if isinstance(data, dict) else {}


def build_package(brief):
    claims = [c for c in brief.get("claims") or []
              if isinstance(c, dict)]
    ledger = [f"# Ledger Satu Halaman — {brief.get('brief_id', '-')}",
              "",
              f"Isu: {brief.get('issue', '-')}",
              f"Diperiksa: {brief.get('checked_at', '-')} | "
              f"Berlaku sampai: {brief.get('berlaku_sampai', '-')}",
              ""]
    for status, label in STATUS_LABEL.items():
        rows = [c for c in claims if c.get("status") == status]
        if not rows:
            continue
        ledger.append(f"## {label}")
        ledger.append("")
        for claim in rows:
            ledger.append(f"- {claim.get('claim', '-')} "
                          f"(sumber: {claim.get('source', '-')}, "
                          f"{claim.get('source_at', '-')})")
        ledger.append("")
    ledger.append(f"Pertanyaan diskusi: "
                  f"{brief.get('friction_question', '-')}")
    ledger.append("")
    ledger.append("Ledger ini memisahkan fakta, dugaan, dan "
                  "bantahan. Status berubah bila dokumen baru "
                  "mengubahnya; catatan koreksi diterbitkan terbuka.")
    ledger.append("")

    carousel = ["# Kerangka Carousel HOTNEWS", "",
                f"1. Sampul: {brief.get('hook_0_3', '-')}",
                "2. Yang sudah jelas: klaim terbukti dan proses resmi.",
                "3. Yang masih dugaan: label status dan sumbernya.",
                "4. Bantahan: sisi yang sering terlewat.",
                "5. Lubang puzzle: yang belum diketahui.",
                f"6. Pertanyaan: {brief.get('friction_question', '-')}",
                f"7. CTA: {(brief.get('lead_magnet') or {}).get('cta', '-')}",
                ""]
    return "\n".join(ledger), "\n".join(carousel)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("brief")
    parser.add_argument("--out", help="folder keluaran")
    parser.add_argument("--now", help="waktu penilaian ISO-8601")
    args = parser.parse_args(argv)
    try:
        brief = brief_of(json.loads(
            Path(args.brief).read_text(encoding="utf-8")))
    except (OSError, ValueError) as exc:
        print(f"GAGAL: brief tidak terbaca: {exc}", file=sys.stderr)
        return 1
    now = parse_time(args.now) if args.now else None
    errors, warnings = check_brief(brief, stage="brief", now=now)
    if errors:
        for error in errors:
            print("ERROR:", error, file=sys.stderr)
        print("HOTNEWS_GAGAL: paket lead magnet tidak dibuat.",
              file=sys.stderr)
        return 1
    ledger, carousel = build_package(brief)
    if args.out:
        out = Path(args.out)
        out.mkdir(parents=True, exist_ok=True)
        (out / "ledger-satu-halaman.md").write_text(
            ledger, encoding="utf-8")
        (out / "kerangka-carousel.md").write_text(
            carousel, encoding="utf-8")
        print(f"Paket lead magnet ditulis: {out} "
              f"({len(warnings)} peringatan checker)")
    else:
        print(ledger)
        print(carousel)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
