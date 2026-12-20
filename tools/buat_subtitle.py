#!/usr/bin/env python3
"""Susun SRT final dari JSON QC dialog per klip (timing audio aktual).

Masukan JSON salah satu bentuk:
  {"clips": [{"clip_id": "EP07-C01", "duration_sec": 10,
              "offset_sec": 0,              // opsional
              "lines": [{"line_id": "L01", "text": "Ikuti lampion merah",
                         "start_sec": 0.27, "end_sec": 1.73,
                         "status": "LULOS"}]}]}
  [{"clip_id": ..., "lines": [...]}, ...]          // daftar klip
  [{"text": ..., "start": 0.27, "end": 1.73}]      // entri datar global

Offset global: ``offset_sec`` eksplisit bila ada; selain itu kumulatif
``duration_sec`` klip sebelumnya (default 10 detik, satuan baku serial).
Teks subtitle mengikuti audio terucap dari QC, bukan naskah terkunci.
Baris berstatus AMBIGU tetap dimasukkan (teks terucap terbaik) tetapi
dilaporkan sebagai peringatan wajib vonis telinga pemilik; baris
berstatus GAGAL/HILANG dilewati dan dilaporkan.

Validasi: tumpang tindih antar-entri, durasi < 0,5 dtk, dan
> 20 karakter/detik adalah error (exit 1, SRT tidak ditulis) kecuali
--paksa. Durasi < 0,8 dtk dan > 17 karakter/detik = peringatan.

Contoh:
  python3 tools/buat_subtitle.py qc-dialog.json --out subtitle-ep07.srt
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

MIN_DURATION_ERROR = 0.5
MIN_DURATION_WARN = 0.8
MAX_CPS_ERROR = 20.0
MAX_CPS_WARN = 17.0
DEFAULT_CLIP_DURATION = 10.0


def _line_times(line: dict) -> tuple[float, float]:
    start = line.get("start_sec", line.get("start"))
    end = line.get("end_sec", line.get("end"))
    if start is None or end is None:
        raise ValueError(f"baris tanpa start/end: {line!r}")
    return float(start), float(end)


def build_entries(data) -> tuple[list[dict], list[str]]:
    """JSON QC -> entri subtitle global terurut + catatan lewatan."""
    notes: list[str] = []
    entries: list[dict] = []
    clips = data.get("clips") if isinstance(data, dict) else data
    if not isinstance(clips, list) or not clips:
        raise ValueError("JSON harus berisi daftar klip/entri tidak kosong")
    is_flat = all(isinstance(c, dict) and "text" in c and "lines" not in c
                  and "dialogue" not in c and "entries" not in c
                  for c in clips)
    if is_flat:
        clips = [{"clip_id": None, "offset_sec": 0.0, "lines": clips}]
    offset = 0.0
    for clip in clips:
        clip_offset = float(clip.get("offset_sec", offset))
        lines = (clip.get("lines") or clip.get("dialogue")
                 or clip.get("entries") or [])
        for line in lines:
            status = str(line.get("status", "LULOS")).upper()
            label = line.get("line_id") or clip.get("clip_id") or "?"
            if status in ("GAGAL", "HILANG", "MISSING"):
                notes.append(f"LEWATI baris {label} berstatus {status}: "
                             f"{line.get('text', '')!r}")
                continue
            start, end = _line_times(line)
            text = str(line.get("text", "")).strip()
            if not text:
                notes.append(f"LEWATI baris {label} teks kosong")
                continue
            if status == "AMBIGU":
                notes.append(f"PERINGATAN baris {label} AMBIGU: subtitle "
                             "memakai teks terucap terbaik, wajib vonis "
                             "telinga pemilik sebelum rilis")
            entries.append({
                "clip_id": clip.get("clip_id"),
                "line_id": line.get("line_id"),
                "text": text,
                "start": round(clip_offset + start, 3),
                "end": round(clip_offset + end, 3),
                "status": status,
            })
        offset = clip_offset + float(clip.get(
            "duration_sec", DEFAULT_CLIP_DURATION))
    entries.sort(key=lambda e: (e["start"], e["end"]))
    return entries, notes


def validate_entries(entries: list[dict]) -> tuple[list[str], list[str]]:
    """(errors, warnings) untuk entri subtitle global terurut."""
    errors, warnings = [], []
    prev = None
    for e in entries:
        label = e.get("line_id") or e["text"][:24]
        dur = e["end"] - e["start"]
        if dur <= 0:
            errors.append(f"{label}: durasi tidak positif "
                          f"({e['start']:.3f}->{e['end']:.3f})")
            continue
        if dur < MIN_DURATION_ERROR:
            errors.append(f"{label}: durasi {dur:.2f} dtk < "
                          f"{MIN_DURATION_ERROR} dtk")
        elif dur < MIN_DURATION_WARN:
            warnings.append(f"{label}: durasi {dur:.2f} dtk pendek "
                            f"(< {MIN_DURATION_WARN} dtk)")
        cps = len(e["text"]) / dur
        if cps > MAX_CPS_ERROR:
            errors.append(f"{label}: {cps:.1f} karakter/detik > "
                          f"{MAX_CPS_ERROR:g} (tidak terbaca)")
        elif cps > MAX_CPS_WARN:
            warnings.append(f"{label}: {cps:.1f} karakter/detik padat")
        if prev is not None and e["start"] < prev["end"]:
            errors.append(
                f"tumpang tindih: {prev.get('line_id') or prev['text'][:24]} "
                f"berakhir {prev['end']:.3f}, {label} mulai "
                f"{e['start']:.3f}")
        prev = e
    return errors, warnings


def format_timestamp(sec: float) -> str:
    ms = int(round(max(sec, 0.0) * 1000))
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def render_srt(entries: list[dict]) -> str:
    blocks = []
    for i, e in enumerate(entries, 1):
        blocks.append(f"{i}\n{format_timestamp(e['start'])} --> "
                      f"{format_timestamp(e['end'])}\n{e['text']}")
    return "\n\n".join(blocks) + ("\n" if blocks else "")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        description="Susun SRT dari JSON QC dialog per klip.")
    ap.add_argument("qc_json", type=Path)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--paksa", action="store_true",
                    help="tulis SRT meski ada error validasi")
    args = ap.parse_args(argv)
    try:
        data = json.loads(args.qc_json.read_text(encoding="utf-8"))
        entries, notes = build_entries(data)
    except (OSError, ValueError) as exc:
        print(f"GAGAL: masukan tidak terbaca: {exc}", file=sys.stderr)
        return 1
    errors, warnings = validate_entries(entries)
    for note in notes:
        print(note)
    for w in warnings:
        print(f"PERINGATAN: {w}")
    for err in errors:
        print(f"ERROR: {err}", file=sys.stderr)
    if errors and not args.paksa:
        print("SRT tidak ditulis; perbaiki timing/teks atau pakai --paksa.",
              file=sys.stderr)
        return 1
    args.out.write_text(render_srt(entries), encoding="utf-8")
    print(f"SRT selesai: {args.out} ({len(entries)} entri, "
          f"{len(errors)} error, {len(warnings)} peringatan)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
