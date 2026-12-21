#!/usr/bin/env python3
"""Bandingkan dialog terkunci manifest melawan transkrip klip mentah.

Pakai: python3 tools/transcript_diff.py MANIFEST.json TRANSKRIP.txt
       [--clip ID] [--lenient|--release] [--json]
       [--accepted-extra "Sekarang"]
Transkrip boleh .txt biasa atau .json kata bertimestamp:
  {"words": [{"word": "Ikuti", "start": 0.27, "end": 0.6,
              "prob": 0.9, "no_speech_prob": 0.01}]}
  (juga menerima {"segments": [{"words": [...], "no_speech_prob": ..}]}
   dan daftar kata polos.)

Status per baris (pelajaran Ep.7):
  LULOS  - kata-per-kata persis dan probabilitas kata cukup.
  AMBIGU - hanya cocok sesudah normalisasi fonetik Indonesia terbatas
           (liat/lihat, dintang/dentang, token terpecah "dentang kan"
           / "selain dangku"), probabilitas kata kunci rendah, atau
           kata tambahan belum diterima. AMBIGU tidak pernah auto-lolos:
           wajib vonis telinga pemilik.
  GAGAL  - baris hilang/berubah makna (tidak ada jendela mirip).
Kata tambahan yang dicatat pemilik (manifest ``accepted_extra`` per
klip/baris atau --accepted-extra, mis. "Sekarang" bisikan peniru
Ep.7 C03) dilaporkan terpisah, bukan kegagalan. Frasa halusinasi
outro Whisper ("terima kasih kerana menonton" dsb.) dikenali dan
dilaporkan terpisah; tanpa bukti no_speech/probabilitas rendah ia
tetap AMBIGU, bukan diam-diam dibuang.

AMBIGU adalah UNVERIFIABLE: dialog belum terbukti kata-per-kata
(lihat contract/dialog-mode.md "UNVERIFIABLE memblokir"). Mode
--release (gerbang label final/rilis): AMBIGU/UNVERIFIABLE = exit 1,
tidak pernah 0; --lenient dilarang digabung dengan --release.
Tanpa --release perilaku lama dipertahankan: AMBIGU exit 3
(menunggu vonis telinga), --lenient exit 0 selama tidak ada GAGAL —
tetapi laporan tetap berlabel UNVERIFIABLE agar tidak terbaca lolos.
Transkrip yang dilewati/tidak ada bukan masukan sah tool ini:
file hilang/tak terbaca = GAGAL exit 1, dan ketiadaan alat
transkripsi dicegah di hulu oleh tools/preflight_audio.py.

Exit: 0 lolos (atau --lenient tanpa baris gagal), 1 gagal
(atau AMBIGU/UNVERIFIABLE dalam --release),
3 ambigu menunggu vonis telinga (mode non-rilis saja).
"""
import argparse
import difflib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from manifest_lib import (load_manifest, manifest_dialogue,  # noqa: E402
                          normalize_tokens)

LULOS, AMBIGU, GAGAL = "LULOS", "AMBIGU", "GAGAL"
UNVERIFIABLE = "UNVERIFIABLE"  # label rilis untuk AMBIGU/dilewati
LOW_PROB = 0.35
PHONETIC_RATIO_MIN = 0.85

# Peta fonetik terbatas: hanya varian dengar yang terbukti di produksi.
_PHONETIC_MAP = {
    "liat": "lihat", "dintang": "dentang", "tarek": "tarik",
    "nggak": "tidak", "gak": "tidak", "udah": "sudah",
    "aja": "saja", "banget": "sangat",
}
OUTRO_HALLUCINATIONS = [
    "terima kasih kerana menonton", "terima kasih karena menonton",
    "terima kasih telah menonton", "jangan lupa subscribe",
    "jangan lupa like dan subscribe", "sampai jumpa di video berikutnya",
    "thank you for watching", "thanks for watching",
]


def phonetic_token(token: str) -> str:
    t = token.lower()
    t = _PHONETIC_MAP.get(t, t)
    t = t.replace("ph", "f").replace("sy", "s").replace("kh", "k")
    t = t.replace("dj", "j").replace("tj", "c").replace("oe", "u")
    t = re.sub(r"(.)\1+", r"\1", t)          # huruf ganda runtuh
    if len(t) > 3 and t.endswith("h"):
        t = t[:-1]
    return t


