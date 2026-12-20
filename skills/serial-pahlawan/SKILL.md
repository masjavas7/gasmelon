---
name: serial-pahlawan
description: "Produksi serial pahlawan bersambung 12 klip x 10 detik: tokoh sama persis antar-episode dikunci master bible dan sheet referensi proyek, arc musim, cliffhanger spesifik, dialog pendek sebab-akibat, duel cepat senjata pamungkas, watermark kredit, thumbnail CTR, caption posting. Pakai untuk episode berikutnya, kelanjutan cerita, atau tokoh serial yang sama. Jangan pakai untuk video sekali jadi tanpa tokoh serial, dan jangan pakai untuk mengganti wajah/kostum tokoh terkunci."
---

# SERIAL PAHLAWAN — Tokoh Sama, Cerita Bersambung

Skill generik untuk serial pahlawan apa pun. Canon (nama tokoh,
kostum, senjata, arena, siapa mati) TIDAK tinggal di skill ini;
canon tinggal di master bible proyek pemilik. Skill ini mengunci
cara kerja agar agent tidak drift antar-episode.

> **Presedensi:** keselamatan & izin pemilik > `AGENTS.md`
> (routing/kuota/berhenti/laporan) > skill ini dengan master
> bible proyek sebagai sumber fakta canon >
> `standar-produksi-video` > contoh/lampiran bertanggal. Aturan
> baru wajib menandai aturan lama `[DIGANTI: ...]` atau
> menghapusnya. Dua aturan setingkat bertentangan = berhenti,
> tanya pemilik.

Angka ambang tunggal ada di `contract/rules.yaml`; skema manifest
di `contract/manifest.schema.json`. Prosa berbeda angka dengan
kontrak = kontrak menang, perbedaan dilaporkan.

## Kontrak pemakaian

- **Input wajib**: brief episode, master bible proyek (tokoh,
  kostum, senjata, arena, state permanen), sheet referensi semua
  tokoh tampil (file + sha256 + passport), status akhir episode
  sebelumnya (cedera, kerusakan, janji terbuka, ledger kekuatan),
  format/rasio dari brief tertulis.
- **Keluaran wajib**: naskah bersambung, manifest lolos
  `tools/check_prompts.py`, prompt hasil render manifest, pilot
  klip risiko terbesar, klip 10 detik dalam kuota, film rakitan,
  subtitle mengikuti audio terucap, watermark + kartu kredit,
  thumbnail PNG high-CTR, caption posting, laporan format baku,
  pembaruan master bible.
- **Larangan mutlak**: mengganti wajah/rambut/kostum/senjata/
  warna khas tokoh terkunci; menghidupkan tokoh mati di bible
  tanpa keputusan pemilik tertulis; tokoh berhak cipta pihak
  lain; dubbing sintetis di atas suara asli; generate sebelum
  checker hijau; prompt prosa bebas di luar manifest;
  paralelisasi rantai klip serial.
- **Gerbang lolos**: checker 0 error, pilot dinilai pemilik
  sebelum batch, QC identitas per klip terhadap sheet state,
  transkrip dialog kata-per-kata, jarak dialog J3/J4 terbaca,
  loudness final dalam rentang kontrak, QC sambungan antar-klip,
  klaim judul/caption mengikuti bukti frame.

## 1. Kunci identitas tokoh

- Satu sheet master per tokoh disetujui pemilik, tidak
  di-regenerate diam-diam. Generate melampirkan sheet STATE
  episode; sheet dasar hanya untuk bagian yang tidak berubah.
- Manifest per tokoh: `reference_file`, `sha256`, `passport`
  verbatim disalin kata-per-kata ke prompt, `voice_passport`,
  `action_signature`.
- Perubahan state hanya sah sebagai peristiwa cerita tertulis di
  bible (luka permanen, senjata hilang, kostum robek, tokoh
  mati); sesudah tercatat mengikat episode berikut.
- Contoh generik, bukan canon: pahlawan berarmor gelap
  beremblem cahaya, satu senjata energi khas, satu pendamping
  berkostum warna khas terkunci, satu musuh utama bersiluet
  besar berinti kekuatan terlihat. Jangan salin contoh ini ke
  proyek yang bible-nya berbeda.

## 2. Format dan hukum serial

- Baku 12 klip × 10 dtk = 120,0 dtk film + 3,0 dtk kartu kredit.
  Rasio mengikuti brief; format lain hanya pilihan eksplisit
  pemilik.
- Hook gambar ancaman sudah terjadi di frame pertama, pertanyaan
  terbaca ≤2 dtk; dialog info sejak klip 1; eskalasi; harga
  permanen; pamungkas menjelang akhir; cliffhanger spesifik
  memotong tepat sebelum jawaban. Pembuka penjelasan tanpa
  gambar ancaman dilarang.
