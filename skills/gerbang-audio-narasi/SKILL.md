---
name: "gerbang-audio-narasi"
description: "Gerbang audio narasi/dialog video: dua jalur TTS per baris dan dialog native menyatu, voice bible per tokoh, ukur sumber per baris, normalisasi per baris, EQ pocket + duck lembut 2-6 dB, QC pembicara, mean volume per segmen dan loudness target -14,0 LUFS rentang -16,0 s.d. -12,0 LUFS sebelum kirim. Pakai pada setiap mix video bernarasi/dialog dan setiap keluhan narator tenggelam/tidak jelas. Jangan pakai untuk menulis naskah; register dialog itu narasi-micro-drama."
---

# Gerbang Audio Narasi Video

## Presedensi & status gerbang (identik semua skill)

- Presedensi: keselamatan/izin pemilik > `AGENTS.md` (perilaku) >
  skill genre/episode spesifik > standar umum > lampiran/pelajaran
  bertanggal. Amendemen menandai `[DIGANTI: ...]` atau menghapus
  aturan lama, bukan menumpuk; pelajaran bertanggal di ekor hanya
  catatan sejarah, tidak mengubah badan utama.
- **LOLOS** = semua ambang hijau. **LOLOS DENGAN PERINGATAN** =
  hanya butir yang di skill ini ditandai peringatan, disebut
  satu-satu beserta angkanya; pemilik yang menerima peringatan itu.
  Selain itu **GAGAL** = berhenti di gerbang itu.
- Canon tokoh: state episode/master bible menang atas skill umum;
  tokoh mati tidak dihidupkan tanpa keputusan pemilik tertulis di
  bible.
- Lingkungan/path mesin pemilik adalah lampiran opsional
  khusus-mesin, bukan hukum; di mesin lain verifikasi ulang.

## Kontrak pemakaian

- **Scope:** semua mix video yang memuat narasi TTS atau dialog
  native (micro-drama, serial, edukasi, iklan, tempur berdialog).
  Di luar scope: menulis naskah/dialog (itu `narasi-micro-drama`;
  dialog kanonik, larangan "Antre. Satu-satu.", 5 pintu dialog, dan
  tempur bercerita diatur di sana — skill ini hanya mengukur dan
  memverifikasi audio terhadap dialog terkunci, tidak mengarang
  atau mengubah baris).
- **Pemicu:** setiap mixing narasi/dialog; keluhan suara tenggelam.
- **Input wajib:** voice bible per tokoh (usia suara, register,
  tempo, aksen, jarak mikrofon, ciri stabil, yang dilarang berubah)
  dan satu jalur: (a) TTS per baris — file suara per baris
  terpisah, bukan satu track jadi; atau (b) dialog native — klip
  mentah dengan dialog menyatu + dialog terkunci di manifest.
  Naskah barisnya selalu wajib. Musik wajib BILA mix memakai musik;
  bila tanpa musik nyatakan "tanpa musik" di laporan dan gerbang
  ducking tidak berlaku, gerbang dialog tetap berlaku.
- **Keluaran wajib:** angka mean volume tiap baris/segmen sumber
  beserta perintah dan jendela ukurnya, gain normalisasi per baris
  (jalur TTS), vonis QC pembicara melawan dialog terkunci (jalur
  native), loudness + true peak final, mean volume tiap segmen
  final.
- **Larangan mutlak:** gain tetap satu angka untuk semua baris;
  loudnorm dinamis satu lintasan untuk mix edukasi; kirim segmen
  GAGAL menurut tabel ambang di bawah.
- **Gerbang lolos:** lihat tabel ambang terukur di bawah; tidak ada
  status di luar LOLOS / LOLOS DENGAN PERINGATAN / GAGAL.

## Ambang terukur (satu-satunya definisi di skill ini)

| Ukuran | LOLOS | PERINGATAN | GAGAL |
|---|---|---|---|
| Mean volume segmen final | −18,0 s.d. −13,0 dB | −20,0 s.d. −18,1 dB (wajib disebut + angka; pemilik menerima) | < −20,0 dB atau > −13,0 dB |
| Selisih segmen terkeras−terpelan | ≤ 2,5 dB | — | > 2,5 dB (mix ulang) |
| Loudness final terintegrasi | target −14,0 LUFS, rentang −16,0 s.d. −12,0 LUFS (`AGENTS.md` Bagian 3/5) | — | di luar −16,0 s.d. −12,0 LUFS |
| True peak final | ≤ −1,0 dBTP | — | > −1,0 dBTP |
| Ducking musik (bila ada musik) | EQ pocket 1-2 kHz -3..-5 dB + duck lembut 2-6 dB [DIGANTI aturan >=12 dB, riset 2026-12-20: over-duck membunuh musik] | duck 6-9 dB | duck >9 dB atau tanpa EQ pocket |
| Sunyi interior tak terencana | < 0,5 dtk | — | ≥ 0,5 dtk di bawah −45 dB |

- Selisih ≤ 2,5 dB berlaku semua genre dialog/narasi.
  `[DIGANTI: "target micro-drama; ambang lama 4 dB" — ambang 4 dB
  gugur untuk semua genre.]`