def phonetic_join(tokens) -> str:
    """Gabung token fonetik; token terpecah ASR menyatu kembali."""
    return "".join(phonetic_token(t) for t in tokens)


def _ratio(a: str, b: str) -> float:
    return difflib.SequenceMatcher(a=a, b=b, autojunk=False).ratio()


def _find_window(expected_tokens, heard_tokens, cursor):
    """Jendela kata terdengar terbaik untuk satu baris terkunci.

    Mengembalikan (start_idx, end_idx, exact, ratio_fonetik).
    Pencarian sesudah cursor agar urutan baris terjaga.
    """
    n = len(expected_tokens)
    exp_join = phonetic_join(expected_tokens)
    best = None
    for size in range(max(1, n - 2), n + 3):
        for i in range(cursor, len(heard_tokens) - size + 1):
            window = heard_tokens[i:i + size]
            if window == expected_tokens:
                return i, i + size, True, 1.0
            r = _ratio(exp_join, phonetic_join(window))
            if best is None or r > best[3]:
                best = (i, i + size, False, r)
    return best if best else (None, None, False, 0.0)


def _strip_phrases(tokens, phrases):
    """Buang frasa dari aliran; kembalikan (sisa, temuan, indeks asal)."""
    remaining, found = list(tokens), []
    kept = list(range(len(tokens)))
    for phrase in phrases:
        pt = normalize_tokens(phrase)
        if not pt:
            continue
        i = 0
        while i <= len(remaining) - len(pt):
            if remaining[i:i + len(pt)] == pt:
                found.append(phrase)
                del remaining[i:i + len(pt)]
                del kept[i:i + len(pt)]
            else:
                i += 1
    return remaining, found, kept


def classify_dialogue(lines, heard_words, accepted_extra=()):
    """Vonis dialog terkunci vs kata terdengar.

    lines: [(clip_id, line_dict)] dari manifest_dialogue().
    heard_words: [{"word","start","end","prob","no_speech_prob"}]
    (start/end/prob boleh None untuk transkrip teks polos).
    accepted_extra: frasa kata tambahan yang diterima pemilik.
    """
    heard_tokens = []
    for w in heard_words:
        heard_tokens.extend(normalize_tokens(str(w.get("word", ""))))
    # Indeks token -> kata asal (untuk timing/probabilitas jendela).
    token_word_idx = []
    for wi, w in enumerate(heard_words):
        token_word_idx.extend([wi] * len(normalize_tokens(str(w.get("word", "")))))

    accepted = list(accepted_extra)
    for _, line in lines:
        accepted.extend(line.get("accepted_extra") or [])
    work_tokens, accepted_found, kept1 = _strip_phrases(heard_tokens,
                                                        accepted)
    outro_tokens, outro_found, kept2 = _strip_phrases(
        work_tokens, OUTRO_HALLUCINATIONS)
    # Indeks token aliran kerja -> indeks token asal (timing/prob sah).
    origin_idx = [kept1[k] for k in kept2]
    outro_evidence = any(
        (w.get("no_speech_prob") or 0) >= 0.5
        or (w.get("prob") is not None and w["prob"] < LOW_PROB)
        for w in heard_words) if outro_found else False

    results, cursor, consumed = [], 0, set()
    for clip_id, line in lines:
        expected = normalize_tokens(line.get("text", ""))
        i, j, exact, ratio = _find_window(expected, outro_tokens, cursor)
        entry = {"clip_id": clip_id, "line_id": line.get("line_id"),
                 "speaker_id": line.get("speaker_id"),
                 "text": line.get("text"), "status": GAGAL,
                 "heard": None, "phonetic_ratio": round(ratio, 3),
                 "planned_start_sec": line.get("start_sec"),
                 "heard_start_sec": None, "delta_sec": None,
                 "min_word_prob": None, "catatan": ""}
        if i is not None and (exact or ratio >= PHONETIC_RATIO_MIN):
            entry["heard"] = " ".join(outro_tokens[i:j])
            consumed.update(range(i, j))
            cursor = j
            if token_word_idx:
                wi = [token_word_idx[origin_idx[k]] for k in range(i, j)]
                starts = [heard_words[k].get("start") for k in wi]
                probs = [heard_words[k].get("prob") for k in wi
                         if heard_words[k].get("prob") is not None]
                if starts and starts[0] is not None:
                    entry["heard_start_sec"] = round(float(starts[0]), 3)
                    if line.get("start_sec") is not None:
                        entry["delta_sec"] = round(
                            float(starts[0]) - float(line["start_sec"]), 3)
                if probs:
                    entry["min_word_prob"] = round(min(probs), 3)
            if exact and (entry["min_word_prob"] is None
                          or entry["min_word_prob"] >= LOW_PROB):
                entry["status"] = LULOS
            elif exact:
                entry["status"] = AMBIGU
                entry["catatan"] = ("kata persis tetapi probabilitas kata "
                                    f"{entry['min_word_prob']} rendah; "
                                    "wajib vonis telinga pemilik")
            else:
                entry["status"] = AMBIGU
                entry["catatan"] = ("hanya cocok fonetik "
                                    f"(rasio {ratio:.2f}); wajib vonis "
                                    "telinga pemilik, bukan auto-lolos")
        else:
            entry["catatan"] = "baris hilang/berubah: tidak ada jendela mirip"
        results.append(entry)

    extra = [t for idx, t in enumerate(outro_tokens) if idx not in consumed]
    statuses = {r["status"] for r in results}
    if GAGAL in statuses:
        overall = GAGAL
    elif AMBIGU in statuses or extra or (outro_found and not outro_evidence):
        overall = AMBIGU
    else:
        overall = LULOS
    return {
        "status": overall,
        "pass": overall == LULOS,
        # Vonis skema bersama audio_ledger: pass|fail|unverifiable.
        # AMBIGU tidak pernah "pass": belum terbukti kata-per-kata.
        "verdict": ("pass" if overall == LULOS
                    else "fail" if overall == GAGAL else "unverifiable"),
        "unverifiable": overall == AMBIGU,
        "lines_checked": len(results),
        "lines": results,
        "missing_lines": [r for r in results if r["status"] == GAGAL],
        "ambiguous_lines": [r for r in results if r["status"] == AMBIGU],
        "extra_words": extra,
        "accepted_extra_found": accepted_found,
        "outro_hallucinations": outro_found,
        "outro_evidence_no_speech": outro_evidence,
    }


