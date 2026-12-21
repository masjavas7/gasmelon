#!/usr/bin/env python3
"""Log dan laporan kalibrasi HOTNEWS.

Pakai:
  python3 tools/hotnews_calibration.py catat LOG.jsonl BRIEF.json \
      --retention-3s 0.62 --completion 0.41 --shares 120 \
      --leads 35 --corrections 0
  python3 tools/hotnews_calibration.py laporan LOG.jsonl

Skor brief dibandingkan dengan hasil rilis agar jangkar skor
dikalibrasi dari data akun sendiri, bukan satu video ramai.
"""
import argparse
import json
import sys
from pathlib import Path


def brief_of(data):
    if isinstance(data, dict) and isinstance(
            data.get("news_attention"), dict):
        return data["news_attention"]
    return data if isinstance(data, dict) else {}


def record(brief, metrics):
    scores = brief.get("scores") or {}
    return {
        "brief_id": brief.get("brief_id"),
        "mode": brief.get("mode"),
        "triage_class": brief.get("triage_class"),
        "scores": {k: scores.get(k) for k in
                   ("momentum", "bukti", "adaptasi", "risiko")},
        "metrics": metrics,
    }


def report(rows):
    lines = ["# Kalibrasi HOTNEWS", "",
             f"Rilis tercatat: {len(rows)}", ""]
    if len(rows) < 3:
        lines.append("Belum cukup data: kalibrasi dimulai sesudah "
                     "tiga rilis pertama.")
        return "\n".join(lines) + "\n"
    lines.append("| Brief | Momentum | Retensi 3 dtk | Selesai | "
                 "Bagikan | Lead | Koreksi |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|")
    for row in rows:
        m = row.get("metrics") or {}
        lines.append(
            f"| {row.get('brief_id', '-')} | "
            f"{(row.get('scores') or {}).get('momentum', '-')} | "
            f"{m.get('retention_3s', '-')} | "
            f"{m.get('completion', '-')} | {m.get('shares', '-')} | "
            f"{m.get('leads', '-')} | {m.get('corrections', '-')} |")
    lines.append("")
    high = [r for r in rows
            if (r.get("scores") or {}).get("momentum", 0) >= 4]
    low = [r for r in rows
           if (r.get("scores") or {}).get("momentum", 0) < 4]

    def avg(group, key):
        vals = [(r.get("metrics") or {}).get(key) for r in group]
        vals = [v for v in vals if isinstance(v, (int, float))]
        return round(sum(vals) / len(vals), 3) if vals else "-"

    lines.append(f"Momentum tinggi: retensi rata-rata "
                 f"{avg(high, 'retention_3s')}, lead rata-rata "
                 f"{avg(high, 'leads')}.")
    lines.append(f"Momentum rendah: retensi rata-rata "
                 f"{avg(low, 'retention_3s')}, lead rata-rata "
                 f"{avg(low, 'leads')}.")
    lines.append("Ubah jangkar skor hanya lewat CHANGELOG dan rules.")
    lines.append("")
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)
    catat = sub.add_parser("catat")
    catat.add_argument("log")
    catat.add_argument("brief")
    catat.add_argument("--retention-3s", type=float, required=True)
    catat.add_argument("--completion", type=float, required=True)
    catat.add_argument("--shares", type=int, required=True)
    catat.add_argument("--leads", type=int, required=True)
    catat.add_argument("--corrections", type=int, default=0)
    laporan = sub.add_parser("laporan")
    laporan.add_argument("log")
    args = parser.parse_args(argv)
    try:
        if args.cmd == "catat":
            brief = brief_of(json.loads(
                Path(args.brief).read_text(encoding="utf-8")))
            row = record(brief, {
                "retention_3s": args.retention_3s,
                "completion": args.completion,
                "shares": args.shares,
                "leads": args.leads,
                "corrections": args.corrections})
            with open(args.log, "a", encoding="utf-8") as handle:
                handle.write(json.dumps(row, ensure_ascii=False) + "\n")
            print(f"Kalibrasi dicatat: {row['brief_id']}")
        else:
            rows = [json.loads(line) for line in
                    Path(args.log).read_text(encoding="utf-8")
                    .splitlines() if line.strip()]
            print(report(rows))
    except (OSError, ValueError) as exc:
        print(f"GAGAL: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
