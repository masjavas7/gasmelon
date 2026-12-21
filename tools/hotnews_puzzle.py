#!/usr/bin/env python3
"""Generator papan puzzle HOTNEWS dari brief JSON.

Pakai:
  python3 tools/hotnews_puzzle.py BRIEF.json [--out PAPAN.md]

Menghasilkan laporan Markdown: ringkasan brief, matriks
klaim-aset visual, garis waktu potongan, lubang puzzle,
kontradiksi yang harus dijawab, kesiapan lead magnet, dan
tindakan berikutnya. Alat ini menyusun, bukan memverifikasi;
status tetap berasal dari ledger dan verifier.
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


def build_report(brief):
    claims = [c for c in brief.get("claims") or []
              if isinstance(c, dict)]
    assets = [a for a in brief.get("visual_evidence") or []
              if isinstance(a, dict)]
    lines = []
    lines.append(f"# Papan Puzzle HOTNEWS — {brief.get('brief_id', '-')}")
    lines.append("")
    lines.append(f"- Isu: {brief.get('issue', '-')}")
    lines.append(f"- Mode: {brief.get('mode', '-')} | "
                 f"Triase: {brief.get('triage_class', '-')} | "
                 f"Keadaan: {brief.get('lifecycle_state', '-')}")
    lines.append(f"- Diperiksa: {brief.get('checked_at', '-')} | "
                 f"Berlaku sampai: {brief.get('berlaku_sampai', '-')}")
    scores = brief.get("scores") or {}
    lines.append("- Skor: " + ", ".join(
        f"{k}={scores.get(k, '-')}" for k in
        ("momentum", "bukti", "adaptasi", "risiko")))
    lines.append("")
    lines.append("## Matriks klaim dan aset")
    lines.append("")
    lines.append("| Klaim | Status | Tingkat | Aset visual |")
    lines.append("|---|---|---|---|")
    gaps = []
    for claim in claims:
        cid = claim.get("claim_id", "-")
        linked = [a for a in assets
                  if cid in (a.get("claim_ids") or [])]
        cell = ", ".join(
            f"{a.get('asset_id', '-')} "
            f"({a.get('verification_status', '-')}/"
            f"{a.get('used_in_film_as', '-')})" for a in linked) or "-"
        lines.append(f"| {cid}: {claim.get('claim', '-')} | "
                     f"{claim.get('status', '-')} | "
                     f"{claim.get('evidence_tier', '-')} | {cell} |")
        if claim.get("core_claim") and not any(
                a.get("verification_status") == "terverifikasi"
                for a in linked):
            gaps.append(f"Klaim inti {cid} belum punya aset visual "
                        "terverifikasi.")
        if not linked:
            gaps.append(f"Klaim {cid} belum punya potongan visual.")
    lines.append("")
    lines.append("## Garis waktu potongan")
    lines.append("")
    timed = sorted(
        assets,
        key=lambda a: str(a.get("captured_at")
                          or a.get("first_seen_at") or ""))
    if timed:
        for asset in timed:
            lines.append(
                f"- {asset.get('captured_at') or asset.get('first_seen_at', '-')} "
                f"— {asset.get('asset_id', '-')} "
                f"({asset.get('type', '-')}, "
                f"{asset.get('verification_status', '-')}) "
                f"dari {asset.get('source', '-')}")
    else:
        lines.append("- Belum ada aset visual.")
        gaps.append("Papan belum punya aset visual sama sekali.")
    lines.append("")
    lines.append("## Kontradiksi dan bantahan")
    lines.append("")
    denials = [c for c in claims if c.get("status") == "bantahan"]
    refuted = [a for a in assets
               if a.get("verification_status") == "terbantah"]
    if denials:
        for claim in denials:
            lines.append(f"- Bantahan {claim.get('claim_id', '-')}: "
                         f"{claim.get('claim', '-')}")
    else:
        lines.append("- Bantahan material belum tercatat.")
        gaps.append("Bantahan material belum tercatat di ledger.")
    for asset in refuted:
        lines.append(f"- Aset terbantah {asset.get('asset_id', '-')}: "
                     "hanya untuk segmen membongkar hoaks.")
    partial = [a for a in assets
               if a.get("verification_status") == "sebagian"]
    for asset in partial:
        gaps.append(f"Aset {asset.get('asset_id', '-')} baru sebagian: "
                    "pisahkan yang diketahui dan belum di layar.")
    lines.append("")
    lines.append("## Lubang puzzle")
    lines.append("")
    if gaps:
        lines.extend(f"- {gap}" for gap in gaps)
    else:
        lines.append("- Tidak ada lubang struktural yang terdeteksi.")
    lines.append("")


    lines.append("## Detektor kontradiksi")
    lines.append("")
    contradictions = []
    claim_by_id = {c.get("claim_id"): c for c in claims}
    for asset in assets:
        captured = str(asset.get("captured_at") or "")
        for cid in asset.get("claim_ids") or []:
            claim = claim_by_id.get(cid) or {}
            source_at = str(claim.get("source_at") or "")
            if captured and source_at and captured > source_at:
                contradictions.append(
                    f"Aset {asset.get('asset_id', '-')} direkam "
                    f"sesudah sumber klaim {cid} terbit; periksa "
                    "apakah aset benar mendukung klaim itu.")
        if asset.get("verification_status") == "terverifikasi" and \
                asset.get("rights_status") == "belum_jelas":
            contradictions.append(
                f"Aset {asset.get('asset_id', '-')} terverifikasi "
                "tetapi haknya belum jelas; belum boleh disisipkan.")
    statuses = {c.get("status") for c in claims}
    if "terbukti" in statuses and "bantahan" in statuses:
        contradictions.append(
            "Ledger memuat klaim terbukti dan bantahan sekaligus; "
            "pastikan keduanya tentang hal yang berbeda.")
    if contradictions:
        lines.extend(f"- {item}" for item in contradictions)
    else:
        lines.append("- Tidak ada kontradiksi struktural terdeteksi; "
                     "penilaian manusia tetap wajib.")
    lines.append("")
    lines.append("## Graf sumber")
    lines.append("")
    groups = {}
    for claim in claims:
        group = claim.get("independent_source_group") or "-"
        groups.setdefault(group, []).append(
            f"{claim.get('claim_id', '-')} "
            f"({claim.get('evidence_tier', '-')})")
    if groups:
        for group in sorted(groups):
            lines.append(f"- {group}: {', '.join(groups[group])}")
        if len(groups) < 2:
            lines.append("- Peringatan: seluruh ledger ditopang satu "
                         "grup sumber.")
    else:
        lines.append("- Belum ada klaim bersumber.")
    lines.append("")
    lines.append("## Lead magnet")
    lines.append("")
    lead = brief.get("lead_magnet") or {}
    if lead.get("enabled"):
        lines.append(f"- Penawaran: {lead.get('offer', '-')}")
        lines.append(f"- CTA: {lead.get('cta', '-')}")
        lines.append(f"- Aset siap: {lead.get('asset_ready', '-')}")
        lines.append(f"- Metrik: {lead.get('metric', '-')}")
    else:
        lines.append("- Lead magnet tidak diaktifkan pada brief ini.")
    lines.append("")
    lines.append("## Tindakan berikutnya")
    lines.append("")
    if gaps:
        lines.append("- Tutup lubang puzzle di atas atau turunkan "
                     "klaim yang bergantung padanya.")
    lines.append("- Jalankan checker HOTNEWS stage preflight sebelum "
                 "generate dan sebelum posting.")
    lines.append("- Perbarui papan setiap status klaim atau aset berubah.")
    lines.append("")
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("brief")
    parser.add_argument("--out", help="file Markdown keluaran")
    args = parser.parse_args(argv)
    try:
        data = json.loads(Path(args.brief).read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        print(f"GAGAL: brief tidak terbaca: {exc}", file=sys.stderr)
        return 1
    report = build_report(brief_of(data))
    if args.out:
        Path(args.out).write_text(report, encoding="utf-8")
        print(f"Papan puzzle ditulis: {args.out}")
    else:
        print(report)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
