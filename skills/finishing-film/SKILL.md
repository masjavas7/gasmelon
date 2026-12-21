---
name: finishing-film
description: "Fase finishing wajib sebelum rilis: subtitle berjalan ASS karaoke per kata dari dialog terucap, watermark safe-zone, kredit berjalan/kartu kredit, backsound skor film yang digenerate dari music bible dan cue sheet per klip sesuai genre/konteks, mix EQ pocket + duck lembut, deliverable bersih/posting/soft-sub. Pakai saat rakit final dan paket posting. Jangan pakai untuk menulis naskah, generate klip video, atau mengganti dialog terucap dengan naskah di subtitle."
---

# FINISHING FILM — Subtitle Berjalan, Watermark, Kredit, Skor

Film terasa hidup dan mahal dari finishing yang tahu konteks:
subtitle mengikuti kata terucap, skor mengikuti emosi adegan,
hening sebelum hit terbesar. Riset repo 2026-12-20 (ReelCue,
Sonilo video-to-music, MUSICAWORLD, chatmonteur).

> **Presedensi:** keselamatan & izin pemilik > `AGENTS.md` >
> skill ini > `standar-produksi-video` > contoh bertanggal.

## Kontrak pemakaian

- **Input wajib**: film rakitan, manifest dengan dialog +
  cue sheet skor, music bible dari master bible,
  `project.brand` manifest (null = tanpa watermark/kredit/
  promosi; brand proyek/pemilik tidak pernah default inti),
  rute generate musik + status lisensi. Pintu masuk repo
  `START-HERE.md`; mode dialog diputuskan
  `contract/dialog-mode.md`, bukan default skill ini.
- **Keluaran wajib**: tiga deliverable — bersih, posting
  (subtitle berjalan + watermark/kredit hanya bila brand
  proyek ada), soft-sub arsip;
  laporan finishing berangka (LUFS, true peak, dialog window).
- **Larangan mutlak**: subtitle dari naskah yang tidak
  terucap; backsound stok generik tanpa cue sheet; ducking
  dalam >9 dB; musik rute non-komersial untuk rilis komersial;
  watermark menutupi wajah/subtitle.
- **Gerbang lolos**: `finishing_gate` checker hijau, QC
  subtitle/watermark safe-zone, loudness -14 LUFS hijau,
  true peak <=-1 dBTP, motif skor terdengar di klip jangkar.

## Voiceover mode realisme (jalur dialog baku fotorealistik)

Penentu mode dialog tunggal: `contract/dialog-mode.md`
(default aman fotorealistik voiceover; native hanya sesudah
pilot dialog tersulit lulus transkrip kata-per-kata; satu klip
satu jalur suara, larangan suara ganda, TTS hanya exception
klip terbukti kosong/salah kata, UNVERIFIABLE memblokir label
final). Bagian ini hanya cara finishing jalur voiceover;
bila bertabrakan dengan kontrak itu, kontrak menang.
Preflight alat bukti sebelum generate:
`tools/preflight_audio.py`; vonis transkrip rilis:
`tools/transcript_diff.py --release` (AMBIGU/UNVERIFIABLE =
exit 1); gerbang audio rilis: `tools/audio_gate.py --release`.


Pengecualian terkalibrasi 2026-12-20: dialog native fotorealistik
sah hanya dengan keputusan tertulis pemilik
(`dialogue_native_owner_exception: true`) DAN anggaran timing
kompilator lolos checker (maks 3 baris pendek, face-to-face,
estimator+reaksi muat 10 dtk) — bukti pilot folklore Omni Flash
3 baris tersampaikan utuh. Tanpa keduanya, jalur baku tetap
voiceover finishing di bawah.

Untuk proyek `realism_mode: fotorealistik` (`realisme-sinematik`
Bagian 7), jalur dialog bakunya **voiceover off-screen di finishing**,
bukan dialog native di dalam klip: narasi/dialog direkam atau
digenerate terpisah, ambience generator menjadi bed di bawahnya
(ducking lembut Bagian Mix), tokoh dalam frame tidak berbicara
(mulut tertutup, gestur/napas/reaksi), dan subtitle mengikuti
voiceover yang benar-benar terucap. Finishing tidak menambal klip
yang bibirnya bergerak mengejar kata dan tidak mengarang dialog
native baru di atas klip realisme; kebutuhan dialog yang belum ada
suaranya kembali ke naskah/voiceover, bukan ke generate ulang klip.

## Subtitle berjalan
ASS karaoke per kata: chunk <=4 kata, kata aktif highlight,
margin di atas UI platform, burn filter ass=, soft-mux SRT
untuk arsip. Alat: `tools/subtitle_berjalan.py` dari manifest.