- Loudness klip mentah drama < −18 LUFS wajib gain segmen sebelum
  rakit (bisikan cliffhanger tetap harus terdengar di speaker
  ponsel); ini gerbang klip mentah, terpisah dari loudness final.
- **Metode pengukuran (wajib sama antar-agent):**
  - Mean volume = ffmpeg `volumedetect` `mean_volume` pada jendela
    ucapan baris/segmen itu (awal–akhir kata dari transkrip),
    bukan seluruh klip. Catat perintah persis + jendela tiap angka.
  - Loudness = integrated loudness (pyloudnorm via
    `tools/qc_video.py`) atas file final utuh; true peak dari alat
    yang sama. Sebut alat + versi di laporan.
  - Ducking = stem musik solo saat ucapan turun 2-6 dB dibanding
    tepat sebelum ucapan, disertai EQ pocket 1-2 kHz -3..-5 dB
    (tabel ambang di atas; [DIGANTI target >=12 dB, 2026-12-20]);
    ukur mean stem musik tepat sebelum jendela ucapan vs mean
    selama jendela ucapan. Attack 20 ms, release 600-1000 ms,
    lalu musik kembali ke level semula.
  - Segmen = jendela dialog/narasi terukur, atau potongan 10 dtk
    bila tidak ada ucapan (`AGENTS.md` Bagian 5).
  - Sunyi = `silencedetect` ambang −45 dB; laporkan timestamp tiap
    sunyi ≥ 0,5 dtk. Sunyi terencana (jeda napas/reaksi tertulis di
    manifest, ambience tetap hidup) bukan gagal; yang tidak
    tertulis di manifest dianggap tak terencana. Tidak adanya sunyi
    tidak membuktikan narasi terdengar di atas musik — ukur
    terpisah.

## Dua jalur audio (jangan dicampur aturannya)

- **Jalur TTS per baris:** tiap baris file terpisah, diukur dan
  dinormalisasi sendiri-sendiri, audition arah untuk baris penting
  (baris hook, CTA, dan baris emosi puncak di naskah), take
  terpilih di-cache; perubahan teks/emosi/tempo hanya
  menginvalidasi baris terkait.
- **Jalur dialog native:** dialog menyatu di klip generate, jadi
  gerbang per-baris tidak bisa diterapkan apa adanya. Yang
  diperiksa: transkrip melawan dialog terkunci per pembicara
  (`tools/transcript_diff.py`), konsistensi timbre/tempo/aksen
  melawan voice bible antar-klip, level segmen dialog, dan ducking
  musik/ambience di bawah dialog.
  - **Fatal (GAGAL, retake klip itu):** kata tambahan yang mengubah
    makna, negasi hilang, baris hilang, pembicara tertukar.
  - Beda dengar mesin (ejaan transkrip vs ucapan nyata, kata
    pengisi/seruan kecil tanpa ubah makna) diputus telinga
    pemilik/koordinator dan dicatat; bukan otomatis fatal dan
    bukan otomatis lolos.
- Voice bible adalah blok terkunci di manifest: deskripsi suara
  dirender verbatim ke prompt klip dialog, sama seperti passport
  visual. Mengganti voice bible = pilot klip dialog tersulit
  berikutnya + vonis pemilik sebelum batch; berlaku juga di tengah
  episode/seri.
- Bila timbre/aksen menyimpang dari voice bible pada QC, kirim
  1 baris contoh ke pemilik dan tunggu vonis sebelum mix final.
  Level yang lulus ukur belum tentu cocok secara gaya.

## Ukur sumber sebelum mix

- Ukur mean volume tiap baris TTS/dialog sebelum mixing (metode di
  atas) dan catat angkanya per baris.
- Baris sumber < −20 dB adalah baris pelan yang wajib
  dinormalisasi sendiri sebelum masuk mix.
- Jangan mengandalkan gain tetap untuk semua baris: baris yang jauh
  lebih pelan akan tetap tenggelam di bawah musik.

## Normalisasi dan ducking

- Kompresi ringan (rasio maks 3:1) dan normalisasi tiap baris
  satu per satu sampai seragam: mean antarbaris dalam rentang
  2,5 dB, target tiap baris −16 ± 1 dB sebelum musik masuk.
- Ducking musik lembut 2-6 dB + EQ pocket selama narasi/dialog (definisi + attack/
  release di tabel ambang).
- Loudness akhir target −14,0 LUFS rentang −16,0 s.d. −12,0 LUFS
  (terukur di file final sesudah encode), true peak ≤ −1,0 dBTP, tanpa
  mengorbankan kejelasan suara manusia.
- Terapkan gerbang yang sama pada segmen dialog video dialog-led;
  jangan menambahkan narator hanya untuk memenuhi gerbang ini.

## Gerbang sebelum kirim

- Ukur mean volume tiap segmen narasi/dialog pada file final;
  status per segmen menurut tabel ambang (termasuk zona peringatan
  −20,0 s.d. −18,1 dB — tidak ada zona tanpa status).