- Episode membuka dengan akibat episode sebelumnya, bukan reset.
  Promise ledger wajib dibayar/diperbarui eksplisit.
- Musuh menang dulu, harga permanen, kemenangan pahlawan
  sebagian/mahal. Pahlawan kalah berdiri: terdesak/terluka
  boleh, tidak berdaya/memohon tidak boleh; klip kalah berisi
  perlawanan nyata + harga yang dibayar musuh.
- Maks 3 tokoh utama lapis A per episode; pendukung/figuran
  mengikuti ensemble `micro-drama-sinematik`; maks 2 wajah aktif
  berbicara per beat.
- Min 3 zona/episode, maks 4 klip berturut satu zona; zona =
  mekanik aksi + palet cahaya beda + jalur masuk terlihat;
  establishing lebar wajib tiap zona baru.

## 3. Dialog

- Sumber kanonik `skills/narasi-micro-drama/SKILL.md` (uji
  5 pintu + tempur bercerita); skill ini tidak menulis ulang.
- 2–8 kata/baris, maks 2 baris/klip, total 12–16 baris/12 klip.
  Tiap baris lulus 5 pintu tertulis.
- Panggil-jawab: nama sasaran disebut, jawaban terdengar, hanya
  mulut pembicara bergerak, non-pembicara diam, eyeline ke lawan
  terlihat, reaksi sasaran terlihat.
- **Jarak dialog terkunci J3 (3–6 m) / J4 (>6 m)**, full-body,
  celah kosong terbaca, senjata terarah, tatapan terkunci.
  Dialog J0/J1/J2 dilarang. Pola: dialog jauh → masuk cepat
  kontak → pisah J3 → dialog berikut.
- Narator 0 baris kecuali brief tertulis lain. Subtitle semua
  baris terucap mengikuti audio, bukan mengarang dari naskah.

## 4. Tempur

- Detail: `skills/tempur-sinematik/SKILL.md`. Duel cepat:
  4–6 pertukaran tuntas, 6–9 kontak terbaca per klip tempur
  dalam batas beban kontrak; potong pada dampak, tanpa jeda pose.
- Jarak J0–J4 per beat di manifest; dialog tidak pernah terlalu
  dekat. Pahlawan tidak membelakangi musuh; mundur hadap musuh
  atau diagonal menatap musuh.
- Senjata pamungkas kedua pihak di klimaks; kekuatan wajib harga
  terlihat + power ledger (tier, energi, plafon, harga, cooldown).
  Kemampuan baru menggantikan satu lama; musuh naik lewat counter
  spesifik.
- Ledger korban/kehancuran berangka di manifest; klaim caption
  mengikuti ledger + bukti frame. Kekerasan lewat akibat/siluet,
  bukan gore detail.

## 5. Rantai klip dan kontinuitas

- Frame akhir klip N = anchor awal N+1 (posisi, sisi layar, arah,
  kostum, senjata, luka, cahaya, jarak). Klip dependen serial
  satu per satu sesudah QC diterima; paralel hanya persiapan.
- Join Contract per pasangan + continuity lock `LOCK-...`
  verbatim. Sebab-akibat per klip: "Karena ..., maka ..., tetapi
  ...". Akhiri klip di tengah gerakan; arah layar konsisten.
- QC sambungan contact sheet sebelum rakit; safety insert
  terencana boleh menutup sambungan rusak.

## 6. Alur produksi

Fase 0 brief → 1 naskah → 2 bible → 3 shot list → 4 manifest +
checker hijau → 5 pilot risiko terbesar → vonis pemilik →
6 batch dalam kuota kontrak, serial rantai frame → 7 QC mentah
per klip → 8 edit/grade/audio gate/subtitle → 9 QC final
berangka → 10 paket posting + pembaruan bible. Fase tidak
dilompati.

- Kuota mesin: file hasil generate = 1 termasuk pilot/retake;
  still 0. Retake maks 2×/scene sebelum eskalasi.
- Generator menolak 403/kuota: berhenti giliran yang sama,
  laporkan error persis, jangan ganti rute diam-diam.
- Pilot gagal sistemik = batch berhenti; lanjut hanya keputusan
  pemilik tertulis.
- Watermark/kredit dari brief, dikunci manifest; versi bersih
  terpisah. Thumbnail teks maks 3 kata + badge episode, teks
  ditempel deterministik. Caption hook + dialog kunci + pilihan
  biner + teaser nyata; placeholder dilarang.
- File final terlalu besar untuk kanal kirim = sediakan versi
  ringan isi sama.

## 7. QC dan laporan

Hijau lolos; kuning lolos + peringatan berangka; merah berhenti.
Uji penonton awam sesudah klip 3/6/9/12. Laporan: tahap,
terverifikasi berangka, hambatan persis, kekurangan jujur,
keputusan dibutuhkan, versi skill. Dilarang klaim setara
referensi sebelum pemilik menilai.
