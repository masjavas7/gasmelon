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
  cue sheet skor, music bible dari master bible, style lock
  watermark/kredit, rute generate musik + status lisensi.
- **Keluaran wajib**: tiga deliverable — bersih, posting
  (subtitle berjalan + watermark + kredit), soft-sub arsip;
  laporan finishing berangka (LUFS, true peak, dialog window).
- **Larangan mutlak**: subtitle dari naskah yang tidak
  terucap; backsound stok generik tanpa cue sheet; ducking
  dalam >9 dB; musik rute non-komersial untuk rilis komersial;
  watermark menutupi wajah/subtitle.
- **Gerbang lolos**: `finishing_gate` checker hijau, QC
  subtitle/watermark safe-zone, loudness -14 LUFS hijau,
  true peak <=-1 dBTP, motif skor terdengar di klip jangkar.

## Voiceover mode realisme (jalur dialog baku fotorealistik)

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

## Watermark dan kredit
Watermark dan kredit WAJIB dua baris pemilik: baris utama
`https://www.facebook.com/masjavas`, baris kredit
`https://lajutube.my.id/` — di watermark sudut dan kartu
kredit akhir, tanpa diganti teks lain. Watermark sudut
safe-zone opacity rendah; desain wajib PNG alpha Pillow
(`tools/brand_overlay.py`): pill kaca gelap translusen,
ikon emblem matahari-gunung emas, tipografi dua bobot
ber-letter-spacing, satu warna aksen emas, fade in/out
0,5 dtk — drawtext mentah dilarang untuk watermark/kredit.
Ukuran watermark maks ~20% lebar frame (248px pada 1280),
opacity pill rendah, tidak mengganggu estetika film.
Kartu kredit: gradien gelap, emblem, judul serif
ber-letter-spacing, garis emas, URL dua baris;
cek tabrakan wajah/subtitle. Kredit berjalan (credit roll)
dari manifest sesudah klip terakhir; format <=60 detik cukup
kartu kredit akhir.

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
peringatan episode berikut; tautan promosi pemilik; ajakan
ikuti; hashtag tokoh/episode/genre/pertanyaan. Varian pendek
vertikal, komentar pin banter, thumbnail teks 3 kata.
Metrik keberhasilan = komentar pilihan + share, bukan views.
