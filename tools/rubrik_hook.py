#!/usr/bin/env python3
"""RUBRIK HOOK + SILENT TEST — alat nilai kandidat hook (skill standar Bagian 18.2 butir 7).

Menilai 8 kriteria: kejelasan, spesifisitas, kontras, unknown terbuka,
keselarasan lihat-baca-dengar, kebenaran, suara kreator, kecepatan nilai.

PENTING — kejujuran alat: skor di sini HEURISTIK teks (aturan transparan di
bawah), BUKAN vonis penonton dan bukan prediksi retensi. Gunanya menyaring
kandidat dan menunjukkan kriteria terlemah sebelum generate; keputusan akhir
tetap penilaian manusia + data posting nyata. Setiap kriteria bisa dioverride
manual (--override kriteria=skor) dan override ditandai di keluaran.

Contoh:
  python3 rubrik_hook.py "Bu! Hari ini warung ini kujual!" \
      --genre micro-drama --durasi 2 --unknown --bukti \
      --visual "Rian berhadapan Bu Lastri melintasi etalase warung" \
      --teks-layar "Bu! Hari ini warung ini kujual!"
  python3 rubrik_hook.py --json kandidat.json --format md
  echo '{"teks":"Sawah Kok Berbunga?!","genre":"edukasi","durasi_detik":3}' \
      | python3 rubrik_hook.py --json - --format json

Format JSON: satu objek atau daftar objek dengan kunci:
  teks (wajib), genre (edukasi|micro-drama|iklan|komedi), durasi_detik,
  unknown_terbuka (true/false/null), bukti_janji_detik10 (true/false/null),
  visual (deskripsi visual 3 detik pertama), teks_layar,
  klaim_terverifikasi (true/false/null), override {kriteria: skor 0-10},
  label (nama kandidat untuk laporan), catatan.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, field

KRITERIA = [
    "kejelasan", "spesifisitas", "kontras", "unknown_terbuka",
    "keselarasan", "kebenaran", "suara_kreator", "kecepatan_nilai",
]
LABEL = {
    "kejelasan": "Kejelasan", "spesifisitas": "Spesifisitas",
    "kontras": "Kontras", "unknown_terbuka": "Unknown terbuka",
    "keselarasan": "Keselarasan lihat-baca-dengar", "kebenaran": "Kebenaran",
    "suara_kreator": "Suara kreator", "kecepatan_nilai": "Kecepatan nilai",
}
GENRE = ("edukasi", "micro-drama", "iklan", "komedi")

# --- kamus heuristik (sengaja kecil & terbaca; tambah di sini bila perlu) ---
KATA_ABSTRAK = {"sesuatu", "hal", "cara", "tips", "rahasia", "solusi",
                "keberhasilan", "kesuksesan", "berkualitas", "terbaik",
                "menarik", "luar", "biasa", "penting", "wajib"}
KATA_KONKRET = {"warung", "sawah", "bunga", "padi", "uang", "utang", "buku",
                "amplop", "surat", "channel", "youtube", "video", "upload",
                "jadwal", "ibu", "bapak", "anak", "kucing", "kopi", "beras",
                "harga", "promo", "hp", "rumah", "pintu", "tangan", "wajah",
                "nama", "karyawan", "insektisida", "hama", "panen", "air"}
WAKTU_SPESIFIK = {"hari ini", "sekarang", "besok", "kemarin", "minggu ini",
                  "malam ini", "detik ini", "tahun lalu", "selama ini"}
KATA_KONTRAS = {"tapi", "tetapi", "ternyata", "kok", "padahal", "justru",
                "bukan", "tanpa", "malah", "sebaliknya", "namun"}
KATA_TANYA = {"siapa", "kenapa", "mengapa", "bagaimana", "apa", "kapan",
              "di mana", "kok", "berapa"}
SAPAAN = {"bu", "pak", "nak", "guys", "bang", "kak", "mas", "mbak", "dek"}
KOLOKIAL = {"kok", "nggak", "enggak", "kujual", "banget", "aja", "udah",
            "bikin", "gas", "keteteran", "numpuk", "berantakan"}
KORPORAT = {"solusi", "terbaik", "berkualitas", "profesional", "terpercaya",
            "inovatif", "optimal", "maksimal", "unggulan"}
KLAIM_KUAT = {"pasti", "dijamin", "jaminan", "selalu", "semua", "terbaik",
              "nomor satu", "viral", "kaya", "gratis"}
ANGKA_KATA = {"satu", "dua", "tiga", "empat", "lima", "enam", "tujuh",
              "delapan", "sembilan", "sepuluh", "puluh", "ratus", "ribu",
              "juta", "persen", "pertama"}
KATA_KERJA_PETUNJUK = ("jual", "beli", "coret", "tanam", "panen", "urus",
                       "upload", "kirim", "bayar", "pecat", "tolong",
                       "simpan", "buka", "tutup", "datang", "pergi")


@dataclass
class Kandidat:
    teks: str
    genre: str = "edukasi"
    durasi_detik: float | None = None
    unknown_terbuka: bool | None = None
    bukti_janji_detik10: bool | None = None
    visual: str = ""
    teks_layar: str = ""
    klaim_terverifikasi: bool | None = None
    override: dict = field(default_factory=dict)
    label: str = ""
    catatan: str = ""

    @classmethod
    def dari_dict(cls, d: dict) -> "Kandidat":
        dikenal = {f for f in cls.__dataclass_fields__}
        asing = set(d) - dikenal
        if asing:
            raise ValueError(f"kunci JSON tidak dikenal: {sorted(asing)}")
        k = cls(**d)
        k.validasi()
        return k

    def validasi(self):
        if not self.teks.strip():
            raise ValueError("teks hook kosong")
        if self.genre not in GENRE:
            raise ValueError(f"genre harus salah satu {GENRE}, dapat {self.genre!r}")
        if self.durasi_detik is not None and self.durasi_detik <= 0:
            raise ValueError("durasi_detik harus > 0")
        for nama, skor in self.override.items():
            if nama not in KRITERIA:
                raise ValueError(f"override kriteria tidak dikenal: {nama!r} (pilih {KRITERIA})")
            if not 0 <= float(skor) <= 10:
                raise ValueError(f"override {nama} harus 0-10, dapat {skor}")


def kata(teks: str) -> list[str]:
    return re.findall(r"[a-zà-ÿ0-9]+", teks.lower())


def jepit(x: float) -> float:
    return round(max(0.0, min(10.0, x)), 1)


# --- 8 penilai heuristik: masing-masing (skor 0-10, [alasan]) ---
def nilai_kejelasan(k: Kandidat, w: list[str]):
    s, a = 7.0, []
    n = len(w)
    if 3 <= n <= 12:
        s += 1.5; a.append(f"{n} kata: sekali dengar/baca selesai")
    elif n < 3:
        s -= 1.5; a.append(f"hanya {n} kata: subjek/objek rawan hilang")
    elif n <= 18:
        s -= 1.0; a.append(f"{n} kata: mulai panjang untuk hook")
    else:
        s -= 2.5; a.append(f"{n} kata: ini paragraf, bukan hook — potong ke inti pertama")
    abstrak = [x for x in w if x in KATA_ABSTRAK]
    if abstrak:
        s -= min(2.0, 0.7 * len(abstrak)); a.append(f"kata abstrak/generik: {', '.join(sorted(set(abstrak)))}")
    if any(any(v in x for v in KATA_KERJA_PETUNJUK) for x in w):
        s += 0.5; a.append("ada kata kerja konkret (peristiwa, bukan label)")
    if "?" in k.teks or "!" in k.teks:
        s += 0.5; a.append("tanda tanya/seru menegaskan maksud kalimat")
    return jepit(s), a


def nilai_spesifisitas(k: Kandidat, w: list[str]):
    s, a = 4.0, []
    konkret = sorted(set(w) & KATA_KONKRET)
    if konkret:
        s += min(2.5, 0.8 * len(konkret)); a.append(f"objek konkret: {', '.join(konkret)}")
    else:
        a.append("tidak ada objek konkret terdeteksi")
    if re.search(r"\d", k.teks) or set(w) & ANGKA_KATA:
        s += 1.5; a.append("ada angka/jumlah")
    semua_kapital = len(re.findall(r"\b[A-Z][a-z]+\b", k.teks)) >= max(2, len(w) - 1)
    nama = [] if semua_kapital else [n for n in re.findall(
        r"(?<!^)(?<!\.\s)(?<!\?\s)(?<!\!\s)\b[A-Z][a-z]{2,}\b", k.teks)
        if n.lower() not in KATA_TANYA | SAPAAN | {"ibu", "bapak"}]
    if nama:
        s += 1.0; a.append(f"nama diri: {', '.join(nama)}")
    waktu = [x for x in WAKTU_SPESIFIK if x in k.teks.lower()]
    if waktu:
        s += 1.0; a.append(f"jangkar waktu: {', '.join(waktu)}")
    generik = [x for x in w if x in {"sesuatu", "hal", "cara", "tips", "rahasia"}]
    if generik and not konkret:
        s -= 1.5; a.append("janji generik tanpa objek: penonton tidak bisa membayangkan apa pun")
    return jepit(s), a


def nilai_kontras(k: Kandidat, w: list[str]):
    s, a = 4.0, []
    kontras = sorted(set(w) & KATA_KONTRAS)
    if kontras:
        s += min(2.5, 1.2 * len(kontras)); a.append(f"penanda kontras: {', '.join(kontras)}")
    if "?!" in k.teks or "!?" in k.teks:
        s += 1.5; a.append("'?!' = keheranan eksplisit")
    elif "?" in k.teks and "!" in k.teks:
        s += 1.0; a.append("tanya + seru dalam satu hook")
    if "tidak pernah" in k.teks.lower() or "belum pernah" in k.teks.lower():
        s += 1.5; a.append("'tidak pernah' membalik dugaan yang baru dibangun")
    if re.search(r"\btapi\b.*\b(nggak|tidak|bukan)\b", k.teks.lower()):
        s += 1.0; a.append("pola 'punya X tapi tidak Y' (kekurangan di tengah kepemilikan)")
    guncang = sorted(set(w) & {"jual", "kujual", "pecat", "dipecat", "bakar",
                               "usir", "meninggal", "hilang", "tutup"})
    if guncang and set(w) & (SAPAAN | {"ibu", "bapak", "warung", "rumah"}):
        s += 2.0; a.append(f"peristiwa mengguncang relasi/milik: {', '.join(guncang)}")
    if "persen" in w and set(w) & ANGKA_KATA:
        s += 1.5; a.append("klaim persen besar = kontras implisit terhadap dugaan penonton")
    if not a:
        a.append("tidak ada penanda kontras terdeteksi: hook datar, tidak ada yang dilanggar")
    return jepit(s), a


def nilai_unknown(k: Kandidat, w: list[str]):
    sinyal = []
    if "?" in k.teks:
        sinyal.append("pertanyaan eksplisit")
    tanya = sorted(set(w) & KATA_TANYA)
    if tanya:
        sinyal.append(f"kata tanya: {', '.join(tanya)}")
    if "..." in k.teks or "…" in k.teks:
        sinyal.append("elipsis menggantung")
    if "tidak pernah" in k.teks.lower():
        sinyal.append("negasi misteri: lalu siapa/apa yang melakukannya?")
    if k.unknown_terbuka is True:
        s = 8.0 + min(2.0, 0.5 * len(sinyal))
        a = ["dinyatakan ada unknown terbuka oleh penulis"] + sinyal
    elif k.unknown_terbuka is False:
        s, a = 2.5, ["dinyatakan TIDAK ada unknown terbuka: hook menutup dirinya sendiri"]
    else:
        s = 4.0 + min(4.0, 1.3 * len(sinyal))
        a = (["unknown tidak dinyatakan; ditebak dari teks"] + sinyal) or \
            ["unknown tidak dinyatakan dan tidak ada sinyal pertanyaan di teks"]
    return jepit(s), a


def _tumpang_tindih(a: str, b: str) -> set[str]:
    stop = {"yang", "ini", "itu", "dan", "di", "ke", "dari", "untuk", "dengan"}
    return (set(kata(a)) - stop) & (set(kata(b)) - stop)


def nilai_keselarasan(k: Kandidat, w: list[str]):
    if not k.visual and not k.teks_layar:
        return 5.0, ["visual & teks layar tidak diisi: skor ditahan di 5 (belum dinilai) — "
                     "isi --visual/--teks-layar atau override manual setelah silent test"]
    s, a = 5.0, []
    if k.visual:
        sama = _tumpang_tindih(k.teks, k.visual)
        if sama:
            s += min(2.5, 0.8 * len(sama)); a.append(f"visual memuat kata kunci hook: {', '.join(sorted(sama))}")
        else:
            s -= 1.0; a.append("visual tidak berbagi kata kunci dengan teks: risiko lihat≠dengar")
    else:
        a.append("visual tidak diisi")
    if k.teks_layar:
        sama = _tumpang_tindih(k.teks, k.teks_layar)
        n = len(kata(k.teks_layar))
        if sama:
            s += 1.5; a.append("teks layar mengulang inti hook")
        else:
            s -= 1.0; a.append("teks layar tidak mengulang inti hook: baca≠dengar")
        if n > 8:
            s -= 1.0; a.append(f"teks layar {n} kata: tidak terbaca dalam 3 detik")
    else:
        a.append("teks layar tidak diisi (subtitle kalimat utuh tetap dihitung manual)")
    return jepit(s), a


def nilai_kebenaran(k: Kandidat, w: list[str]):
    ada_angka = bool(re.search(r"\d", k.teks) or set(w) & ANGKA_KATA)
    klaim = sorted(set(w) & KLAIM_KUAT)
    if k.genre in ("micro-drama", "komedi") and k.klaim_terverifikasi is not False:
        return 9.0, [f"genre {k.genre}: dialog fiksi (angka di dialog bukan klaim faktual)"]
    s, a = 7.0, []
    if ada_angka:
        if k.klaim_terverifikasi is True:
            s += 2.0; a.append("angka dinyatakan terverifikasi (catat sumber+tanggal di bible)")
        elif k.klaim_terverifikasi is False:
            s -= 3.5; a.append("ada angka tapi dinyatakan BELUM terverifikasi: jangan tayang sebagai fakta")
        else:
            s -= 1.5; a.append("ada angka, status verifikasi tidak dinyatakan: isi --klaim-terverifikasi/--klaim-belum")
    if klaim:
        s -= min(2.5, 0.8 * len(klaim)); a.append(f"kata klaim kuat: {', '.join(klaim)} — wajib bukti atau lunakkan")
    if not a:
        a.append("tidak ada angka/klaim kuat terdeteksi")
    return jepit(s), a


def nilai_suara(k: Kandidat, w: list[str]):
    s, a = 5.0, []
    sapaan = sorted(set(w) & SAPAAN)
    if sapaan:
        s += 1.5; a.append(f"sapaan khas: {', '.join(sapaan)}")
    kolo = sorted(set(w) & KOLOKIAL)
    if kolo:
        s += min(2.0, 0.7 * len(kolo)); a.append(f"bahasa lisan kreator: {', '.join(kolo)}")
    if re.search(r"\b(ku|aku|saya|ibu|bapak)\b", k.teks.lower()) or "ku" in " ".join(w):
        s += 0.5; a.append("orang pertama/relasi keluarga terasa")
    korp = sorted(set(w) & KORPORAT)
    if korp:
        s -= min(2.5, 0.9 * len(korp)); a.append(f"bahasa korporat generik: {', '.join(korp)}")
    if not a:
        a.append("tidak ada penanda suara khas: bisa diucapkan kreator mana pun")
    return jepit(s), a


def nilai_kecepatan(k: Kandidat, w: list[str]):
    s, a = 6.0, []
    if k.durasi_detik is None:
        a.append("durasi hook tidak diisi: kecepatan hanya ditebak dari panjang teks")
        if len(w) > 15:
            s -= 2.0; a.append(f"{len(w)} kata hampir pasti lewat 3 detik")
    else:
        d = k.durasi_detik
        if d <= 2:
            s += 2.0; a.append(f"hook {d:g} dtk: nilai tiba sebelum jempol bergerak")
        elif d <= 3:
            s += 1.0; a.append(f"hook {d:g} dtk: masih dalam jendela 3 detik")
        elif d <= 5:
            s -= 1.0; a.append(f"hook {d:g} dtk: inti harus sudah terucap di separuh pertama")
        else:
            s -= 2.5; a.append(f"hook {d:g} dtk: terlalu panjang — potong, sisanya isi bukan hook")
        kpd = len(w) / d
        if kpd > 3.2:
            s -= 1.0; a.append(f"{kpd:.1f} kata/dtk: terlalu rapat didengar")
    awal = set(w[:5])
    if awal & (KATA_KONKRET | KATA_KONTRAS | ANGKA_KATA):
        s += 1.0; a.append("kata bernilai (objek/kontras/angka) muncul di 5 kata pertama")
    else:
        s -= 0.5; a.append("5 kata pertama belum memuat objek/kontras/angka")
    if k.bukti_janji_detik10 is True:
        s += 1.0; a.append("bukti janji sebelum detik 10 dinyatakan ada")
    elif k.bukti_janji_detik10 is False:
        s -= 2.0; a.append("TIDAK ada bukti janji sebelum detik 10: hook berutang tanpa cicilan")
    else:
        a.append("bukti janji detik 10 tidak dinyatakan")
    return jepit(s), a


PENILAI = {
    "kejelasan": nilai_kejelasan, "spesifisitas": nilai_spesifisitas,
    "kontras": nilai_kontras, "unknown_terbuka": nilai_unknown,
    "keselarasan": nilai_keselarasan, "kebenaran": nilai_kebenaran,
    "suara_kreator": nilai_suara, "kecepatan_nilai": nilai_kecepatan,
}

SARAN = {
    "kejelasan": "Potong ke satu kalimat ≤12 kata; ganti kata abstrak dengan benda/peristiwa yang bisa difilmkan.",
    "spesifisitas": "Tambah satu jangkar konkret: angka, nama, benda, atau waktu ('hari ini', '20 juta', '1 baris bunga').",
    "kontras": "Langgar satu dugaan: pola 'X kok Y?!', 'punya X tapi tidak Y', atau 'ternyata/bukan/tidak pernah'.",
    "unknown_terbuka": "Sisakan satu pertanyaan spesifik yang hanya terjawab bila menonton lanjut (siapa/kenapa/bagaimana), jangan jawab di hook.",
    "keselarasan": "Samakan tiga kanal: visual 3 dtk pertama + teks layar ≤6 kata + ucapan harus menunjuk objek/konflik yang sama; buktikan lewat silent test di bawah.",
    "kebenaran": "Verifikasi angka/klaim ke sumber, catat sumber+tanggal+keyakinan di bible; klaim lemah jangan dinyatakan fakta — lunakkan atau buang.",
    "suara_kreator": "Masukkan sapaan/kata lisan khas kreator/tokoh dan buang bahasa korporat generik; hook harus terdengar seperti orangnya, bukan brosur.",
    "kecepatan_nilai": "Pindahkan kata bernilai ke 5 kata pertama, kejar hook ≤3 dtk, dan beri bukti pertama janji sebelum detik 10.",
}


def silent_test(k: Kandidat) -> list[str]:
    """Checklist silent test 3 detik (Bagian 18.2.7) — dicentang manusia."""
    inti = " ".join(kata(k.teks)[:6])
    items = [
        "Mute total, putar 3 detik pertama: konflik/pertanyaan terbaca HANYA dari gambar?",
        f"Tanpa audio, penonton bisa menebak pertanyaan hook ini? (inti: \"{inti}…\")",
        "Objek/wajah kunci hook terlihat jelas di frame pertama (bukan masuk belakangan)?",
        "Teks layar/subtitle terbaca tuntas dalam 3 detik (≤6 kata inti, kontras cukup, di safe zone)?",
        "Ekspresi/reaksi tokoh terbaca tanpa dialog (mata/mulut/postur)?" if k.genre in ("micro-drama", "komedi")
        else "Angka/objek janji terlihat di layar, bukan hanya diucapkan?",
        "Tidak ada elemen visual yang bertentangan dengan ucapan (lihat≠dengar)?",
        "Frame pertama cukup kuat jadi cover/thumbnail tile kecil?",
    ]
    if not k.visual:
        items.insert(0, "⚠ Deskripsi visual belum diisi — silent test belum bisa dinilai dari teks saja; isi --visual lalu cek di frame nyata.")
    return items


def nilai(k: Kandidat) -> dict:
    w = kata(k.teks)
    hasil = {}
    for nama in KRITERIA:
        skor, alasan = PENILAI[nama](k, w)
        manual = nama in k.override
        if manual:
            alasan = [f"override manual {float(k.override[nama]):g} (heuristik: {skor:g})"] + alasan
            skor = jepit(float(k.override[nama]))
        hasil[nama] = {"skor": skor, "alasan": alasan, "manual": manual}
    total = round(sum(v["skor"] for v in hasil.values()), 1)
    terurut = sorted(KRITERIA, key=lambda n: hasil[n]["skor"])
    lemah = [n for n in terurut if hasil[n]["skor"] < 7][:3] or terurut[:1]
    persen = round(total / 80 * 100)
    vonis = ("kuat (heuristik)" if persen >= 80 else
             "cukup, perbaiki yang lemah" if persen >= 65 else
             "lemah, tulis ulang sebelum generate")
    return {
        "label": k.label or k.teks, "teks": k.teks, "genre": k.genre,
        "durasi_detik": k.durasi_detik, "catatan": k.catatan,
        "skor": hasil, "total": total, "maks": 80, "persen": persen,
        "vonis_heuristik": vonis, "terlemah": lemah,
        "saran": {n: SARAN[n] for n in lemah},
        "silent_test_3detik": silent_test(k),
        "peringatan": "Skor heuristik teks, bukan vonis penonton/prediksi retensi.",
    }


def format_md(r: dict) -> str:
    baris = [f"### {r['label']}", "",
             f"> \"{r['teks']}\" — genre {r['genre']}"
             + (f", hook {r['durasi_detik']:g} dtk" if r["durasi_detik"] else ""), ""]
    if r["catatan"]:
        baris += [f"Catatan input: {r['catatan']}", ""]
    baris += ["| Kriteria | Skor /10 | Alasan heuristik |", "|---|---|---|"]
    for nama in KRITERIA:
        v = r["skor"][nama]
        tanda = " (manual)" if v["manual"] else ""
        baris.append(f"| {LABEL[nama]} | {v['skor']:g}{tanda} | {'; '.join(v['alasan'])} |")
    baris += ["", f"**Total {r['total']:g}/80 ({r['persen']}%) — {r['vonis_heuristik']}.** "
              f"Terlemah: {', '.join(LABEL[n] + ' ' + format(r['skor'][n]['skor'], 'g') for n in r['terlemah'])}.", "",
              "Saran perbaikan konkret:"]
    baris += [f"- **{LABEL[n]}:** {r['saran'][n]}" for n in r["terlemah"]]
    baris += ["", "Silent test 3 detik (centang manual di frame nyata):"]
    baris += [f"- [ ] {i}" for i in r["silent_test_3detik"]]
    baris += ["", f"_{r['peringatan']}_", ""]
    return "\n".join(baris)


def format_teks(r: dict) -> str:
    baris = [f"HOOK: \"{r['teks']}\"  [{r['genre']}"
             + (f", {r['durasi_detik']:g} dtk" if r["durasi_detik"] else "") + "]"]
    for nama in KRITERIA:
        v = r["skor"][nama]
        baris.append(f"  {LABEL[nama]:32s} {v['skor']:4g}/10{' (manual)' if v['manual'] else ''}"
                     f"  — {'; '.join(v['alasan'])}")
    baris.append(f"TOTAL {r['total']:g}/80 ({r['persen']}%) — {r['vonis_heuristik']}")
    baris.append("Terlemah + saran:")
    baris += [f"  - {LABEL[n]} ({r['skor'][n]['skor']:g}): {r['saran'][n]}" for n in r["terlemah"]]
    baris.append("Silent test 3 detik:")
    baris += [f"  [ ] {i}" for i in r["silent_test_3detik"]]
    baris.append(r["peringatan"])
    return "\n".join(baris)


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("teks", nargs="?", help="teks hook (atau pakai --json)")
    p.add_argument("--genre", default="edukasi", choices=GENRE)
    p.add_argument("--durasi", type=float, default=None, help="durasi hook detik")
    p.add_argument("--unknown", action=argparse.BooleanOptionalAction, default=None,
                   help="ada unknown terbuka (--unknown/--no-unknown)")
    p.add_argument("--bukti", action=argparse.BooleanOptionalAction, default=None,
                   help="bukti janji sebelum detik 10 (--bukti/--no-bukti)")
    p.add_argument("--visual", default="", help="deskripsi visual 3 detik pertama")
    p.add_argument("--teks-layar", default="", help="teks layar/subtitle hook")
    p.add_argument("--klaim-terverifikasi", action=argparse.BooleanOptionalAction,
                   default=None, dest="klaim")
    p.add_argument("--override", default="",
                   help="skor manual, mis. kejelasan=8,keselarasan=7")
    p.add_argument("--label", default="")
    p.add_argument("--json", default="", help="file JSON kandidat (objek/daftar) atau - untuk stdin")
    p.add_argument("--format", default="teks", choices=("teks", "md", "json"))
    args = p.parse_args(argv)

    try:
        if args.json:
            mentah = sys.stdin.read() if args.json == "-" else open(args.json, encoding="utf-8").read()
            data = json.loads(mentah)
            kandidat = [Kandidat.dari_dict(d) for d in (data if isinstance(data, list) else [data])]
        elif args.teks:
            override = {}
            for potong in filter(None, args.override.split(",")):
                nama, _, skor = potong.partition("=")
                override[nama.strip()] = float(skor)
            kandidat = [Kandidat(teks=args.teks, genre=args.genre, durasi_detik=args.durasi,
                                 unknown_terbuka=args.unknown, bukti_janji_detik10=args.bukti,
                                 visual=args.visual, teks_layar=args.teks_layar,
                                 klaim_terverifikasi=args.klaim, override=override,
                                 label=args.label)]
            kandidat[0].validasi()
        else:
            p.error("beri teks hook atau --json")
    except (ValueError, json.JSONDecodeError, OSError) as e:
        print(f"ERROR input: {e}", file=sys.stderr)
        return 2

    hasil = [nilai(k) for k in kandidat]
    if args.format == "json":
        print(json.dumps(hasil if len(hasil) > 1 else hasil[0], ensure_ascii=False, indent=2))
    elif args.format == "md":
        print("\n".join(format_md(r) for r in hasil))
    else:
        print("\n\n".join(format_teks(r) for r in hasil))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