- Segmen GAGAL = jangan kirim sebelum mix ulang dan pengukuran
  ulang LOLOS (atau PERINGATAN yang diterima pemilik).
- Selisih terkeras−terpelan > 2,5 dB = mix ulang.
- Sunyi interior tak terencana ≥ 0,5 dtk di bawah −45 dB = GAGAL;
  laporkan timestamp dari `silencedetect`.
- Laporkan angka level per segmen, loudness, dan true peak dalam
  pesan pengiriman; jangan menggantinya dengan klaim umum bahwa
  audio sudah aman.
- Simpan resep mix yang LOLOS sebagai acuan proyek berikutnya dan
  ukur ulang setiap kali sumber TTS atau musik berubah.

## Tools

Tools repo: `tools/qc_video.py` (loudness/true peak/sunyi/segmen),
`tools/transcript_diff.py` (transkrip vs dialog terkunci). Connector
atau layanan audio luar hanya atas izin pemilik yang menyebut
layanan dan bahannya. `[DIGANTI: blok template "Available
connectors/Alternatives" generik — dihapus.]`

## Catatan sejarah (bukan aturan; aturan di badan utama di atas)

- 2026-12-17 (Ep.2): paspor suara beda kelas antar-tokoh (detail
  tokoh ada di bible serial, bukan di skill ini). Prosedur umum
  yang dipertahankan di badan utama: transkrip gagal pada suara
  bergema → potong segmen dialog itu, loudnorm segmen itu saja,
  transkrip ulang. Loudness klip drama < −18 LUFS terlalu pelan
  (kasus bisikan −23,0 LUFS) → kini gerbang klip mentah di atas.

## PELAJARAN EP.7 — AMBANG FINAL vs KLIP MENTAH & LIMITER INGEST (2026-12-18, P0+P1)

Bukti Ep.7: true peak gagal di 5/12 klip (C04 −0,55, C07 −0,78,
C08 −0,18, C10 +3,24, C11 −0,46 dBTP) dan loudness di bawah
rentang di 3 klip; semuanya baru diperbaiki manual di mix final.
Dua mode ambang di bawah tidak boleh dicampur.

### Mode final (ketat, file distribusi)

- Loudness terintegrasi target −14,0 LUFS, rentang lolos
  −16,0 s.d. −12,0 LUFS; true peak ≤ −1,0 dBTP; mean volume
  segmen ucapan −18,0 s.d. −13,0 dB; selisih segmen ≤2,5 dB;
  duck lembut 2-6 dB + EQ pocket. Di luar ambang = **GAGAL**, bukan peringatan
  (identik `AGENTS.md` Bagian 5; bila tool QC memberi status
  lebih longgar, vonis mengikuti ambang ini).
- Diukur pada file final sesudah encode, alat + versi + jendela
  pengukuran dicatat di laporan.

### Mode klip mentah (ingest, per klip hasil generate)

- Setiap klip diukur saat ingest sebelum rakit: loudness, true
  peak, transkrip dialog. Klip dinormalisasi dan di-limit saat
  ingest ke target −14 LUFS dan true peak ≤ −1,5 dBTP
  (headroom untuk mix final).
- Klip mentah true peak > 0 dBTP wajib limiter per klip sebelum
  rakit; loudness klip mentah < −18 LUFS wajib gain segmen
  (aturan lama di atas tetap berlaku). Pelanggaran mode klip
  mentah yang sudah diperbaiki di ingest dicatat sebagai
  peringatan tercatat, bukan gagal final — asal file final lolos
  mode final.
- Dialog ambigu ASR pada klip mentah berstatus AMBIGU dan masuk
  antrean vonis telinga pemilik per batch (lihat
  `narasi-micro-drama`); ambiguitas tidak diselesaikan dengan
  menaikkan volume.

## Dialog native 3 baris terkalibrasi (2026-12-20)

Pilot folklore Omni Flash membuktikan 3 baris pendek Bahasa
Indonesia (teriak/tegas/emosional) tersampaikan utuh dalam
10,03 dtk bila jendelanya dialokasikan proporsional suku kata
dan pembicara face-to-face menghadap lawan bicara. QC jalur
native memeriksa: tiap baris utuh sesuai teks terkunci, urutan
pembicara benar, pengucapan jelas, jeda napas antarbaris
terdengar, ambience ter-duck di bawah dialog. Anggaran timing
dan rate milik `kompilator-narasi-prompt` Bagian 4.

## Voice casting + preservasi dialog asli (v1.19)
- Audition >=3 kandidat voice teks uji identik 15-25 kata tanpa
  pitch processing; vonis pemilik ber-hash sampel sebelum narasi
  penuh. Persona pendongeng ditulis di naskah: kalimat pendek,
  jeda sebelum kata kunci, tempo target kata/menit.
- Pitch/gravel/exciter bukan jalan pintas serak berwibawa;
  pitch shift >±5% = exception tercatat.
- Dialog asli dipertahankan apa adanya; bukti korelasi waveform
  >=0,90 (`audio_gate.py --korelasi-ref`) pada label final.
