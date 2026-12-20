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

## Subtitle berjalan
ASS karaoke per kata: chunk <=4 kata, kata aktif highlight,
margin di atas UI platform, burn filter ass=, soft-mux SRT
untuk arsip. Alat: `tools/subtitle_berjalan.py` dari manifest.

## Watermark dan kredit
Watermark sudut safe-zone opacity rendah dari style lock;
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