## Watermark dan kredit (brand proyek, default null)
Brand bukan milik inti repo: watermark/kredit hanya dari
`project.brand` manifest proyek (`null` = tanpa watermark,
tanpa kartu kredit brand, tanpa baris promosi) atau profil
pemilik terpisah yang disalin pemilik ke proyeknya (contoh
placeholder: `examples/owner-profile.example.json`; placeholder
belum diganti ditolak tool). Bila brand ada: dua baris —
baris utama `brand.watermark_text`/`brand.name`, baris kredit
`brand.credit_text`/`brand.url` — di watermark sudut dan kartu
kredit akhir. Watermark sudut safe-zone opacity rendah; desain
PNG alpha Pillow (`tools/brand_overlay.py --manifest ...`):
pill kaca gelap translusen, emblem geometris netral (atau
emblem proyek dari bible), tipografi dua bobot
ber-letter-spacing, satu warna aksen, fade in/out 0,5 dtk.
Ukuran watermark maks ~20% lebar frame (248px pada 1280),
opacity pill rendah, tidak mengganggu estetika film.
Kartu kredit: gradien gelap, emblem, judul serif
ber-letter-spacing, garis aksen, baris kredit/URL brand
proyek; cek tabrakan wajah/subtitle. Kredit berjalan (credit
roll) dari manifest sesudah klip terakhir; format <=60 detik
cukup kartu kredit akhir. Rakit final wajib
`tools/rakit_episode.py --manifest ...` (attempts accepted +
`audio_ledger` pass + tabel jalur audio); rakit tanpa manifest
berlabel BUKAN FINAL dan tidak boleh disebut rilis.

## Skor film (backsound digenerate)
Music bible: motif per tokoh/faksi, palet instrumen per
genre, kunci/BPM, bunyi terlarang. Cue sheet per klip:
emosi, intensitas 0-10, hit point, silence cue, motif.
Generate per act agar motif utuh; anatomi prompt musik:
konsep, genre, emosi, BPM, meter, kunci, instrumentasi,
aransemen, tekstur, dinamika, ending, negatif. Matriks
genre: blockbuster orkestra+perkusi+motif lokal tipis;
micro-drama piano/string intim; tempur perkusi tempo duel;
horor drone+hening. Lisensi rute tercatat di manifest;
MusicGen hanya scratch non-komersial.

## Mix
EQ pocket 1-2 kHz (-3..-5 dB) + de-mud 350 Hz + sidechain
duck lembut 2-6 dB (attack 20 ms, release 600-1000 ms);
amix normalize=0; loudnorm dua tahap -14 LUFS; limiter
-2,5 dBTP. Satu pass render untuk semua overlay+audio.

## Paket posting Attention War (fase 10)
Caption mengikuti struktur terbukti pemilik: hook emoji +
kejadian mustahil + janji tonton sampai akhir; judul episode;
sinopsis bertangga dengan dialog jangkar kapital; klimaks
tiga baris emoji; cliffhanger "TAPI ADA YANG SALAH" + bisikan
musuh; pilihan biner A/B di komentar (friction trade-off);
peringatan episode berikut; tautan promosi + ajakan ikuti
hanya dari `project.brand` (brand null = tanpa baris itu);
hashtag tokoh/episode/genre/pertanyaan. Paket posting rilis
ditolak `tools/paket_posting.py` bila
`outputs.release_verdict.status` bukan `pass` (hash file final
terverifikasi); `--draft` hanya persiapan berlabel
DRAFT/BUKAN RILIS. Varian pendek
vertikal, komentar pin banter, thumbnail teks 3 kata.
Metrik keberhasilan = komentar pilihan + share, bukan views.

## Finishing v1.19 (dialog asli, subtitle, lisensi, posting)
- Dilarang mute native total kecuali audio_map menyatakan tidak
  ada dialog asli; narator diam selama dialog asli, ducking
  backsound 4-6 dB, tidak sunyi total tanpa hening_terencana.
- Subtitle dari `subtitle_profile`: chunk <=3 vertikal, ALL CAPS,
  satu kata aktif aksen lalu kembali dasar, center margin
  kiri=kanan posisi ~83%, timing word-timestamp (interpolasi =
  DRAFT, `--final` menolak). QC frame hook/dialog/kredit.
- Music bible terstruktur sumber+lisensi+kredit; konten sakral
  utuh sesudah CTA, bukan wallpaper/TTS, peninjau tercatat.
- Posting per platform dari deliverable primary terverifikasi
  hash; caption memuat tautan wajib + kata kunci episode;
  thumbnail <=3 kata wajah emosi besar terbaca ukuran kecil.