def load_heard_words(path: Path) -> list[dict]:
    """Transkrip .txt polos atau .json kata bertimestamp -> daftar kata."""
    text = path.read_text(encoding="utf-8")
    if path.suffix.lower() != ".json":
        return [{"word": t, "start": None, "end": None, "prob": None}
                for t in normalize_tokens(text)]
    data = json.loads(text)
    words = []
    if isinstance(data, dict) and isinstance(data.get("segments"), list):
        for seg in data["segments"]:
            for w in seg.get("words") or []:
                words.append({**w, "no_speech_prob":
                              w.get("no_speech_prob",
                                    seg.get("no_speech_prob"))})
    elif isinstance(data, dict):
        words = data.get("words") or []
    elif isinstance(data, list):
        words = data
    out = []
    for w in words:
        if isinstance(w, str):
            out.append({"word": w, "start": None, "end": None, "prob": None})
        else:
            out.append({"word": w.get("word", w.get("text", "")),
                        "start": w.get("start"), "end": w.get("end"),
                        "prob": w.get("prob", w.get("probability")),
                        "no_speech_prob": w.get("no_speech_prob")})
    return out


def release_exit_code(report, release: bool = False,
                      lenient: bool = False) -> int:
    """Exit code vonis transkrip; mode rilis memblokir UNVERIFIABLE."""
    if report["status"] == GAGAL:
        return 1
    if report["status"] == AMBIGU:
        if release:
            return 1  # UNVERIFIABLE memblokir label final/rilis
        return 0 if lenient else 3
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("manifest")
    ap.add_argument("transcript")
    ap.add_argument("--clip", help="periksa satu clip_id saja")
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--lenient", action="store_true",
                      help="AMBIGU/kata tambahan jadi peringatan "
                           "berlabel UNVERIFIABLE (exit 0 selama "
                           "tidak ada baris GAGAL); bukan untuk rilis")
    mode.add_argument("--release", action="store_true",
                      help="mode rilis/label final: AMBIGU = "
                           "UNVERIFIABLE = exit 1 (memblokir)")
    ap.add_argument("--accepted-extra", action="append", default=[],
                    metavar="FRASA",
                    help="kata tambahan yang diterima pemilik; boleh diulang")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    try:
        manifest = load_manifest(args.manifest)
        heard = load_heard_words(Path(args.transcript))
    except (OSError, ValueError) as exc:
        print(f"GAGAL: masukan tidak terbaca: {exc}", file=sys.stderr)
        return 1
    lines = manifest_dialogue(manifest, args.clip)
    # accepted_extra tingkat klip di manifest ikut dihormati.
    clip_extra = []
    for clip in manifest.get("clips", []):
        if args.clip and clip.get("clip_id") != args.clip:
            continue
        clip_extra.extend(clip.get("accepted_extra") or [])
    if not lines:
        print("GAGAL: tidak ada dialog terkunci untuk diperiksa",
              file=sys.stderr)
        return 1
    report = classify_dialogue(lines, heard,
                               accepted_extra=[*args.accepted_extra,
                                               *clip_extra])
    report["release"] = bool(args.release)
    # Kompatibilitas laporan lama.
    report["exact"] = report["status"] == LULOS and not report["extra_words"]
    report["absent_words"] = [
        t for r in report["missing_lines"]
        for t in normalize_tokens(r["text"] or "")]
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        for r in report["lines"]:
            delta = (f", delta timing {r['delta_sec']:+.2f} dtk"
                     if r["delta_sec"] is not None else "")
            print(f"[{r['status']}] {r['clip_id']}/{r['line_id']} "
                  f"{r['speaker_id']}: \"{r['text']}\""
                  + (f" terdengar \"{r['heard']}\"" if r["heard"] else "")
                  + delta
                  + (f" — {r['catatan']}" if r["catatan"] else ""))
        if report["accepted_extra_found"]:
            print("KATA TAMBAHAN DITERIMA PEMILIK: "
                  + ", ".join(report["accepted_extra_found"]))
        if report["outro_hallucinations"]:
            print("HALUSINASI OUTRO WHISPER: "
                  + ", ".join(report["outro_hallucinations"])
                  + (" (bukti no_speech/prob rendah ada)"
                     if report["outro_evidence_no_speech"]
                     else " (tanpa bukti no_speech: tetap AMBIGU)"))
        if report["extra_words"]:
            label = ("PERINGATAN kata tambahan" if args.lenient
                     else "KATA TAMBAHAN BELUM DITERIMA")
            print(f"{label}: {' '.join(report['extra_words'])}")
        label = report["status"]
        if report["status"] == AMBIGU:
            label = f"{AMBIGU}/{UNVERIFIABLE}"
        print(f"{label}: {report['lines_checked']} baris "
              f"diperiksa, {len(report['missing_lines'])} gagal, "
              f"{len(report['ambiguous_lines'])} ambigu, "
              f"{len(report['extra_words'])} kata tambahan.")
        if report["status"] == AMBIGU:
            print("UNVERIFIABLE: dialog belum terbukti kata-per-kata; "
                  + ("mode --release memblokir label final/rilis."
                     if args.release else
                     "wajib vonis telinga pemilik; --release akan "
                     "memblokir (exit 1)."))
    return release_exit_code(report, release=args.release,
                             lenient=args.lenient)


if __name__ == "__main__":
    raise SystemExit(main())


def combine_variation_reports(reports: dict) -> str:
    """Konsensus vonis dari variasi transkrip (VAD/tanpa VAD/denoise).

    LULOS hanya bila mayoritas variasi LULOS (variasi denoise yang
    merusak dialog tidak memveto dua lintasan persis); satu variasi
    persis tidak cukup membuktikan dialog (ASR bisa beruntung),
    sisanya AMBIGU menunggu vonis telinga; GAGAL hanya bila semua
    variasi GAGAL.
    """
    statuses = [r["status"] for r in reports.values()]
    if not statuses:
        return GAGAL
    if all(s == GAGAL for s in statuses):
        return GAGAL
    if statuses.count(LULOS) * 2 > len(statuses):
        return LULOS
    return AMBIGU
