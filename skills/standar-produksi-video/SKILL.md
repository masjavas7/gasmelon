---
name: "standar-produksi-video"
description: "Standar umum produksi video AI (lapis 4 presedensi AGENTS.md Bagian 0, di bawah skill genre/episode spesifik): routing jalur A-D, prompting blok [0]-[9], edukasi narasi padat, iklan, realisme, tim multi-ahli fase 0-8, gerbang QC terukur, entrance/face-to-face/speaker-lock, take 30 detik sebagai opsi eksplisit pemilik. Pakai untuk permintaan membuat, merevisi, atau menilai video yang tidak punya skill genre lebih spesifik, dan sebagai pendamping umum skill genre. Jangan pakai sebagai satu-satunya acuan untuk serial Sang Pahlawan (serial-pahlawan), micro-drama (micro-drama-sinematik), tempur (tempur-sinematik), gerak sama persis dari driving video (motion-control-referensi), atau bedah binary/aplikasi (reverse-engineering)."
---

# STANDAR PRODUKSI VIDEO — Standar Umum

## Kontrak pemakaian (baca sebelum Bagian 0)

- **Presedensi global:** (1) keselamatan dan izin pemilik pada tugas
  ini; (2) `AGENTS.md` untuk perilaku agent (routing, kuota, izin,
  berhenti, laporan); (3) skill genre/episode spesifik yang
  terpilih, dengan master bible/state episode proyek sebagai sumber
  fakta canon; (4) `standar-produksi-video` sebagai standar umum;
  (5) lampiran, contoh, dan pelajaran bertanggal. Dokumen ini adalah
  lapis 4: ia tidak mengalahkan AGENTS, skill genre, atau bible
  proyek. Amendemen baru wajib menandai aturan lama
  `[DIGANTI: ...]` atau menghapusnya, bukan menumpuk.
- **Ruang lingkup format:** serial Sang Pahlawan 12 klip × 10 dtk/episode
  (skill `serial-pahlawan`); micro-drama umum 6 klip × 10 dtk
  (skill `micro-drama-sinematik`); tempur 1 klip 10 dtk = 1
  pertukaran (skill `tempur-sinematik`); edukasi/iklan/horor klip
  10 dtk per scene mengikuti brief. Matriks genre satu sumber
  kebenaran: `AGENTS.md` Bagian 2.1. Jalur A dokumen ini adalah
  payung produksi generator untuk cerita yang tidak punya skill
  genre lebih spesifik; genre khusus mengikuti matriks itu, bukan
  format Jalur A umum.
- **Pemicu:** permintaan membuat/merevisi/menilai video.
- **Input wajib:** brief pemilik (genre, durasi, orientasi),
  referensi bila ada, copy/naskah pemilik bila diberikan (dipakai
  apa adanya). Bila konsep belum dipilih pemilik, berhenti dan
  tawarkan pilihan.
- **Keluaran wajib mengikuti jenis tugas:** buat = paket lengkap (bible,
  manifest + prompt render, klip nyata, final ter-QC, laporan
  AGENTS.md Bagian 7; cover/posting hanya untuk rilis); revisi =
  hasil revisi + QC perubahan; nilai = laporan QC saja. Jangan
  memproduksi artefak yang tidak diminta.
- **Canon tokoh:** state episode/master bible menang atas deskripsi
  umum dokumen ini; tokoh mati tidak dihidupkan tanpa keputusan
  eksplisit pemilik tercatat di bible.
- **Dialog:** sumber kanonik aturan dialog adalah skill
  `narasi-micro-drama` (uji 5 pintu, larangan "Antre. Satu-satu."
  dan variannya, one-liner generik dilarang, tempur bercerita
  diimbangi dialog agar alur dipahami). Dokumen ini hanya merujuk
  ringkas. Angka dialog per genre: matriks `AGENTS.md` Gerbang mutlak + `contract/rules.yaml`
  (serial ≤8 kata/baris maks 2 baris/klip; adegan dialog non-tempur
  maks 3 baris pendek ≤8 kata dalam anggaran timing 10 dtk
  kompilator; tempur ≤8 kata/baris di jeda napas;
  Jalur A narasi ≤5 kata/baris maks 1 baris/scene).
- **Larangan mutlak:** substitusi slideshow untuk video generate;
  mengulang generate yang ditolak 403/kuota pada giliran yang sama
  (berhenti, laporkan error persis, tawarkan pilihan nyata);
  subtitle bertentangan audio; klaim setara referensi/film mahal
  sebelum pemilik menilai dan sebelum 7/7 butir Bagian 16.6
  terbukti; unggah bahan pemilik/rute berbayar tanpa izin yang
  menyebut layanan + file.
- **Gerbang lolos/gagal:** tabel `AGENTS.md` Bagian 5 (hijau =
  lolos; kuning = lolos dengan peringatan tertulis berangka; merah
  = tidak lolos). Pemetaan istilah dokumen ini: FATAL = merah;
  MAYOR = kuning, kecuali scene kunci menjadi merah; MINOR = hijau
  tercatat. Loudness final target −14,0 LUFS, rentang lolos −16,0
  s.d. −12,0 LUFS integrated terukur di file final sesudah encode,
  true peak ≤ −1,0 dBTP.
- **Kuota:** maks 6 per instruksi pemilik yang mengizinkan
  generate; setiap panggilan video yang menghasilkan file = 1,
  termasuk pilot dan retake (take 30 detik = 1); panggilan ditolak
  tanpa file = 0 tetapi tidak diulang pada giliran sama; instruksi
  baru pemilik membuka jatah baru, laporan agent tidak. **Satuan
  baku klip 10 detik.** Take 30 detik (Bagian 20) hanya atas
  pilihan eksplisit pemilik untuk proyek/seri itu; pilot ulang
  wajib bila arsitektur berubah material (jumlah tokoh, lokasi,
  kepadatan dialog, mode kamera, satuan, atau genre berubah).
- **Manifest + checker wajib:** semua prompt generator video
  (Jalur A/B/D) dirender dari `manifest.json` (skema
  `kompilator-narasi-prompt`) dan lolos `tools/check_prompts.py`
  sebelum generate; Jalur C memakai gerbang naskah + cek gambar
  Bagian 5. Episode baru: field wajib = error checker; peringatan
  atas field wajib diperlakukan merah sampai checker disinkronkan.
  Approval mengikat sha256 manifest + prompt render. Cerita belum
  terkunci melewati `narasi-micro-drama` dulu. Pilot = klip skor
  risiko tertinggi (skor di `AGENTS.md` Bagian 3), bukan adegan
  pertama. Rantai klip yang bergantung frame/state tidak
  diparalelkan.
- **Mode fotorealistik (`realism_mode: fotorealistik`):** aturan
  realisme utuh milik `realisme-sinematik`; standar umum ini
  menegakkan gerbangnya untuk semua jalur/genre yang mengadopsinya:
  text-to-video klip tokoh fotorealistik **dilarang**, keyframe gambar
  lolos mata pemilik adalah **prasyarat** generate video (tanpa bukti
  persetujuan keyframe tercatat, generate tidak jalan), dan dialog
  native di dalam klip **dilarang** — dialog jalur voiceover finishing.
  Di luar mode itu aturan lama berlaku; anime/kartun/stilisasi tidak
  dipaksa realistis. Vonis "terlihat AI / tidak" hanya pemilik
  (rubrik delapan aspek `realisme-sinematik` Bagian 8).
- **Definisi istilah:** glosarium operasional tunggal di
  `AGENTS.md` Bagian 3 (terbaca, jelas, pendek, kontak, pertukaran,
  jeda napas, info baru, filler, pilot, lolos/gagal QC, loudness,
  material, film mahal). Istilah mutu tanpa ambang di dokumen ini
  (smooth, rapi, mahal, profesional) bukan vonis; vonis hanya dari
  angka/daftar periksa yang dirujuk.
- **Sumber aturan:** tiap bagian ditandai asalnya bila relevan —
  terverifikasi produksi pemilik, adaptasi riset, atau antisipasi.
  Hanya yang pertama boleh disebut bekas kegagalan nyata. Lampiran
  lingkungan pemilik (Bagian 5 mesin lokal, Bagian 18, peta file,
  pelajaran episode) adalah fakta lingkungan bertanggal, bukan
  hukum umum; agent tanpa lingkungan itu berhenti dan melaporkan
  prasyarat hilang.

### Tabel amendemen (aturan lama yang sudah diganti)

| Tanggal | Aturan berlaku sekarang | Menggantikan |
|---|---|---|
| 2026-12-18 | Presedensi global AGENTS.md Bagian 0 | presedensi internal Bagian 11/12/16/19/20 dan klaim "standar tunggal menang" |
| 2026-12-18 | Anatomi prompt final 10 label [0]–[9] (Bagian 12.4) | sebutan 6 blok (2.1), 8 blok (11.1), 9 blok (12.4 lama/20.3) sebagai anatomi berlaku |
| 2026-12-18 | Dialog per genre matriks AGENTS 2.1; uji 5 pintu; "Antre. Satu-satu." dilarang | dialog deadpan/one-liner generik; maks 5 kata sebagai aturan semua genre |
| 2026-12-18 | Subtitle mengikuti audio terucap | subtitle teks naskah (3.9, 12.6, 18.2.10, template Bagian 9) |
| 2026-12-18 | Default hard cut/match cut; xfade hanya lompatan waktu/lokasi disengaja 0,25–0,4 dtk | xfade antar-scene cerita sebagai default (11.2) |
| 2026-12-18 | Satuan baku 10 dtk; 2×30 hanya pilihan eksplisit pemilik | 2×30 sebagai format baku micro-drama/genre (20.1, 20.2) |
| 2026-12-20 | Ducking musik/ambience lembut 2-6 dB + EQ pocket 1-2 kHz | ducking terukur ≥12 dB (baris 2026-12-18 di bawah) |
| 2026-12-18 | Atempo narasi maks 1,15×; bed awal 0,70 + ducking terukur ≥12 dB [DIGANTI 2026-12-20: duck lembut 2-6 dB] | atempo 1,4× (3.8); bed tetap 0,75 |
| 2026-12-18 | Loudness −16,0..−12,0 LUFS target −14,0, TP ≤ −1,0 dBTP | "sekitar/±−14 LUFS" tanpa rentang |
| 2026-12-18 | 12.9 hanya Jalur A narasi/edukasi; micro-drama nol narator, serial dialog-led | narasi A-dialog-narasi B tiap scene semua genre |
| 2026-12-18 | Batas 2 tokoh hanya klip dialog face-to-face; tempur/keroyokan ikut skill genre, satu pembicara dominan per baris | maks 2 tokoh semua klip (19.3 sebagai hukum umum) |
| 2026-12-18 | Kirim lewat kanal disetujui pemilik; upload hanya sesudah izin layanan+file; kedaluwarsa dari respons layanan | wajib upload Muse storage ±48 jam (Bagian 7) |
| 2026-12-18 | Bagian 5 (mesin lokal), 13–14 (engine contoh pemilik), 18 (tools lokal), pelajaran Ep.2–Ep.4 = lampiran/contoh berlingkup | bagian-bagian itu dibaca sebagai hukum umum semua proyek |

> **Status historis:** dokumen ini disahkan 2026-12-09 dan
> menggantikan skill/modul lama `viral_video_story`,
> `reference_reel_replication`, `horor-animasi`,
> `fakta_unik_explainer`, `produksi-video-terpadu` (arsip, jangan
> dipakai sebagai acuan kerja). Urutan baca agent mengikuti
> `AGENTS.md` Bagian 1, bukan "atas ke bawah" dokumen ini.

---

## BAGIAN 0 — Routing: Empat Jalur Produksi

Ruang lingkup: jalur di bawah adalah payung produksi. Genre khusus
(serial Sang Pahlawan 12×10, micro-drama umum 6×10, tempur 1 pertukaran/
klip) mengikuti skill genrenya + matriks `AGENTS.md` Gerbang mutlak + `contract/rules.yaml`,
yang menang atas format Jalur A umum di tabel ini.

Tentukan jalur SEBELUM menulis apa pun:

| Kebutuhan | Jalur | Format | Mesin | Kuota |
|---|---|---|---|---|
| Cerita tokoh tetap tanpa skill genre lebih spesifik (komedi, dongeng, drama, religi, fiksi) | **A — Video Cerita AI** (Bagian 3) | Mengikuti brief; baku vertikal 9:16, 50–120 dtk | generator video + TTS + ffmpeg | Kuota AGENTS.md Bagian 4 butir 3 |
| Meniru reel/video referensi yang diberikan user | **B — Replikasi Referensi** (Bagian 4) → produksi via Jalur A | Ikuti referensi | Sama dengan A | Sama |
| Horor Indonesia (pocong, kuyang, kunti, genderuwo, tuyul, wewe, hantu air) | **C — Animasi Horor Kode** (Bagian 5, lampiran lingkungan pemilik) | 16:9, 10 dtk–belasan menit | Mesin canvas lokal pemilik (di luar repo) | TANPA kuota generate |
| Edukasi satu fakta unik | **D — Explainer Fakta Unik** (Bagian 6) → produksi via Jalur A | 30–90 dtk | Sama dengan A | Sama |

Aturan routing keras:
- Kuota/jalur AI terhalang → pekerjaan Jalur C tetap jalan; pekerjaan
  jalur lain disiapkan sampai prompt final dan menunggu sinyal user.
- Ada referensi → mekanik REFERENSI yang dipakai (Bagian 4), bukan varian
  yang lebih mudah ditemukan sendiri.
- Isu sensitif menyangkut orang nyata → wajib fiksi murni: nama, tempat,
  dan wajah rekaan; label fiksi di layar + disclaimer di caption
  (preseden: "Dewan Bayangan").
- Satuan generate Jalur A/B/D: baku klip 10 detik. Take panjang 30
  detik (Bagian 20) hanya atas pilihan eksplisit pemilik untuk
  proyek/seri itu [DIGANTI: 2×30 sebagai format baku, 2026-12-18];
  ekonomi kuotanya di 20.2; jangan memilih take 30 untuk beat yang
  tabel 20.1 tetapkan 10 detik.
- Adegan tempur/berkelahi/duel bela diri di Jalur A/B memakai modul
  genre `tempur-sinematik`: satu pertukaran utama per klip 10 detik,
  geografi garis aksi terkunci, dialog di jeda napas sebelum/sesudah
  kontak, QC frame
  kontak fatal. Modul itu tidak menggantikan hukum universal dan
  gerbang standar ini.

---

## BAGIAN 1 — Hukum Universal (semua jalur, tidak bisa ditawar)

1. **Aturan dunia ditulis SEBELUM produksi dan tidak boleh dilanggar satu
   frame pun.** Jika efeknya "hanya terlihat lewat lensa", di shot lebar
   efek itu TIDAK BOLEH ada. Pelanggaran logika = adegan gagal, retake.
2. **Tokoh/aset dikunci dan tidak pernah didesain ulang di tengah jalan.**
   Jalur AI: character sheet stilisasi resmi + rantai snapshot. Jalur C:
   gambar HANYA dari fungsi draw mesin — tidak ada renderer pengganti.
3. **Gerak & stimulus tidak pernah berhenti (anti-freeze).** Tidak ada
   sunyi tak disengaja ≥0,5 detik, tidak ada pose diam >0,5 detik,
   stimulus baru tiap 2 detik, dialog diucapkan SAMBIL bergerak, adegan
   berakhir di tengah gerakan. Pengecualian hanya jeda terencana
   tertulis di manifest: sunyi dramatik horor, reaction shot, jeda
   napas, dan cliffhanger freeze, masing-masing dengan durasi maks
   yang dinyatakan per genre di matriks `AGENTS.md` Gerbang mutlak + `contract/rules.yaml` dan
   ambience tetap hidup. Dialog duduk face-to-face sah selama gerak
   kecil/napas/reaksi hidup. (Varian tenang Jalur A §3.10 dan Jalur C
   tetap menuntut gerak lembut kontinu.) Gerak lambat bermassa tokoh
   berskala raksasa (`realisme-sinematik` Bagian 6, `folklore-epik`
   Bagian 3) adalah gerak kontinu yang sah, bukan pose diam: inersia,
   kain tertinggal, dan reaksi lingkungan terlambat adalah
   stimulusnya; yang dilarang membeku total, bukan bergerak lambat.
4. **Semua waktu & kualitas TERUKUR, tidak ditebak.** Timing dialog
   diukur dari audio nyata (whisper/VAD di Jalur A; timing kata mesin di
   Jalur C). Narasi tambahan HANYA masuk celah terukur, tidak pernah
   menimpa dialog. Pacing dibuktikan dengan deteksi sunyi, logika
   dibuktikan di frame.
5. **Tidak ada pengiriman tanpa gerbang QC sutradara.** Setiap adegan
   diperiksa per frame (Jalur A/D: frame 1/3/5/7/9 detik; Jalur C: lembar
   kontak detik tersibuk) melawan aturan dunia + kunci tokoh. Status
   FATAL (= merah, Kontrak pemakaian) tidak pernah ikut terakit.
6. **Kebenaran dilabeli.** Fiksi dinyatakan fiksi. Fakta edukasi wajib
   bersumber dan dilabeli tingkat kepastiannya (fakta vs teori populer).
   Setting era wajib akurat: bangunan, pakaian, budaya sesuai zamannya.
7. **Kegagalan dilaporkan apa adanya, dengan bukti terukur.** Frame mana
   yang gagal, kenapa, retake apa yang dilakukan, angka sebelum–sesudah.
   Perbaiki SATU sumbu masalah per versi dan jangan mengklaim versi baru
   lebih baik di semua sumbu.

---

## BAGIAN 2 — Standar Prompting Profesional

### 2.1 Anatomi prompt adegan Jalur A/D — blok awal [1]–[6]
[DIGANTI: anatomi final adalah 10 label [0]–[9] Bagian 12.4;
sebutan 6/8/9 blok adalah sejarah dan tidak dipakai lagi,
2026-12-18.] Blok [1]–[6] di bawah tetap isi wajibnya di dalam
anatomi [0]–[9]. Angka dialog di bagian ini hanya Jalur A narasi;
genre lain mengikuti matriks `AGENTS.md` Gerbang mutlak + `contract/rules.yaml`.

```text
[1 STYLE LOCK]  "Vertical 9:16, 10 seconds, <STYLE>-style only, exactly
                like the character reference, never <other styles>."
                → Tanpa ini: gaya bergeser kartun → fotoreal di tengah episode.
[2 CHARACTER LOCK] "Exactly ONE <A> (<ciri verbatim, TERMASUK UMUR>) and
                exactly ONE <B> (<ciri>), <B> present in every beat.
                No duplicates, no twin, no clone, no extra people,
                no crowd, no mirrors."
                → Tanpa ini: tokoh ganda, tokoh hilang di adegan klimaks,
                  drift umur (anak jadi dewasa) — kegagalan paling sering.
[3 ACCESSORY LOCK] "<item> ONLY on <A>, <item> ONLY on <B>."
                → Model suka memindahkan aksesori antar-tokoh.
[4 WORLD RULE]  "<aturan dunia 2–3 kalimat, termasuk BATASNYA dan bahasa
                kamera: efek persepsi hanya di shot berpenanda; shot
                lebar selalu normal; syarat mati efek>."
                → Tanpa ini: efek bocor ke dunia nyata (kegagalan fatal).
[5 ANTI-FREEZE] "Motion never stops for the entire 10 seconds. Camera
                keeps pushing in / tracking. New action or sound every
                2 seconds. No freeze frame, no held pose over 0.5
                seconds, no silent staring. Dialogue is spoken WHILE
                moving. The final 2 seconds already begin the next
                action, ending mid-motion."
                → Kata terlarang: still, steady, freeze, holds, reaction
                  shot diam. Pengecualian: "mouth closed and still" untuk
                  non-pembicara yang terlihat adalah frasa speaker-lock
                  berlaku (Bagian 19.3), bukan kata terlarang.
[6 TIMELINE]    "[0-2s: ...] [2-4s: at the EXACT MOMENT <pemicu visual>,
                <tokoh> says in Indonesian: '<dialog Jalur A maks 5 kata>' —
                mouth opens exactly when the words start, no delay]
                [4-6s: ...] [6-8s: ...] [8-10s: ... ending mid-motion]"
                → Dialog WAJIB menempel pada pemicu visual ("at the
                  EXACT MOMENT"). Delay audio-aksi lahir di prompt;
                  TIDAK bisa diselamatkan di editing.
+ Penutup: "Lip-sync locked, fast energetic pace, continuous sound,
  no pauses."
```

### 2.2 Aturan rantai snapshot & retake (Jalur A/D)

- Kontinuitas memakai referensi terakhir yang lulus QC:
  `snapshot_id` bila tool mendukung, selain itu frame akhir klip
  lulus + character/state sheet. Scene 1 dari character sheet.
  Scene berikutnya resume dari referensi scene TERAKHIR YANG LULUS
  QC — rantai putus di scene gagal, jangan pernah merantai dari
  scene gagal. Rantai klip serial tidak diparalelkan.
- Snapshot GAMBAR bisa ditolak sebagai resume video
  (`invalid_resume_id`) → generate Scene 1 standalone dari file gambar
  tokoh; jangan ulangi panggilan yang sama persis.
- Retake (maks 2× per scene sebelum eskalasi ke pemilik; retake
  menghitung kuota): prompt DISERDERHANAKAN — satu shot lebar
  kontinu, tokoh utama tidak keluar frame sedetik pun, aksi kunci penuh
  di shot lebar itu, efek ditampilkan sebagai gambar kecil DI DALAM
  penandanya — plus kunci tokoh/umur/aksesori DIPERTEGAS verbatim dan
  rantai DIPENDEKKAN. Bukan prompt yang sama diulang.
- Adegan ditolak generator (kekerasan tersirat, nyaris-menangkap,
  tenggelam, klimaks gelap) → siapkan varian setara yang lolos (payoff
  komedi/menyerah, bukan kematian); keputusan akhir di tangan user.
- Benda bersejarah: model cenderung menggambar versi modernnya (pita
  emas Ka'bah). Cegah dengan negasi eksplisit berulang di prompt era.

### 2.3 Staging transformasi (wajib untuk semua efek berubah bentuk)

- Generator TIDAK bisa morph terbuka yang bersih. Setiap transformasi
  disembunyikan: balik bilah kipas, backlight jendela, tumpukan buku,
  whiteout ledakan bedak/kapur, blur gerak. Bentuk baru muncul SETELAH
  penutup lewat. Tidak ada morph telanjang di udara terbuka.
- Satu transformasi per shot RAPAT; objek BESAR di frame; lintasan
  ditulis eksplisit (titik awal → jalur → titik akhir); identitas
  material diulang di prompt (benda yang sama, permukaan yang sama).
- Payoff terbaik adalah yang TAHAN di frame: melapisi, membekukan, atau
  menempelkan target di tempat — bukan efek yang lewat sekejap.
- Shot transformasi heroik dianggarkan 2 take sejak awal; bila generator
  sama sekali tidak bisa morph, potong (cut) antar bentuk dengan
  transisi tertutup. Bila lintasan perlu terbaca, beri roda/permukaan
  geser agar geraknya alami tanpa morph.

### 2.4 Prompting Jalur C (animasi kode)

- Naskah dulu, gambar mengikuti KATA: waktu adegan diturunkan dari
  timing baris/kata nyata (`B(i)`, `BA(i)`, `K('kata')`), bukan angka
  mati. Satu kejadian per baris naskah; adegan baru tiap 1–2 baris.
- Detail lengkap di Bagian 5.

---

## BAGIAN 3 — Jalur A: Video Cerita AI (Blueprint Induk)

Ruang lingkup: Jalur A umum untuk cerita tanpa skill genre lebih
spesifik. Format baku vertikal 9:16, episode 50–120 detik (5–12
scene × 10 detik); resolusi/rasio mengikuti brief + genre +
kemampuan generator terverifikasi, dan normalisasi tidak boleh
crop tokoh tanpa persetujuan pemilik. Serial Sang Pahlawan (12×10),
micro-drama (6×10), dan tempur mengikuti skill genrenya, bukan
format ini. Untuk proyek Jalur A lain, ganti HANYA tiga hal:
(1) tokoh & ciri identitasnya, (2) aturan dunia, (3) satu kalimat
style lock. Sisanya berlaku untuk gaya visual apa pun (kartun 3D,
anime, claymation, live-action, pixel art, diorama miniatur).

### 3.1 Pipeline Jalur A Tahap 0–9 (dipetakan ke Fase 0–8)

Laporan ke pemilik memakai **Fase** (`AGENTS.md` Bagian 8), bukan
Tahap. Pemetaan: Tahap 0–2 = Fase 0–2; Tahap 3 = Fase 3–4;
Tahap 4–5 = Fase 5; Tahap 6–8 = Fase 6; Tahap 9 = Fase 7–8.

```text
Tahap 0  Aturan dunia   → world bible (bible proyek) + logline
Tahap 1  Tokoh          → character sheet stilisasi + snapshot_id + daftar ciri
Tahap 2  Naskah         → struktur adegan, dialog Jalur A maks 5 kata/baris, punchline, open loop, CTA
Tahap 3  Prompt scene   → anatomi [0]–[9] (Bagian 12.4; isi [1]–[6] di 2.1)
Tahap 4  Generate       → 1 panggilan = 1 scene ±10 dtk, rantai snapshot, catat semua id
Tahap 5  QC SUTRADARA   → frame 1/3/5/7/9, checklist, lulus/mayor/fatal
Tahap 6  Rakit          → concat re-encode (BUKAN -c copy), verifikasi durasi/resolusi
Tahap 7  Narasi         → ukur dialog (whisper) → VO di celah → TTS → mix
Tahap 8  Subtitle       → ASS 2 warna + CTA, teks mengikuti audio terucap + timing terukur, bakar
Tahap 9  Verifikasi & kirim → ukur sunyi ulang, cek frame subtitle, tautan storage + paket posting
```

### 3.2 Tahap 0 — World Bible (ditulis sebelum apa pun)

Satu paragraf + disimpan sebagai bible proyek; versi singkatnya ditempel
ke SETIAP prompt scene. Wajib menjawab:
- Apa yang tokoh inginkan (satu tujuan sederhana).
- Apa keanehan/kekuatan dunianya DAN BATASNYA — apa yang TIDAK bisa
  terjadi adalah bagian terpenting.
- Bahasa kamera: efek persepsi (zoom, ilusi, mimpi, X-ray) HANYA muncul
  di shot POV berbingkai penanda visualnya (tepi lensa, vignette);
  di semua shot lain dunia tampil apa adanya.
- Syarat mati efek, dan kematian itu DITUNJUKKAN di layar.
- Sebab-akibat antar-scene: akhir scene N = awal scene N+1. Satu rantai,
  bukan adegan lepas yang reset.
- **Logline** = tujuan + gangguan + pembalikan, satu kalimat.
- **Open loop** ditanam di Scene 1 dan ditagih di scene terakhir; penutup
  adalah pertanyaan komentar (CTA), bukan sekadar "tamat".

### 3.3 Tahap 1 — Tokoh

1. Tiap tokoh: nama, 3–5 ciri visual yang TIDAK BOLEH berubah (rambut,
   aksesori khas, tanda lahir, pakaian, **umur ditulis eksplisit**),
   3 kata sifat, peran.
2. Manusia dari foto: generate character sheet STILISASI (foto hanya
   referensi identitas) sesuai style lock; satu tokoh, seluruh badan,
   latar polos. Foto realistis TIDAK PERNAH dipakai langsung sebagai
   referensi video (wajah berubah, tokoh terduplikasi).
3. Periksa sheet dengan mata sendiri sebelum dipakai — kesalahan di
   sini menular ke semua scene.
- Simpan referensi kontinuitas sheet (`snapshot_id` bila tool
   mendukung, selain itu file sheet) di bible proyek. Maks 2 tokoh
   utama per adegan Jalur A; kerumunan hanya latar jauh tanpa wajah
   terbaca (modul diorama §3.10 sama: tanpa wajah terbaca). Batas
   ini tidak memangkas adegan serial/tempur keroyokan (matriks
   `AGENTS.md` Bagian 2.1).

### 3.4 Tahap 2 — Naskah

Struktur terverifikasi (episode 50 dtk, 5 scene):
S1 Hook (sudah di tengah kejadian di detik pertama; pemicu utama
terjadi) → S2 Eskalasi 1 → S3 Eskalasi 2 + punchline reframing →
S4 Twist/pembuktian aturan dunia di layar → S5 Cliffhanger (ancaman
sama kembali, potong di puncak) + CTA. Untuk 12 scene: eskalasi
bertingkat dengan pola yang sama diperpanjang (pemicu → ejekan/
rintangan bertangga → bukti → pembalikan → resolusi → CTA).

Aturan tulis:
- Dialog native Jalur A MAKS 5 kata, 1 dialog per scene, menempel
  pemicu visual, dan lulus uji 5 pintu (`narasi-micro-drama`).
  [DIGANTI: punchline deadpan/one-liner generik, 2026-12-18.]
- Minimal 3 punchline berbeda jenis yang terikat sebab-akibat
  adegan: callback, twist, reframing, atau pengakuan spesifik.
- Tulis BLOCKING per 2 detik per scene sejak naskah — bahan baku prompt.

### 3.5 Tahap 4 — Generate

- Verifikasi tiap file segera: durasi + resolusi sesuai brief/genre
  dan kemampuan generator terverifikasi (ffprobe). Catat referensi
  kontinuitas (snapshot_id bila ada, selain itu frame akhir + sheet),
  nama file, durasi, resolusi tiap panggilan di bible.
- Kuota mengikuti cara hitung tunggal `AGENTS.md` Bagian 4 butir 3 —
  rencanakan batch (mis. S1–S6, lalu S7–S12 + rakit).
- Take panjang 30 detik (Bagian 20): verifikasi 30,0 ±0,5 detik +
  pola cut sesuai rencana (coverage internal maks 2 cut di batas
  beat, atau 0 cut bila take kontinu harfiah diminta; 20.3.5)
  segera sesudah generate, QC penuh 20.5 sebelum
  take berikutnya digenerate; batch mengikuti tabel 20.2 hanya bila
  pemilik memilih take 30 secara eksplisit.

### 3.6 Tahap 5 — QC Sutradara (GERBANG WAJIB)

Ekstrak frame tiap scene di detik **1, 3, 5, 7, 9**, lihat satu per satu:

```bash
for t in 1 3 5 7 9; do ffmpeg -y -v error -ss $t -i <scene>.mp4 -frames:v 1 f_t${t}.jpg; done
ffmpeg -y -v error -i f_t1.jpg -i f_t3.jpg -i f_t5.jpg -i f_t7.jpg -i f_t9.jpg \
  -filter_complex "[0][1][2][3][4]hstack=inputs=5,scale=1800:-1" sheet.jpg
```

Checklist per scene (semua harus YA):
- Tepat 1× tiap tokoh di SETIAP frame; tokoh pemicu tidak hilang >1
  frame contoh, terutama di scene klimaks.
- Aksesori di pemilik yang benar di setiap frame.
- Aturan dunia utuh: efek persepsi hanya di bingkai POV-nya; shot lebar
  selalu normal; syarat mati efek benar-benar mematikan efek di frame
  yang sama.
- Tidak ada objek ganda satu frame (versi raksasa + versi asli bersamaan).
- Skala tokoh konsisten antar-frame (tidak menyusut miniatur/membesar
  tanpa alasan aturan).
- Gaya visual sama dengan character sheet di semua frame (tidak ada
  selipan gaya lain).
- Peran tidak tertukar (yang melakukan aksi pemicu adalah tokoh yang
  seharusnya).
- Tidak ada frame hitam sebelum detik 9,5 (kecuali cliffhanger yang
  dirancang, maks 0,5 detik di ujung). Beat "lampu mati" tetap wajib
  menyisakan siluet/cahaya sisa.
- Penyebab terlihat di frame SEBELUM reaksi.

Pola kegagalan yang dicari (semua pernah terjadi): tokoh terduplikasi
dua ukuran • aksesori berpindah tokoh • peran tertukar • efek persepsi
bocor ke shot lebar • efek tetap hidup setelah syarat matinya terpenuhi
• tokoh utama hilang di paruh kedua • gaya patah di tengah episode •
skala berubah acak • objek raksasa jadi properti/mural latar • frame
hitam >1 detik • pemicu tidak terbaca (bersin terlihat seperti bernyanyi).

Keputusan (pemetaan warna tunggal, Kontrak pemakaian):
- **FATAL = merah** (logika rusak, tokoh ganda/hilang, peran
  tertukar): scene DIBUANG, retake scene itu saja sesuai §2.2
  (maks 2× sebelum eskalasi). JANGAN PERNAH merakit episode dari
  scene FATAL.
- **MAYOR = kuning, merah pada scene kunci** (gaya patah, skala,
  pemicu lemah): retake bila scene kunci (hook/twist/cliffhanger/
  kontak); scene penghubung boleh lulus dengan peringatan tertulis
  berangka.
- **MINOR = hijau tercatat** (artefak latar yang cocok dengan dunia,
  elemen tambahan model yang sesuai cerita): lulus, catat. Cermin &
  kerumunan adalah jebakan duplikasi — larang sejak prompt.

### 3.7 Tahap 6 — Rakit

Concat + re-encode penuh (trek audio antar-scene beda parameter;
`-c copy` tidak aman). Resolusi/rasio target mengikuti brief +
genre; normalisasi scale dinyatakan eksplisit di filter bila perlu,
dan crop yang memotong tokoh hanya dengan persetujuan pemilik.
Contoh filter di bawah untuk target vertikal 720x1280:

```bash
ffmpeg -y -i s1.mp4 -i s2.mp4 -i s3.mp4 -i s4.mp4 -i s5.mp4 \
  -filter_complex "[0:v][0:a][1:v][1:a][2:v][2:a][3:v][3:a][4:v][4:a]concat=n=5:v=1:a=1[v][a]" \
  -map "[v]" -map "[a]" -c:v libx264 -crf 23 -preset medium -pix_fmt yuv420p \
  -c:a aac -b:a 128k -movflags +faststart episode-final.mp4
```

Verifikasi: durasi = jumlah scene × 10 detik (±0,2), resolusi =
resolusi target brief/genre.

### 3.8 Tahap 7 — Narasi (Arsitektur Suara)

Pemisahan suara adalah aturan terpenting tahap ini:

| Jenis suara | Sumber | Aturan |
|---|---|---|
| Dialog tokoh yang mulutnya terlihat | **Native dari prompt video** | Tidak pernah diganti/ditempel TTS |
| Narasi / suara hati / pembingkai | **TTS** (`/opt/hatch/bin/tts`), satu suara konsisten satu serial | Off-screen; tak butuh bibir |
| Bunyi lingkungan | Trek asli video sebagai bed (volume awal 0,70) | Selalu di bawah narasi; ducking lembut terukur 2-6 dB + EQ pocket saat ucapan |

- Persona narator Jalur A edukasi/dokumenter: datar-serius yang
  kontras dengan kekacauan visual boleh sebagai persona **narator**
  (bukan template dialog tokoh; dialog tokoh tetap uji 5 pintu,
  one-liner generik dilarang). Alternatif sah: suara hati tokoh
  utama; untuk tema religi/serius: narator hangat. Pilih SATU
  persona per serial.
- Budget kata: ±75 kata per 50 detik episode (±1,5 kata/detik). Tiap
  baris wajib berfungsi: hook / menaikkan taruhan / punchline /
  membingkai ulang gambar / cliffhanger / CTA. Narasi TIDAK PERNAH
  mendeskripsikan apa yang sudah terlihat.

Prosedur penempatan (jangan menebak timing):
1. Ukur dialog native dengan whisper (word timestamps). (Lingkungan
   pemilik: venv khusus + pin `av` tercatat di lampiran Bagian 18;
   agent lain memakai instalasi faster-whisper-nya sendiri.) Audio
   diekstrak
   ke WAV 16 kHz mono dulu. Untuk file ambien-berat, transkrip
   per-adegan-dialog dengan `vad_filter=True` lebih andal daripada
   transkrip satu file penuh (yang bisa berhalusinasi/berulang).
   ```bash
   ffmpeg -i episode-final.mp4 -af silencedetect=noise=-35dB:d=0.5 -f null - 2>&1 | grep silence_
   ```
2. Petakan sunyi; tempatkan tiap baris narasi di celah bebas-dialog:
   mulai ≥0,3 dtk setelah dialog sebelumnya, selesai ≥0,5 dtk sebelum
   dialog berikutnya. Narasi boleh menjembatani potongan scene;
   punchline harus mendarat di scene pemiliknya.
3. TTS per baris, ukur durasi tiap file. Baris lebih panjang dari
   jendelanya → urutan solusi: **pendekkan teks → atempo maks 1,15×
   [DIGANTI: atempo 1,4×, 2026-12-18] →
   geser offset → BUANG baris**. Baris tanpa jendela bersih dibuang —
   keputusan editing yang benar, bukan kegagalan (preseden: 1 dari 10
   baris Hisqil dibuang, episode tetap utuh).
4. Mix: bed awal 0,70 + ducking terukur, narasi 1,0, `adelay` per
   baris sesuai offset terukur. [DIGANTI: bed tetap 0,75.]

Struktur narasi per scene: S1 hook ≤8 kata sebelum dialog + open loop
setelah dialog • scene tengah: penarik taruhan + punchline setelah
dialog native • scene twist: punchline terikat adegan tepat di momen
pembuktian aturan • scene akhir: penegang + CTA sebagai teks & narasi.

### 3.9 Tahap 8 — Subtitle

- ASS, PlayRes 720x1280, font DejaVu Sans **40**, MarginL/R 30,
  MarginV 150, outline 2 (lebih besar → teks meluber dari frame 720px).
- **2 warna + CTA (sistem Jalur A ini):** narator = kuning
  `&H00FFFF`, dialog = cyan `&HFFFF00`, CTA penutup = kuning ukuran
  46 outline 3. Genre lain mengikuti sistem subtitle skill genrenya.
- Teks subtitle mengikuti **audio terucap** [DIGANTI: teks naskah,
  2026-12-18]; naskah hanya membantu ejaan nama/angka yang terbukti
  terucap. Timing = timing whisper (dialog) & timing penempatan mix
  (narasi). Jangan subtitelkan ambien/teriakan latar yang bukan
  dialog pendorong cerita.
- Bakar subtitle + mix narasi dalam satu render (pola filter
  `[0:v]ass=subs.ass` + amix bed/VO).
- **Cek visual wajib:** ekstrak frame di tengah tiap jenis subtitle
  (hook, dialog, punchline, CTA): terbaca, tak meluber, warna benar,
  tak menutupi wajah secara fatal.

### 3.10 Modul Gaya: Diorama Miniatur Sinematik & Arc Ritual Komunal

Style lock opsi: "Cinematic miniature diorama, tilt-shift look,
high-angle view, intricate tiny detailed model village, warm practical
lights glowing, never full-scale real world." Cocok: slice-of-life,
nostalgia, ritual komunal. Keuntungan teknis: pada skala miniatur,
kerumunan latar berhenti menjadi risiko drift (tak ada wajah yang
harus konsisten); tokoh utama tetap dibatasi seperti biasa.

Arc RITUAL KOMUNAL (tanpa antagonis): KUMPUL di titik ikonik bertanda
jelas → TUGAS BERSAMA (bergerak: patroli/prosesi/rute) → PULANG →
HADIAH KOMUNAL (makan/minum bersama). Mesin emosi = nostalgia & rasa
memiliki. Pacing boleh tenang, TAPI Hukum Anti-Freeze berlaku penuh
lewat gerak lembut kontinu (uap kopi, lampu berpendar, langkah patroli).

Autentisitas lokal = parit pertahanan: signage Indonesia DI DALAM
frame hanya 1–3 kata ("POS RONDA", "WARUNG KOPI") dan **wajib QC
ejaan**; bila salah eja, tutup dengan overlay deterministik atau
retake — teks generator salah eja tidak lolos. Kerumunan diorama
hanya tanpa wajah terbaca. Properti khas:
sarung, senter, kentongan, kopi tubruk, gorengan, tikar, petromaks.
Varian suara dialog-led sah di modul ini: percakapan tenang memimpin,
narasi TTS hanya pembuka & penutup/CTA. QC tambahan: konsistensi
tilt-shift antar-scene, skala properti (tidak ada objek full-scale
bocor ke dunia miniatur).

### 3.11 Bukti terukur jalur ini (jangan klaim tanpa angka)

| Kasus | Hasil terukur |
|---|---|
| Hisqil V1 → V2 → V3 + narasi | Sunyi 30 dtk → 11,3 (anti-freeze) → logika lulus V3 → 9,6 dtk total pasca-narasi; dinilai pemilik ±90% |
| Timun Emas (120 dtk) | Sunyi ≥0,5 dtk hanya 7,9 dtk; klimaks asli ditolak generator → varian komedi dipilih pemilik |
| Dewan Bayangan (120 dtk) | Sunyi 5,0 dtk total, maks 1,72 — fiksi murni berlabel untuk isu sensitif |
| Mak Lampir (120 dtk) | Drift umur/kostum dari rantai panjang → retake rantai pendek + kunci verbatim lulus |
| Uwais (120 dtk) | Sunyi 4,4 dtk total, maks 0,95 (terketat); era abad ke-7 lulus setelah 2 percobaan melawan prior modern model |

---

## BAGIAN 4 — Jalur B: Replikasi Referensi

Dipakai setiap kali user memberikan reel/video contoh untuk ditiru atau
dibuat versi lebih baiknya. Kegagalan asal-usul modul ini: versi pertama
Rara memakai rantai efek rekaan sendiri (katak → bangau → confetti →
mahkota) dan dinilai pemilik "kalah jauh dengan contoh" — karena yang
ditiru seharusnya MEKANIK referensi, bukan temanya saja.

1. **Ekstrak mekaniknya.** Buka/taonton referensi sendiri (browser),
   jangan mendesain dari judul/caption/ringkasan. List beat demi beat
   berurutan: objek, aksi, hasil terlihat, payoff yang tinggal di layar.
   Tandai SATU rantai transformasi yang menggendong efeknya (objek awal
   → tiap bentuk berubah → payoff akhir, dalam urutan referensi). Catat
   apa yang TIDAK PERNAH ditunjukkan referensi — di mana perubahan
   disembunyikan di balik gerak, benda lewat, cahaya, atau potongan.
   Cek ulang list beat ke referensinya sekali lagi sebelum menulis prompt.
2. **Petakan ke staging aman.** Pertahankan mekanik referensi PERSIS;
   jangan mengganti rantai karena terdengar lebih mudah/lebih orisinal.
   Ganti hanya yang tidak bisa dilakukan generator, dan ganti lewat
   STAGING (Bagian 2.3), bukan menulis ulang cerita.
3. **Tulis replika & anggaran take.** Naskah dalam urutan beat referensi
   dengan jumlah beat yang sama; gabungkan beat bila referensi butuh
   scene lebih sedikit; jangan mengarang beat baru. Kunci tokoh, setting,
   gaya sebelum prompt pertama; produksi lewat Jalur A. Generate shot
   transformasi heroik LEBIH AWAL; gagal dua kali → sederhanakan
   staging-nya, rantai sisanya tetap jalan.
4. **Nilai replika MELAWAN referensi**, beat demi beat — bukan melawan
   desain sendiri. Periksa identitas objek, lintasan, payoff tiap beat.
   Laporkan celahnya dengan jujur: beat mana yang gagal, penyebab
   staging-nya, perbaikan berikutnya. Jangan klaim replika setara
   referensi sebelum beat payoff lulus cek frame. Catat trik staging
   yang terverifikasi di bible proyek untuk replika berikutnya.

---

## BAGIAN 5 — Jalur C: Animasi Horor Kode (LAMPIRAN lingkungan pemilik)

**Ruang lingkup:** modul lingkungan pemilik, bukan bagian portabel
repo. Mesin canvas dan referensinya tinggal di luar repo ini.
Tanpa mesin dan referensi itu, berhenti dan laporkan prasyarat
hilang; jangan mengganti renderer sendiri dan jangan membaca
bagian ini sebagai hukum umum genre lain. Jalur C tidak memakai
checker prompt; gerbangnya naskah disetujui + cek gambar (5.7).

Membuat video animasi horor Indonesia 16:9 (1920x1080, 30 fps; 10 detik
sampai belasan menit) **100% dengan kode** — tanpa generator AI, tanpa
kuota generate. Semua gambar digambar canvas oleh mesin, musik & SFX
disintesis kode, narasi dari TTS. Path mesin/referensi di bawah
adalah fakta mesin pemilik bertanggal, bukan path yang diasumsikan
ada di agent lain.

Hantu tersedia: pocong, kuntilanak, genderuwo, tuyul, wewe gombel,
kuyang, hantu air. Lokasi: kebun bambu, pohon beringin, kuburan kamboja,
rumah kayu kampung, sumur tua, kamar pelita, sungai, hujan & petir.

### 5.0 ATURAN MUTLAK

- SEMUA gambar WAJIB dari fungsi draw mesin (`drawOrang`,
  `drawOrangWajah`, `drawPocong`, `drawKunti`, `drawKuyang`,
  `drawSungai`, `drawRumah`, dst. — daftar lengkap di `referensi/ASET.md`).
  DILARANG membuat penggambar/renderer sendiri (PIL, canvas buatan,
  siluet seadanya) dengan alasan apa pun. Mesin bermasalah → perbaiki
  pemasangannya atau pakai jalur PLAYER — jangan ganti gaya gambar.
- Standar mutu = `ENGINE/contoh/hantu-air` (kartun garis tinta tebal,
  tokoh berwajah berekspresi, close-up wajah, hantu jelas, banyak
  adegan). Baca `adegan.js`-nya SEBELUM menulis adegan apa pun. Hasil
  jauh di bawah itu (pemandangan kosong, tokoh tanpa wajah, satu adegan
  lama) = gagal, ulangi. Contoh pola lain: `anak-kuyang`, `kuburan-desa`,
  `kebun-bambu`, `galeri-aset`.
- JANGAN pernah meminta/menulis API key di chat atau file. ElevenLabs
  hanya lewat environment `ELEVENLABS_API_KEY` yang user set sendiri.

### 5.1 Persiapan mesin (sekali)

```bash
node -v                                   # butuh 18+
node "ENGINE/tools/setup.mjs"             # pasang paket (+ browser bila bisa)
```

- Setup mencetak `SIAP (jalur MP4, render tanpa browser)` = jalur MP4
  aktif lewat kanvas Node (`@napi-rs/canvas`, gambar identik). Unduhan
  browser (Playwright) yang gagal TIDAK masalah.
- Bila `npm` sama sekali gagal → **jalur PLAYER**: hasil
  `<proyek>-player.html` dibuka user di Chrome/Edge, tombol "Rekam
  video" menyimpan .webm. Jelaskan dalam satu kalimat.
- Render video panjang bisa melewati batas satu perintah: jalankan
  build di latar belakang dan laporkan saat selesai (preseden: episode
  128 detik = 3.849 frame ≈ 14 menit render).

### 5.2 Langkah 1 — Tanya pemilik (satu pesan, lalu tunggu)

Hanya bila brief belum menjawabnya; yang sudah ditentukan pemilik
tidak ditanyakan ulang. Lima hal: (1) cerita — naskah jadi atau buatkan dari ide; (2) durasi;
(3) suara: Ardi (laki-laki) / Gadis (perempuan) / ElevenLabs / rekaman;
(4) subtitle pakai/tidak; (5) hantu & tempat favorit (boleh kosong).
Jawaban kosong → bawaan: Ardi, subtitle tidak, hantu/tempat mengikuti
cerita. Bila user sudah menentukan sebagian (mis. memilih hantu &
tempat lewat opsi), jangan tanyakan ulang — lengkapi sisanya dengan
bawaan dan sebutkan pilihannya saat menyerahkan naskah.

### 5.3 Langkah 2 — Naskah (persetujuan WAJIB sebelum produksi)

Baca `referensi/NASKAH.md`. Kaidahnya:
- **Hook 10 detik pertama**: mulai dari kejanggalan, bukan perkenalan.
- **Satu kejadian per baris**, kalimat pendek 5–12 kata; horor dibaca
  pelan: ±120 kata/menit (30 dtk ≈ 60 kata; 3 menit ≈ 360 kata).
- Tunjukkan lewat indera (suara, cahaya, bau, dingin); hantu muncul
  belakangan. Tangga ketegangan: tanda kecil → tanda lebih jelas →
  penyangkalan ("mungkin cuma kucing") → bukti tak terbantah → PUNCAK
  → jeda → akibat/misteri tersisa.
- **Jeda sebelum kejutan**: baris sebelum puncak diberi `"jeda": 0.8`;
  kata puncak ditaruh di AKHIR kalimat ("...dan wajah itu sudah ada
  di depanku.").
- Lokal & nyata (kampung, pos ronda, kebun bambu, sumur, malam Jumat
  Kliwon, azan subuh pengakhir teror). **Tanpa gore** — seram dari
  suasana, bukan darah.
- Video panjang: Pembuka (hook + janji "kisah nyata") → Babak 1
  Kedatangan → Babak 2 Gangguan (legenda dari tokoh tua, suara berbeda
  bila perlu) → Babak 3 Puncak → Penutup menggantung + ajakan halus.
  Satu hantu utama per cerita.
- Dialog seperlunya (baris dialog perempuan memakai suara Gadis);
  narator tetap memandu.
- Tunjukkan naskah BERNOMOR + rencana hantu/lokasi per babak, lalu
  TUNGGU persetujuan pemilik. Persetujuan ini adalah gerbang naskah
  Jalur C (pengganti checker prompt); sesudah disetujui, langkah
  berikutnya jalan otonom sesuai laporan terakhir, tanpa minta
  persetujuan ulang per langkah kecuali cek gambar 5.7.

### 5.4 Langkah 3 — Folder proyek & naskah.json

```bash
cp -r "ENGINE/contoh/kebun-bambu" <proyek>     # berisi naskah.json, adegan.js, sfx.json
```

```json
{ "judul": "Rumah Nenek",
  "suara": { "sumber": "gratis", "voice": "id-ID-ArdiNeural", "rate": "+0%", "pitch": "-8Hz" },
  "subtitle": false, "akhir": 1.6,
  "baris": [ { "teks": "Kalimat pertama.", "jeda": 0.35 }, "Kalimat kedua." ] }
```

- `sumber`: `gratis` | `elevenlabs` | `rekaman` | `tanpa`.
- Ardi `pitch: "-8Hz"` = lebih berat/seram; `rate: "-3%"` s/d `"-5%"`
  untuk cerita lebih pelan. Gadis: `id-ID-GadisNeural`.
- Per baris boleh beda suara/pitch/rate (dialog tokoh; anak laki-laki:
  Ardi `pitch "+45Hz", rate "+10%"`; anak kedua: Gadis `pitch "-12Hz"`).
- `jeda` = hening setelah baris (detik); sebelum kejutan 0,6–1,0.
- `akhir` = ekor hening penutup (1,6 bawaan; 2,5–3,0 untuk ekor scare).

### 5.5 Langkah 4 — Suara

```bash
node "ENGINE/tools/suara.mjs" <proyek>
```

Keluar `audio/vo.wav`, `kata.js`, daftar waktu `B(i)` tiap baris. Baris
tak berubah tidak dibuat ulang (cache); naskah berubah → jalankan lagi.

**Catatan lingkungan TERVERIFIKASI (2026-12-09):** suara gratis
Microsoft Edge TIDAK terjangkau dari VM ini (koneksi TLS ke layanan
Microsoft ditolak, `EPROTO`, retries habis) — jangan mengulang
panggilan yang ditolak berkali-kali. Jalur resmi yang dipakai:
`"sumber": "rekaman"` dengan file per baris `rekaman/01.mp3`,
`02.mp3`, … yang diproduksi memakai TTS yang tersedia di lingkungan
pemilik (perintah persisnya fakta lingkungan, bukan hukum);
mesin memperkirakan timing kata dari panjang huruf — cukup untuk
jangkar `K()`. Alternatif terakhir: `"sumber": "tanpa"` (subtitle
WAJIB menyala). Episode perdana terverifikasi dengan jalur rekaman:
"Kuyang di Kebun Bambu" (31 baris, 128,3 detik).

### 5.6 Langkah 5 — Adegan (`adegan.js`, ditulis dari nol)

Baca `referensi/ASET.md` dulu. Pola:
`adegan(dari, sampai, (ctx, lt, t) => {...}, 'cut')` — `lt` detik di
dalam adegan, `t` detik video.

- **Waktu selalu dari naskah**: `B(i)` awal baris i, `BA(i)` akhir
  baris, `K('kata')` awal kata (`K('kata', 2)` kemunculan kedua).
  Adegan terakhir berakhir di `PROYEK.durasi`. Tidak ada celah 0 →
  durasi.
- Adegan berganti tiap 1–2 baris (3–7 detik); patokan ±1 adegan per
  3–5 detik (video 4 menit = 50–70 adegan). Jangan memperpanjang satu
  adegan untuk banyak kalimat.
- Gambar menggambarkan kalimatnya PERSIS: "senternya mati" → close-up
  senter padam; "terdengar tawa" → hantu muncul TEPAT di `K('tawa')`.
- Kamera selalu hidup: `handheld(t)` + dorong pelan (zoom 1,0 → 1,1);
  kejutan = `hit()`, kilat, zoom cepat. Lapisan parallax (langit 0,08–
  0,12; tengah 0,3–0,6; utama 1; depan 1,5).
- Video panjang: buat fungsi lokasi dipakai ulang di atas file
  (mis. `function kebun(ctx, t, cam, o) {...}`) lalu panggil dengan
  kamera wide/medium/close-up/POV berbeda.
- Tokoh SELALU berwajah: `drawOrang` (badan; `scared`, `look`, `walk`,
  `flip`, `senter`) & `drawOrangWajah` (close-up; `scared`, `look`,
  `lit`, `sweat`). Close-up wajah tiap 2–3 adegan. Maksimal satu adegan
  pemandangan kosong per babak.
- Hantu hanya dari fungsi hantunya (`drawPocong`, `drawKunti`,
  `drawKuyang`, `drawGenderuwo`, `drawTuyul`, `drawWewe`,
  `drawHantuAir`). Dari jauh cukup `glowAt` titik berwarna; wajah hantu
  jangan diperlihatkan penuh sebelum puncaknya.
- Tiap babak SATU puncak jump scare: `jumpScare(ctx, t - mulai, t,
  (c,t) => gambarWajahBesar)` diarahkan ke kata puncak yang persis.
  Jangan jump scare tiap adegan — tegangkan dulu.
- Gelap dingin: langit malam, kabut, `moonRim`, `darken`; sumber cahaya
  hangat (senter, pelita, jendela) untuk kontras. Jangan pakai
  `ctx.filter` langsung pada gambar besar (sangat lambat) — pakai
  `kabur(ctx, px, c => {...})`.

### 5.7 Langkah 6 — Cek gambar (GERBANG WAJIB)

```bash
node "ENGINE/tools/render.mjs" <proyek> cek 1.5,4.2,7,9.8,12   # detik tersibuk, satu per adegan
```

LIHAT `<proyek>/cek/kontak.jpg` sendiri: tokoh tidak terpotong/aneh,
hantu jelas tapi seram, cahaya tidak terlalu gelap (kecuali beat gelap
yang dirancang), tidak ada error, mutu setara `contoh/hantu-air`.
Perbaiki & cek ulang bila perlu. Kirim lembar kontak ke pemilik dan
minta persetujuan lanjut sebelum SFX/render (gerbang cek gambar
Jalur C).

### 5.8 Langkah 7 — Efek suara (`sfx.json`)

Baca `referensi/SUARA.md`. Format waktu: angka detik | `B4`/`BA4`
(baris dari 0) | `K:kata`, `K:kata#2` | `A3` (adegan dari 0) | geser
`K:mati+0.2`, `B5-0.5`.
- `suasana`: malam (jangkrik+angin) / kuburan / angin / hujan / kamar.
- `musik`: drone (latar umum) / tegang (naik sampai TEPAT sebelum jump
  scare) / gamelan (pembuka, suasana kampung).
- `sunyi`: 0,25 detik sebelum tiap waktu terdaftar, suasana & musik
  dimatikan → kejutan terasa lebih keras. Daftarkan kata puncak scare
  dan kata pengungkapan nama hantu.
- `efek`: klik, kedip, detak (jantung), langkah, whoosh, swish, debam,
  ketukan, derit-pintu, petir, gong, burung-hantu, lolongan, bisikan,
  tawa-kunti (dibuat dari suara perempuan — butuh internet; bila jalur
  suara sedang mode rekaman/offline, ganti dengan bisikan+lolongan),
  tawa-genderuwo, sting (hentakan scare, boleh keras). Volume bawaan:
  suasana 0,22, musik 0,35, efek 0,55, narasi 1.

### 5.9 Langkah 8 — Render

```bash
# Jalur MP4 (naskah tidak berubah sejak langkah 4):
node "ENGINE/tools/build.mjs" <proyek> --lewati-suara
# Jalur PLAYER (bila MP4 tidak bisa):
node "ENGINE/tools/render.mjs" <proyek> adegan
node "ENGINE/tools/audio.mjs" <proyek>
node "ENGINE/tools/player.mjs" <proyek>    # -> <proyek>-player.html
```

Verifikasi hasil: ffprobe (durasi = durasi naskah, 1920x1080, stream
audio ada) + ekstrak 1–2 frame kunci (termasuk frame jump scare tepat
di kata pemicunya) dan lihat. Baru serahkan (Bagian 7).

### 5.10 Langkah 9 — Serahkan & revisi

Kirim file + ringkasan 2–3 kalimat: durasi, hantu yang muncul, cara
revisi ("ganti kalimat ke-5", "kuntinya lebih lama", "tambah hujan").
Revisi naskah → ulangi dari 5.5; revisi gambar → 5.6–5.7; revisi SFX →
5.8 lalu render `--lewati-suara`.

### 5.11 Gaya wajib Jalur C

Malam Indonesia yang dingin: biru tua kehijauan, bulan pucat, kabut
tipis, garis tinta tebal. Hantu klasik digambar khasnya: pocong kafan
bersimpul & melompat; kuntilanak gaun putih rambut menutup wajah;
genderuwo besar berbulu mata merah; tuyul botak kecil berlari; wewe
gombel tua tinggi rambut putih; kuyang kepala melayang berpendar
merah. Narasi pelan berat berjedah. Subtitle (bila dipakai) putih
tebal bergaris hitam, 2–4 kata per baris. Tanpa gore eksplisit.

---

## BAGIAN 6 — Jalur D: Explainer Fakta Unik

Sumber formula: carousel explainer animasi AI Adi Wardana (Facebook,
Des 2026) — tiga unit mandiri dalam satu posting: teori shower air
panas Alcatraz & pelarian Morris–Anglin 1962; mikrobioma ±30 triliun
sel manusia vs ±38 triliun bakteri; belut Jepang kabur lewat insang
ikan predator (studi: 32 belut, 13 mengeluarkan ekor, 9 lolos utuh
dalam ±1 menit). Komentarnya didominasi pertanyaan produksi — format
ini menarik penonton awam DAN sesama kreator.

### 6.1 Formula konten

1. **Satu fakta kontraintuitif per unit** (30–90 detik) — satu klaim
   yang menghentikan scroll. Bukan daftar fakta.
2. Tiga jenis hook terverifikasi: *myth-busting/teori populer* (klaim
   terkenal dengan penjelasan mekanis mengejutkan), *kontras angka
   raksasa* (dua angka besar berdampingan), *twist survival dari studi
   nyata* (data percobaan spesifik).
3. **Angka keras = mesin kredibilitas.** Selalu angka persis dari
   sumbernya (12°C, 32 ekor, 9 lolos, ±1 menit); angka dibaca perlahan
   dengan jeda mikro sebelumnya. "Banyak sekali" membunuh rasa "wah".
4. Struktur per unit: `hook klaim (0–3 dtk) → konteks singkat →
   mekanisme "bagaimana bisa" → angka/data penopang → twist/payoff
   terakhir`. Kalimat terakhir menambah SATU kejutan lagi, bukan
   ringkasan.
5. Format seri: satu posting boleh memuat 3 unit mandiri (carousel/
   seri bernomor); tiap unit tetap utuh ditonton sendiri.

### 6.2 Gerbang akurasi (WAJIB, sebelum naskah ditulis)

1. Setiap fakta harus bisa ditunjuk sumber nyatanya (studi/jurnal/
   catatan sejarah). Contoh terverifikasi: mikrobioma = estimasi
   Sender dkk. 2016; belut = studi Jepang 2024 (ikan dark sleeper).
2. **Labeli tingkat kepastian** di naskah & caption: FAKTA (data
   studi/catatan resmi) boleh tegas; TEORI populer (mis. shower
   Alcatraz — diyakini luas, bukan kebijakan terdokumentasi) WAJIB
   disebut "menurut teori yang beredar". Jangan pernah menaikkan
   teori menjadi fakta.
3. Hierarki sumber: jurnal/data resmi > institusi > media
   bereputasi > teori populer. Catat URL, tanggal akses, dan label
   per klaim; klaim tanpa catatan itu dibuang. Angka dicek ke
   sumber tertinggi yang tersedia; dua sumber setingkat berbeda →
   pakai rentang ("±", "sekitar") dan sebut kedua sumbernya.

### 6.3 Produksi & larangan

- Produksi lewat Jalur A apa adanya; bedanya isi: subjeknya objek/
  proses (sel, penjara, ikan), bukan tokoh cerita — petakan "tokoh" →
  subjek tetap, "aturan dunia" → fakta yang tidak boleh dilanggar
  visualnya, "punchline" → momen "aha", "cliffhanger" → pertanyaan
  episode berikutnya. Visual WAJIB terus bergerak (zoom proses, pan
  peta, animasi mekanisme); tidak ada shot statis/diagram diam >2 dtk.
- Paket posting: judul = klaim kontraintuitifnya sendiri; cover 3–5
  kata kapital; caption membuka dengan label kepastian + sumber;
  komentar pin = "fakta apa lagi yang mau dibongkar?" (panen topik).
- DILARANG: banyak fakta tak berkaitan dalam satu unit; klaim tanpa
  sumber; teori dinyatakan fakta; hook menipu (klaim judul tidak
  dijawab isi).

---

## BAGIAN 6B — Pola Hibrida Cerita-Explainer (Jalur A × Jalur D)

Sumber pola: reel "Katanya" (Facebook, 8 Des 2026, 2.878 likes) —
fabel dua petani (Wasis berbaju merah memakai jerami sebagai mulsa vs
Trimo berbaju biru yang membakar & membajak bersih) yang di tengahnya
menyisipkan segmen penjelasan ilmiah mulsa + angka keras (1 hektar
padi ≈ 5 ton jerami). Dipakai untuk topik kearifan lokal / pertanian /
sains terapan, di mana nilai bagikannya adalah "kenapa"-nya, bukan
hanya ceritanya. Produksi lewat Jalur A; semua fakta lewat gerbang
akurasi Jalur D (§6.2).

### Struktur beat (12 adegan; kompres proporsional untuk durasi lain)

1. **Dua tokoh kontras dikunci warna & metode** — tokoh bijak vs tokoh
   konvensional yang mengejek. Satu warna dominan berbeda per tokoh
   (mis. merah vs biru) diulang verbatim di setiap prompt, seperti
   kunci aksesori.
2. **Metode ganjil DITUNJUKKAN dikerjakan** — penonton melihat sendiri
   cara tokoh bijak menyiapkan mekanismenya (jerami dibiarkan berdiri,
   menanam dengan tugal). Metode yang hanya diceritakan = payoff tidak
   kredibel (pelajaran yang sama dengan parit Jaka yang harus terlihat).
3. **Ejekan** — tokoh bijak dicap pemalas/aneh oleh tokoh konvensional.
4. **Ujian alam** — kemarau/bencana yang sama menimpa keduanya; kedua
   lahan ditampilkan dalam kondisi pembanding yang adil.
5. **Pemeriksaan diam-diam** — sang pengejek memverifikasi dengan mata
   sendiri (mengintip malam hari). WAJIB ada: konversi tanpa verifikasi
   terbaca sebagai propaganda, bukan cerita.
6. **Kontras hasil** — subur vs gagal, ditunjukkan berdampingan.
7. **SEGMEN PENJELASAN (1–2 adegan, satu blok utuh)** — narasi
   memimpin, memecah mekanisme poin demi poin (selimut → lembap →
   penguapan tertahan → gulma tertekan → terurai jadi pupuk). SETIAP
   poin mendapat visual pembuktinya sendiri (zoom ke tanah, tetes air,
   cacing tanah); angka keras mendarat di segmen ini.
8. **Penutup adopsi** — sang pengejek meniru metode itu musim
   berikutnya + CTA.

### Aturan pola

- Segmen penjelasan adalah SATU blok sesudah payoff cerita dan
  sebelum penutup adopsi — tidak pernah disisipkan mencicil ke dalam
  drama (merusak pacing cerita) dan tidak pernah ditaruh di awal
  (membunuh hook).
- Rasio acuan untuk durasi 90–120 dtk: cerita 70%, penjelasan 20%,
  penutup 10%, toleransi ±10 poin persen per bagian. Untuk <60 dtk
  rasio tidak dipaksakan; utamakan hook, mekanisme, payoff.
- Tokoh bijak tidak pernah menjelaskan panjang lebar di dalam drama;
  penjelasan adalah wilayah NARATOR di segmen 7. Tokoh cukup satu
  kalimat sikap ("Aku tidak membakar masa depan sawahku.") bila perlu.
- Semua klaim mekanisme & angka di segmen 7 wajib lolos §6.2 (sumber
  nyata, label kepastian); yang tidak terverifikasi dibuang, bukan
  dibulatkan.
- QC tambahan: frame pembanding adegan 4 & 6 harus adil (sudut/cahaya
  setara — kontras hasil tidak boleh lahir dari manipulasi shot), dan
  tiap poin penjelasan terverifikasi punya visualnya di frame.

---

## BAGIAN 7 — Standar Editing & Pengiriman (semua jalur)

1. **Rakit & normalisasi** sesuai kunci final bible proyek dan
   resolusi/rasio brief + genre (Jalur A vertikal baku 720x1280;
   serial mengikuti format episodenya). Jalur C: native 1920x1080
   30fps. Crop tokoh hanya dengan persetujuan pemilik.
2. **Arsitektur suara tiga lapis, tidak pernah bertabrakan:** dialog
   native (atau narasi utama Jalur C) → narasi tambahan hanya di celah
   terukur → musik/SFX di bawah keduanya (suasana mengecil saat
   narasi; musik tegang berhenti di titik sunyi sebelum kejutan).
3. **Ukur sunyi sebelum & sesudah narasi** (ambang −35 dB, celah
   ≥0,5 dtk dihitung dan dilaporkan di setiap pengiriman). Gerbang
   vonisnya tabel `AGENTS.md` Bagian 5 (0 sunyi tak disengaja
   ≥0,5 dtk; edukasi jeda tanpa suara manusia maks 0,4 dtk; jeda
   terencana tertulis di manifest dengan ambience hidup dikecualikan
   dan disebut di laporan).
4. **Subtitle diverifikasi VISUAL** di frame hasil (bukan hanya file
   teksnya): terbaca, warna benar, tidak meluber, tidak menutupi wajah
   secara fatal.
5. **Verifikasi akhir wajib sebelum unggah:** ffprobe (durasi,
   resolusi target jalur, stream audio ada) + ekstrak frame kunci
   (klimaks/jump scare tepat di kata pemicunya) dan lihat.
6. **Pengiriman = file sampai ke tangan pemilik lewat kanal yang
   disetujui pemilik.** Upload ke layanan luar hanya sesudah izin
   eksplisit yang menyebut layanan + file [DIGANTI: wajib upload
   Muse storage, 2026-12-18]; kedaluwarsa tautan disebut dari
   respons layanan itu, bukan asumsi 48 jam. Sertakan paket posting
   lengkap (judul, teks cover, caption/disclaimer, CTA, saran
   komentar pin) dalam pesan yang sama bila tugasnya rilis.
   "Tersimpan di workspace" BUKAN pengiriman. Jangan klaim tautan
   sudah jadi sebelum URL benar-benar kembali.
7. **Catat ke bible proyek:** referensi kontinuitas terakhir tiap scene,
   file final, keputusan QC (termasuk baris narasi yang dibuang +
   alasannya), kegagalan baru — agar produksi berikutnya tidak
   mengulanginya.

---

## BAGIAN 8 — Katalog Kegagalan Terverifikasi (bukti historis)

Ruang lingkup: bukti historis bertanggal dari produksi pemilik;
butirnya mengikat hanya lewat aturan berlaku yang dirujuknya
(Kontrak pemakaian + tabel amendemen). Path/nama proyek/alat lokal
di katalog ini adalah fakta lingkungan, bukan prasyarat agent lain.

**Logika & konsistensi (Jalur A/D)**
1. Efek persepsi bocor ke shot lebar (zoom jadi transformasi fisik) —
   Hisqil V2. → World rule per shot di blok prompt 4 + QC frame.
2. Efek tetap hidup setelah syarat matinya terpenuhi (kacamata lepas,
   kucing tetap singa). → Syarat mati ditulis di bible & prompt,
   dibuktikan di scene twist.
3. Rantai snapshot panjang → drift umur (anak jadi dewasa), kostum
   berubah warna, gaya kartun→fotoreal — Mak Lampir, Hisqil V2. →
   Kunci verbatim termasuk umur; retake = rantai pendek.
4. Aksesori berpindah tokoh; peran tertukar; tokoh terduplikasi dua
   ukuran; tokoh utama hilang di paruh kedua scene. → Blok kunci 2–3
   + checklist QC §3.6.
5. Frame hitam total dari beat "lampu mati" — Dewan Bayangan S5. →
   Beat gelap wajib menyisakan siluet/cahaya sisa.
6. Model menggambar versi modern benda bersejarah (pita emas Ka'bah,
   masjid modern untuk abad ke-7) — Uwais, 2 percobaan. → Negasi
   eksplisit berulang + era lock di bible.

**Generator & mesin (Jalur A/D)**
7. Klimaks ditolak generator (kejar nyaris-menangkap, raksasa tenggelam
   di lumpur mendidih) — Timun Emas S9/S10. → Varian setara yang lolos
   disiapkan; user yang memilih.
8. Snapshot gambar ditolak sebagai resume video (`invalid_resume_id`)
   — Hisqil V3 S1. → Scene 1 standalone dari file gambar.
9. Morph terbuka meleleh & drift — Rara Revisi 1. → Staging
   tersembunyi (Bagian 2.3) + mekanik referensi dipertahankan (Bagian 4).
10. **Generator video menolak total dengan error wilayah/akun (403
    `video_not_available`)** — terjadi saat Uwais (pulih sendiri
    beberapa jam kemudian) dan berulang 2026-12-09 (Jaka). → JANGAN
    mengulang panggilan yang ditolak berkali-kali dan jangan menjanjikan
    jam pulih. Laporkan apa adanya, siapkan semua aset sampai prompt
    final, dan tunggu sinyal user ("lanjut") untuk mencoba lagi.
    Jalur C tidak terpengaruh error ini.
11. Kuota harian video habis (`video_daily_budget_exhausted`, 429,
    tidak bisa di-retry paksa) — Rara. → Sama seperti butir 10:
    persiapan lanjut, produksi menunggu sinyal user.

**Audio & pasca (Jalur A/D)**
12. faster-whisper rusak oleh versi PyAV yang salah (lingkungan
    pemilik). → Pin versi `av` yang terverifikasi di lingkungan itu
    (lampiran Bagian 18); file kerja besar jangan di tmpfs kecil.
13. Whisper berhalusinasi/berulang pada audio ambien-berat dan salah
    dengar nama/angka. → Transkrip per-adegan-dialog + `vad_filter=True`;
    subtitle mengikuti audio terucap [DIGANTI: teks naskah,
    2026-12-18], naskah hanya membantu ejaan yang terbukti terucap.
    Salah dengar ASR yang dibantah dengar manusia + waveform =
    kuning tercatat, bukan retake otomatis.
14. TTS lebih panjang dari celah sunyi. → Urutan §3.8 langkah 3;
    jangan pernah menumpuk dialog native.

**Jalur C**
15. Edge TTS tak terjangkau dari VM (TLS `EPROTO`). → Mode `rekaman`
    dengan TTS Helio per baris (Bagian 5.5); jangan retry berkali-kali.
16. Adegan digambar dari tebakan detik, bukan timing kata → gambar dan
    narasi tidak sinkron. → Jangkar `B(i)`/`BA(i)`/`K('kata')` wajib.
17. Render panjang melewati batas satu perintah. → Jalankan build di
    latar belakang; laporkan hasil saat selesai, jangan memancing
    polling.

**Pengiriman**
18. Tautan storage kedaluwarsa (lima film kedaluwarsa 2026-12-09;
    umur tautan fakta layanan saat itu). → Sebutkan kedaluwarsa dari
    respons layanan saat mengirim; file asli selalu utuh di folder
    proyek — unggah ulang hanya atas izin pemilik menyebut layanan
    + file.
19. Kegagalan khas take panjang 30 detik (terverifikasi pilot
    2026-12-17: dialog dua tokoh bergeser lebih awal sampai ±2,5
    detik dari grid dan model menyisipkan ganti sudut internal;
    speaker-lock dua tokoh dan identitas beat akhir justru bertahan;
    freeze tengah take dan properti teleport tetap antisipasi). →
    Katalog + mitigasi lengkap di Bagian 20.7; QC khusus di 20.5.

---

## BAGIAN 9 — Template Siap Salin

Template mengikuti matriks genre `AGENTS.md` Bagian 2.1 terbaru;
path proyek ditulis placeholder `<folder-proyek>`, bukan path lokal
pemilik.

**A. World bible proyek (isi sebelum produksi Jalur A/B/D):**
```text
Judul kerja: <...>   Jalur: A/B/D   Style lock: <satu kalimat>
Tokoh A: <nama, umur, ciri verbatim, aksesori, sifat, tujuan>
Tokoh B: <nama, umur, ciri verbatim, aksesori, sifat, peran>
Keanehan dunia: <apa yang terjadi> — BATASNYA: <apa yang tidak pernah terjadi>
Bahasa kamera: <efek persepsi hanya di shot berpenanda X; shot lain selalu normal>
Syarat mati efek: <ketika X, efek berhenti seketika dan DITUNJUKKAN di layar>
Era & autentisitas: <periode, bangunan, pakaian, properti khas; negasi modernnya>
Logline: <tujuan + gangguan + pembalikan>
Open loop Scene 1: <...> → ditagih di: <scene terakhir>
Dialog native per matriks genre (Jalur A maks 5 kata, 1/scene): S__ "<...>" / S__ "<...>"
CTA penutup: <pertanyaan komentar>
Paket posting: judul <...> / cover <...> / komentar pin <...>
```

**B. Lembar QC per scene (Jalur A/D):**
```text
Scene __: file ______ referensi kontinuitas ______
Frame 1/3/5/7/9 diperiksa: [ ]
Tokoh tepat 1× & selalu hadir [ ]  Umur/kostum verbatim [ ]  Aksesori benar [ ]
Aturan dunia utuh [ ]  Tidak ada objek ganda [ ]  Skala konsisten [ ]
Gaya utuh [ ]  Peran benar [ ]  Tidak ada hitam prematur [ ]
Sebab terlihat sebelum reaksi [ ]  (Diorama: ejaan signage [ ] skala miniatur [ ])
Status: HIJAU / KUNING (MAYOR) / MERAH (FATAL) — catatan: ______
Jika FATAL: retake ke-__ dengan penyederhanaan & rantai baru dari: ______
```

**C. Tabel naskah narasi (Jalur A/D):**
```text
# | Offset target | Fungsi | Teks (≤8 kata/baris, total ±75 kata/50 dtk) | Durasi TTS | Status
1 | sebelum dialog S1 | Hook | ... | ... | pakai/buang
```

**D. Naskah horor (Jalur C):** baris bernomor, satu kejadian per baris,
5–12 kata, `"jeda"` 0,8–0,9 di baris sebelum puncak, kata puncak di
akhir kalimat; sertakan rencana hantu & lokasi per babak saat meminta
persetujuan.

**E. Paket posting (semua jalur):** judul = konflik/klaimnya sendiri •
teks cover 3–5 kata kapital • caption (label fiksi/fakta + sumber bila
ada) • CTA • komentar pin yang memanen respons untuk episode berikut.

---

## BAGIAN 10 — Definition of Done Terpadu

Sebuah produksi dinyatakan SELESAI hanya bila semua yang relevan
tercentang:

- [ ] Genre/jalur dipilih lewat routing `AGENTS.md` Bagian 2 + Bagian 0 dokumen ini; prosedur jalur dibaca.
- [ ] Bible proyek tertulis sebelum produksi (aturan dunia, kunci
      tokoh/aset, era) dan tidak dilanggar satu frame pun.
- [ ] (Jalur B) Beat referensi diekstrak & mekaniknya dipertahankan;
      celah terhadap referensi dilaporkan jujur.
- [ ] (Jalur D) Semua fakta bersumber & berlabel kepastian.
- [ ] Semua adegan lulus gerbang QC jalur itu (frame 1/3/5/7/9 atau
      lembar kontak); tidak ada status FATAL yang ikut terakit;
      retake tercatat beserta rantainya.
- [ ] (Take panjang 30 detik, hanya bila dipilih eksplisit pemilik)
      Arsitektur 2×30 dialog dua tokoh terverifikasi pilot 2026-12-17
      (20.6) sebagai bukti opsi; pilot ulang bila arsitektur berubah
      material. Tiap take lulus QC 20.5 (durasi, pola cut
      coverage/kontinu sesuai rencana, identitas awal–tengah–akhir,
      transkrip per segmen 10 detik).
- [ ] Dialog/narasi terverifikasi dari pengukuran nyata (whisper/VAD
      atau timing kata mesin); narasi tidak menimpa dialog; baris yang
      dibuang tercatat + alasannya.
- [ ] Sunyi final terukur & dilaporkan (total + celah maksimum).
- [ ] Subtitle terverifikasi di frame hasil (hook, dialog, punchline,
      CTA / scare).
- [ ] ffprobe lulus: durasi, resolusi target jalur, stream audio ada;
      frame kunci (klimaks/scare) diekstrak & dilihat.
- [ ] File final terkirim lewat kanal yang disetujui pemilik
      (upload hanya sesudah izin layanan + file; kedaluwarsa dari
      respons layanan) + paket posting bila rilis.
- [ ] Bible proyek diperbarui: referensi kontinuitas, file final,
      keputusan QC, kegagalan baru.

---

## LAMPIRAN — Peta File, Mesin & Batas Alat (lingkungan pemilik, opsional)

Lampiran ini fakta lingkungan pemilik bertanggal, BUKAN hukum dan
bukan prasyarat portabel. Path yang tidak ada di agent lain bukan
rujukan putus yang harus dikejar: berhenti pada langkah yang
membutuhkannya dan laporkan prasyarat hilang.

- **Dokumen ini** adalah standar umum lapis 4 (Kontrak pemakaian);
  salinan terpasang di lingkungan pemilik berada di folder skill
  agent pemilik.
  Skill lama (`viral_video_story`, `reference_reel_replication`,
  `horor-animasi`, `fakta_unik_explainer`, `produksi-video-terpadu`)
  berstatus ARSIP — isinya sudah terlipat ke dokumen ini.
- **Mesin horor (alat, bukan dokumen):** `~/horor-animasi/` — `engine/`
  (34 berkas; `tools/build.mjs`, `tools/suara.mjs`, `tools/render.mjs`)
  + `referensi/` (`NASKAH.md`, `ASET.md`, `SUARA.md`) + `engine/contoh/`
  (`hantu-air` = standar mutu; `anak-kuyang`, `kuburan-desa`,
  `kebun-bambu`, `galeri-aset`). Mesin tidak digantikan oleh dokumen
  ini; yang digantikan adalah dokumen prosedurnya (kini Bagian 5).
- **Bible proyek** (satu per produksi, di `<folder-proyek>`):
  proyek-proyek historis pemilik (Hisqil, Timun Emas, Dewan
  Bayangan, Mak Lampir, Uwais, Rara, Jaka, Kuyang) bible-nya tinggal
  di folder proyek masing-masing di lingkungan pemilik, tidak ikut
  repo ini.
- **Alat & batas terverifikasi di lingkungan pemilik:** generator
  video 1 panggilan = 1 klip ±10 detik ATAU 1 take panjang tepat
  30,000 detik (terverifikasi 2026-12-17, Bagian 20.0/20.6); kuota
  mengikuti cara hitung `AGENTS.md` Bagian 4 butir 3; output
  teramati 720x1280 untuk format vertikal itu (format lain mengikuti
  brief/genre + kemampuan terverifikasi). Nama tool, path TTS,
  venv whisper, dan layanan storage persisnya adalah fakta
  lingkungan pemilik; agent lain memakai padanannya sendiri dan
  upload hanya sesudah izin layanan + file.
- **Riset pendukung** horor (2026-12-09) tinggal di lingkungan
  pemilik; pola yang mengikat Jalur C sudah tertulis di Bagian 5.

---

## BAGIAN 11 — Peningkatan v2 (2026-12-09, atas perintah pemilik)

### 11.1 Prompting v2 — blok [0], [7], [8]
[DIGANTI: anatomi final 10 label [0]–[9] Bagian 12.4, 2026-12-18.]
Blok [1]–[6] tetap wajib di dalam anatomi itu. Tambahkan:
- **[0 REFERENCE MECHANIC]** (Jalur B): satu kalimat mekanik referensi yang
  dipertahankan persis (rantai sebab-akibat/payoff), ditulis sebelum style lock.
  Yang ditiru adalah mekaniknya, bukan dialog/teks persisnya.
- **[7 TEXT & COUNT LOCK]**: generator DILARANG membuat teks terbaca, angka,
  logo, dan watermark — semua teks/angka/data ditambahkan di editing agar
  ejaan dan angkanya pasti benar. Pengecualian signage diorama 1–3
  kata (3.10) wajib QC ejaan; salah eja = overlay deterministik
  menutupinya atau retake. Benda yang dihitung penonton (karung,
  baris tanaman, tokoh) dikunci jumlah persisnya ("exactly 11 sacks on the
  left, exactly 9 sacks on the right").
- **[8 CONTINUITY ANCHOR]**: kalimat pembuka scene = keadaan akhir scene
  sebelumnya (posisi tokoh kiri/kanan, benda di tangan, arah cahaya), dan
  kalimat penutup = jangkar untuk scene berikutnya. Blocking kiri/kanan
  tokoh dikunci per proyek (mis. tokoh bijak selalu kiri, pengejek kanan
  pada shot pembanding) agar perbandingan adil dan terbaca.
- **Color lock tokoh**: satu warna dominan berbeda per tokoh, diulang
  verbatim di setiap prompt seperti kunci aksesori (Pola Hibrida §6B).
- **Shot language eksplisit**: sebut ukuran shot (wide/medium/close-up/
  top-down), arah gerak kamera, dan satu gerakan kamera saja per scene.
- Scene pembanding (sebelum/sesudah, lahan A/B) wajib sudut, cahaya, dan
  skala setara — kontras hasil tidak boleh lahir dari manipulasi shot.

### 11.2 Editing v2 — standar profesional terukur
- **Hook title 0–3 detik**: judul konflik besar di sepertiga atas, hilang
  sebelum dialog pertama selesai. Teks selalu dari editing, bukan generator.
- **Pattern interrupt tiap 2–3 detik hanya untuk edukasi/iklan/
  explainer** (punch-in zoom halus, potongan ke close-up, overlay
  data). Drama/serial/tempur mengikuti napas adegan dan matriks
  genre; interrupt tidak boleh memotong jeda napas/reaksi terencana.
- **Data overlay**: angka keras tampil sebagai kartu teks editing
  (fade/slide masuk, bunyi pop pelan), satu angka per kartu, maks 3 kartu
  per segmen penjelasan. Sumber angka disebut di caption.
- **Audio ducking**: bed musik/ambien turun otomatis di bawah narasi
  (sidechain), bukan volume tetap. Narasi tetap hanya di celah dialog.
- **Loudness final**: target −14,0 LUFS, rentang lolos −16,0 s.d.
  −12,0 LUFS integrated terukur di file final sesudah encode, true
  peak ≤ −1,0 dBTP [DIGANTI: ±−14 LUFS tanpa rentang, 2026-12-18];
  ukur dan laporkan. Sunyi tetap diukur (Bagian 7 butir 3).
- **SFX penanda beat**: whoosh di transisi, pop di kartu data, sting pelan
  di twist — di bawah dialog, tidak menutupi kata.
- **Caption karaoke/penekanan**: kata kunci (angka, istilah) ditebalkan/
  diwarnai berbeda; caption di zona aman bawah, tidak menutupi wajah.
- **Color grade konsisten**: saturasi/kontras/sharpen satu resep untuk
  semua scene agar rantai snapshot terasa satu film.
- **Transisi**: default hard cut/match cut. Xfade/crossfade
  0,25–0,4 dtk hanya untuk lompatan waktu/lokasi yang disengaja,
  bukan sambungan aksi kontinu [DIGANTI: xfade antar-scene cerita
  sebagai default, 2026-12-18]. J/L cut audio mengikuti matriks
  genre.
- **End card CTA 2 detik terakhir**: pertanyaan komentar tampil sebagai
  teks besar sambil aksi cliffhanger/adopsi tetap bergerak di belakangnya.
- QC tambahan v2: hook title terbaca di frame detik 1, kartu data tidak
  menutupi subjek, loudness terukur, tidak ada teks generator yang salah
  eja lolos ke final.

---

## BAGIAN 12 — Penggabungan v3: Konsistensi & Sinkron Audio-Video (2026-12-09)

Digabungkan atas perintah pemilik dari empat sumber di folder Drive
"SKILL MUSE BIKIN VIDIO CERITA": `BLUEPRINT-SKILL-VIDEO-CERITA-VIRAL.md`,
`DOKUMEN SKILL Cara Membuat Video Cerita Viral (Serial Mini-Drama AI).md`,
`KNOWLEDGE.md`, dan `SKILL.md` (versi sebelum Bagian 11), ditambah pelajaran
terukur produksi "Jajar Legowo" 2026-12-09. [DIGANTI: presedensi
internal Bagian 12, 2026-12-18.] Presedensi yang berlaku adalah
presedensi global `AGENTS.md` Bagian 0; di dalam dokumen ini,
Bagian 12 mengatur konsistensi/sinkron audio-video Jalur A, Bagian
11 editing, Bagian 3 pipeline Jalur A — semuanya tunduk pada
matriks genre `AGENTS.md` Bagian 2.1 dan skill genre terpilih.

### 12.1 Satu sumber kebenaran: kunci verbatim, tidak pernah diparafrase
1. Sebelum scene 1, tulis di bible proyek enam string kunci yang akan
   disalin PERSIS sama ke setiap prompt, kata demi kata:
   - **STYLE LOCK**: teknik render tokoh + teknik render background +
     outline + proporsi + palet + negasi gaya lain. Contoh pola referensi:
     "flat 2D vector sticker characters, very thick black outlines, chibi
     proportions, oversized cream heads, minimalist line faces, flat color,
     over a low-poly toon cel-shaded background; never 3D-rendered
     characters, never photorealistic, never anime."
   - **CHARACTER LOCK per tokoh**: umur, bentuk kepala/rambut/hijab, wajah,
     kostum, warna dominan, posisi kiri/kanan. Umur tidak boleh disingkat
     (drift umur = kegagalan paling sering).
   - **ACCESSORY LOCK**: benda khas hanya pada pemiliknya.
   - **BACKGROUND LOCK**: lokasi, perspektif, palet, cahaya, elemen tetap.
   - **NEGATIVE LOCK**: no duplicates, no extra people, no text, no numbers,
     no logo, no watermark, plus gaya terlarang proyek itu.
   - **DIALOG+STATE LOCK**: baris dialog terkunci persis (lulus uji 5
     pintu) + state masuk/keluar klip (posisi, properti, luka,
     pengetahuan tokoh) dari manifest/bible; canon bible menang.
2. Parafrase kunci antar-scene DILARANG. Mengubah satu kata kunci di tengah
   proyek = membuat proyek baru. Perbaikan kunci hanya boleh sebelum scene 1
   lulus, atau saat retake dengan pencatatan di bible.
3. Character sheet adalah gerbang gaya: sheet wajib lulus QC gaya (teknik
   render, outline, proporsi, warna, aksesori) SEBELUM scene 1 digenerate.
   Sheet salah gaya → generate ulang sheet-nya, bukan memaksa scene.
   Kegagalan nyata 2026-12-09: referensi bergaya flat 2D chibi di atas
   background low-poly, tetapi produksi berjalan dengan gaya 3D semi-realistis
   karena style lock tidak diekstrak dari frame referensi. Itu kegagalan
   fatal gaya, bukan perbedaan selera.

### 12.2 Protokol ekstraksi gaya referensi (Jalur B, wajib)
Dari frame referensi, catat enam hal sebelum menulis prompt apa pun:
(1) render tokoh (2D/3D/clay/dll), (2) outline dan proporsi, (3) palet
tokoh dan background, (4) render background dan perspektif, (5) gaya teks
(subtitle kata-per-kata/frasa, posisi, warna, outline; kartu transisi),
(6) gerak kamera dan tingkat animasi (fluid vs pose ditahan + push-in).
Hasilnya ditulis sebagai STYLE LOCK 12.1 dan modul teks editing proyek.
Yang ditiru adalah gaya dan mekaniknya; dialog, teks persis, dan watermark
kreator referensi tidak disalin.

### 12.3 Konsistensi rantai snapshot
1. Scene 1 dari character sheet yang lulus 12.1; scene berikutnya
   resume dari referensi kontinuitas scene terakhir yang LULUS QC
   (`snapshot_id` bila tool mendukung, selain itu frame akhir +
   sheet). Tidak pernah merantai dari scene gagal; rantai tidak
   diparalelkan.
2. Setiap 4 scene, lakukan cek jangkar: bandingkan frame scene terakhir
   dengan character sheet (gaya, warna kostum, aksesori, umur/proporsi).
   Drift terdeteksi → scene berikutnya memakai prompt disederhanakan +
   kunci verbatim dipertegas di awal prompt; jangan melawan drift dengan
   prompt lebih panjang.
3. Retake = satu shot kontinu disederhanakan, tokoh utama tidak keluar
   frame, satu aksi kunci, kunci dipertegas. Bukan prompt sama diulang.
4. Catat segera per scene: file, durasi, resolusi, referensi
   kontinuitas, verdict QC. Kuota direncanakan sejak awal mengikuti
   cara hitung `AGENTS.md` Bagian 4 butir 3 (mis. 6 + 6 + rakit
   untuk 12 scene).

### 12.4 Prompt sinkron audio-video: satu tabel timeline per scene
Setiap scene ditulis dulu sebagai tabel, baru diterjemahkan jadi prompt:

| Waktu | Pemicu visual | Suara | Kamera |
|---|---|---|---|
| 0–2 dtk | aksi pembuka | ambien/SFX bernama | satu gerakan |
| 2–4 dtk | aksi naik | SFX pada pemicunya | lanjut |
| 4–6 dtk | pemicu dialog persis | dialog native per matriks genre (Jalur A ≤5 kata) | lanjut |
| 6–8 dtk | reaksi/aksi | ambien | lanjut |
| 8–10 dtk | jangkar scene berikut | ambien, berakhir mid-motion | lanjut |

Aturan sinkron yang tidak bisa ditawar:
1. **Dialog native per matriks genre** (`AGENTS.md` Bagian 2.1):
   Jalur A narasi satu baris maks 5 kata/scene; serial/micro-drama/
   tempur mengikuti angka genrenya dan uji 5 pintu. Hanya dari tokoh
   yang mulutnya terlihat, ditulis dengan frasa pemicu persis: "at the EXACT
   MOMENT <pemicu visual>, <tokoh> says in Indonesian: '<dialog>' — mouth
   opens exactly when the words start, no delay, while <gerakan>".
   Delay audio-aksi lahir di prompt dan tidak bisa diselamatkan di editing.
2. Dialog diucapkan SAMBIL bergerak (gerak kecil/napas cukup untuk
   face-to-face duduk); kata terlarang di prompt: still, steady,
   freeze, holds, reaction shot diam. "Mouth closed and still"
   untuk non-pembicara adalah frasa speaker-lock berlaku (19.3).
3. SFX ditulis menempel pada pemicu visualnya (tape snap, flashlight click,
   wind gust), satu SFX utama per beat, tidak menumpuk dialog.
4. Narasi TIDAK PERNAH ditulis di prompt video. Narasi adalah lapis editing
   (12.5). Prompt video hanya memuat dialog native + ambien/SFX.
5. Penutup prompt selalu: "Lip-sync locked, energetic pace, continuous
   sound, no pauses."
6. **Anatomi prompt final: 10 label [0]–[9]** (urutan tetap):
   [0 REFERENCE MECHANIC bila Jalur B] [1 STYLE LOCK verbatim]
   [2 CHARACTER LOCK verbatim + posisi] [3 ACCESSORY LOCK]
   [4 WORLD/FACT RULE] [5 ANTI-FREEZE] [6 TIMELINE tabel 12.4]
   [7 TEXT & COUNT LOCK] [8 CONTINUITY ANCHOR]
   [9 AUDIO LOCK: pemisahan suara scene ini — dialog siapa, SFX apa,
   ambien apa, dan larangan suara lain]. Sebutan 6/8/9 blok adalah
   sejarah [DIGANTI, 2026-12-18]. Renderer manifest wajib benar-benar
   merender field yang diklaim blok-blok ini; klaim tanpa render =
   checker merah untuk episode baru.

### 12.5 Arsitektur suara tiga lapis dan penempatan terukur
| Lapis | Sumber | Aturan |
|---|---|---|
| Dialog tokoh terlihat | Native di prompt video | Tidak pernah diganti/ditempel TTS |
| Narasi/suara hati | TTS satu suara konsisten satu serial | Hanya di celah bebas-dialog terukur |
| Ambien/musik/SFX | Trek asli video sebagai bed awal 0,70 | Ducking lembut terukur 2-6 dB + EQ pocket saat ucapan |

Prosedur wajib, urutan tidak boleh dibalik:
1. Rakit sementara scene lulus → transkrip dialog native dengan whisper
   word timestamps (bahasa proyek) → simpan segmen dialog (start, end, teks).
   Bila whisper tidak tersedia, peta RMS per 0,5 detik boleh dipakai sebagai
   cadangan dan WAJIB dilabeli estimasi di laporan QC.
2. Petakan sunyi `silencedetect=noise=-35dB:d=0.5` untuk menemukan celah.
3. Budget narasi ±1,5 kata per detik episode; tiap baris satu fungsi
   (hook/taruhan/punchline/reframing/CTA) dan tidak mendeskripsikan gambar
   yang sudah terlihat.
4. TTS per baris, ukur durasi tiap file. Baris lebih panjang dari jendelanya:
   pendekkan TEKS dulu; `atempo` maks 1,15×. Baris tanpa jendela bersih
   DIBUANG, bukan ditumpuk.
5. Penempatan: narasi mulai ≥0,3 detik setelah dialog sebelumnya berakhir
   dan selesai ≥0,5 detik sebelum dialog berikutnya. Punchline mendarat di
   scene pemiliknya; narasi boleh menjembatani cut.
6. Mix bed awal 0,70 + ducking lembut terukur 2-6 dB + EQ pocket saat ucapan (stem
   musik solo saat ucapan vs tepat sebelum ucapan) + narasi 1,0 +
   SFX beat di bawah kata; loudness target −14,0 LUFS rentang
   −16,0..−12,0, true peak ≤ −1,0 dBTP terukur di file final; ukur
   sunyi akhir dan laporkan angkanya. Vonis sunyi mengikuti tabel
   `AGENTS.md` Bagian 5.

### 12.6 Subtitle sinkron dua sumber kata
1. Teks subtitle mengikuti **audio terucap** [DIGANTI: teks naskah,
   2026-12-18]; naskah hanya membantu ejaan nama/angka yang terbukti
   terucap. Timing subtitle = timing whisper untuk dialog dan timing
   penempatan mix untuk narasi. Tidak pernah menebak timing subtitle.
   Negasi hilang/berubah, nama sasaran salah, atau kalimat kunci
   berubah makna = merah; salah dengar ASR yang dibantah dengar
   manusia + waveform = kuning tercatat.
2. Sistem dua warna: narator kuning, dialog cyan, CTA kuning besar; ATAU
   modul gaya referensi proyek (mis. kata-per-kata putih outline hitam di
   ±70% tinggi frame) bila Jalur B memintanya — pilih satu sistem per proyek
   dan kunci di bible.
3. Karaoke `\k` per kata dari word timestamps bila sistem dua warna dipakai.
4. Bunyi ambien/teriakan latar tanpa fungsi cerita tidak diberi subtitle.
5. Cek visual wajib: frame tengah tiap jenis subtitle (hook, dialog,
   punchline, kartu data, CTA) — terbaca, tidak meluber, tidak menutupi
   wajah secara fatal.

### 12.7 QC sinkron dan konsistensi (gerbang wajib)
Per scene: frame detik 1/3/5/7/9 + frame tepat pada pemicu dialog.
Periksa: gaya sama dengan character sheet, warna/aksesori tidak berpindah,
jumlah tokoh/benda persis, mulut terbuka pada kata pertama dialog, tidak ada
freeze >0,5 detik, tidak ada teks generator.
- **FATAL = merah** (retake/disederhanakan maks 2× lalu eskalasi,
  tidak dirantai): gaya render berubah, tokoh ganda/hilang,
  aksesori berpindah pemilik, aturan dunia/fakta dilanggar, dialog
  tidak sinkron dengan pemicu.
- **MAYOR = kuning, merah pada scene kunci**: warna kostum berubah
  sesaat, jumlah benda visual tidak persis (angka disampaikan
  narasi/kartu editing), wajah drift ringan.
Final: ffprobe durasi/resolusi/audio, sunyi terukur, loudness
terukur, frame subtitle dan kartu data, lalu kirim lewat kanal yang
disetujui pemilik + paket posting bila rilis. Kegagalan dilaporkan
dengan bukti terukur, bukan disembunyikan.

### 12.8 Checklist pra-generate (semua harus ya)
- [ ] Jalur ditentukan dan mekanik referensi ditulis (Jalur B).
- [ ] Enam string kunci 12.1 tertulis verbatim di bible.
- [ ] Character sheet lulus QC gaya.
- [ ] Tabel timeline 12.4 per scene selesai, dialog per matriks genre + uji 5 pintu.
- [ ] Rencana kuota (cara hitung AGENTS.md Bagian 4 butir 3) dan urutan rantai serial jelas.
- [ ] Budget narasi dan sistem subtitle dikunci; penempatan menunggu
      pengukuran dialog native, bukan tebakan.

### 12.9 Kepadatan audio anti-kosong Jalur A narasi/edukasi (pelajaran 2026-12-10)

**Ruang lingkup: hanya Jalur A narasi/edukasi.** Micro-drama nol
narator dan serial dialog-led mengikuti arsitektur dialog genrenya
(matriks `AGENTS.md` Gerbang mutlak + `contract/rules.yaml`); aturan tiga lapis di bawah tidak
diterapkan ke genre itu [DIGANTI: 12.9 semua genre, 2026-12-18].
Keluhan pemilik: masih banyak ruang tanpa dialog/narator, dan narator sempat
tidak terdengar karena teredam mixing (terukur -30 dB). Aturan:
1. Setiap scene 10 dtk wajib tiga lapis suara berurutan: narasi A
   0,2-3,9 dtk, dialog native 4,2-6,0 dtk pada pemicu visual, narasi B
   6,3-9,7 dtk. Jeda tanpa suara manusia maks ~0,4 dtk.
2. Baris narasi ditulis dan di-TTS SEBELUM generate, durasi tiap baris
   diukur dan wajib muat jendelanya (atempo maks 1,15x).
3. Mixing: narasi volume 2,2x, audio native di-duck ke 0,18 selama
   jendela narasi dengan volume automation; loudnorm dinamis satu-pass
   DILARANG karena meredam narasi.
4. QC wajib volumedetect tiap segmen narasi dan dialog (segmen =
   jendela ucapan terukur atau potongan 10 dtk). Mean −18,0..−13,0
   dB hijau; −20,0..−18,1 kuning; <−20,0 atau >−13,0 merah, mix
   ulang (tabel `AGENTS.md` Bagian 5).

## BAGIAN 13 — Pola Format Channel (adaptasi riset, 2026-12-11)

**Ruang lingkup:** pola format channel hasil adaptasi riset untuk
seri edukasi/explainer pemilik; bukan hukum umum semua genre dan
tidak mengalahkan matriks genre `AGENTS.md` Bagian 2.1. Klaim
performa katalog sumber tidak terverifikasi; yang diadopsi polanya.

Sumber pola: katalog plugin viralpromptly.com/plugins (11 plugin
format channel: map-shorts, stickman-studio, doodle-explainers,
vector-studio, what-if-studio, lifelore, history, war-atlas,
zombie-survival, gear-compared, depth-studio) dan contoh video
YouTube-nya yang dikunjungi 2026-12-11. Yang diadaptasi adalah
POLA FORMAT-nya, bukan isi/aset plugin berbayar itu. Prinsip
intinya: satu plugin = satu format channel yang dikunci, bukan
prompt serbaguna.

### 13.1 Bible format seri (wajib sebelum episode pertama)

Setiap seri punya satu bible format tertulis, dikunci verbatim
seperti kunci tokoh (§12.1), berisi:
1. **Premis satu kalimat** yang bisa diulang tiap episode
   (mis. "Bu Ratmi & Pak Sukri membongkar satu rahasia sawah").
2. **Tokoh/subjek tetap + gaya visual tetap** (kunci §12.1).
3. **Formula hook tetap** (§13.2) dan **formula judul tetap**
   (pola kalimat yang sama, variabelnya berganti).
4. **Struktur beat tetap** (§13.3) — jumlah dan urutan beat sama
   tiap episode; penonton mengenali format dalam 3 detik pertama.
5. **Ritual penutup tetap**: payoff + pertanyaan komentar (§13.5).
Format tidak diganti di tengah seri; format baru = seri baru.

### 13.2 Hook pertanyaan kontraintuitif

Pola contoh: "Satu nanas butuh bertahun-tahun tumbuh, kenapa
harganya murah?" / "Bagaimana kalau menggali menembus bumi?"
Aturan:
1. Hook = SATU pertanyaan yang jawabannya tidak intuitif, diajukan
   di 0–3 detik, dan WAJIB dijawab tuntas di video (hook menipu
   tetap dilarang, §6.3).
2. Judul = pertanyaan itu sendiri atau klaim kontraintuitifnya;
   cover 3–5 kata kapital tetap berlaku (§6.3).
3. Pertanyaan harus mengandung ketegangan angka/waktu/biaya
   (bertahun-tahun vs murah; 20.000 tahun menggali; 38 menit
   menembus bumi) — angka keras di hook, bukan hanya di tengah.

### 13.3 Eskalasi berjenjang (ladder), bukan daftar

Pola contoh stickman: Hari 1 → Minggu 1 → Tahun 1 → Tahun 6 →
Mantel → Inti bumi. Tiap bab menaikkan taruhan/skala/waktu.
Aturan adaptasi ke 12 scene / 2 menit:
1. Beat disusun sebagai tangga: tiap beat lebih ekstrem, lebih
   besar, lebih lama, atau lebih mahal dari beat sebelumnya.
   Beat yang datar/setara = gabung atau buang.
2. Penanda tangga diucapkan narator dan tampil sebagai kartu
   teks singkat ("Hari ke-1", "Tahun ke-6", "12 km di bawah") —
   penonton selalu tahu posisi tangga.
3. Puncak tangga = momen paling ekstrem ditaruh di ±75–85%
   durasi, sesudahnya jawaban/payoff dan twist terakhir (§6.1
   poin 4 tetap berlaku).
4. Untuk format "hidup sebagai" (lifelore): sudut pandang orang
   kedua ("Kamu lahir sebagai…"), bab bernomor mengikuti fase
   hidup; dipakai hanya bila tokohnya fiksi/milik sendiri, bukan
   tokoh berhak cipta pihak lain.

### 13.4 Blok sumber (kredibilitas terlihat)

Contoh doodle/infografis mencantumkan referensi di deskripsi.
Adaptasi wajib untuk Jalur D dan segmen penjelasan 6B:
1. Caption/deskripsi memuat daftar sumber nyata (studi, lembaga,
   catatan resmi) untuk setiap angka keras — melengkapi gerbang
   akurasi §6.2, bukan menggantikannya.
2. Label kepastian tetap: FAKTA vs TEORI (§6.2 poin 2).
3. Bila sumber tidak bisa ditunjuk, klaim dibuang sebelum naskah.

### 13.5 CTA tugas komentar (comment homework)

Contoh stickman menutup dengan tugas spesifik: "Cari titik
berlawanan bumi dari rumahmu, tulis di komentar: daratan atau
berenang?" Aturan:
1. Penutup memberi SATU tugas/pertanyaan spesifik yang hanya bisa
   dijawab sesudah menonton, dengan dua pilihan jawaban yang
   mudah dipilih (A atau B).
2. Pertanyaan generik ("gimana menurut kalian?") dilarang.
3. Jawaban penonton dipanen jadi topik episode berikutnya
   (melengkapi komentar pin §6.3).

### 13.6 Peta format ke seri pemilik (contoh, bukan hukum umum)

- **stickman/doodle/vector explainer** → seri edukasi Bu Ratmi &
  Pak Sukri (Jalur A × D, §6B): bible format §13.1 + hook
  pertanyaan §13.2 + tangga §13.3.
- **what-if** → episode hipotetis sawah ("Bagaimana kalau sawah
  tidak pernah dikeringkan?"), tangga konsekuensi berjenjang.
- **map/history** → episode peta/wilayah (pan peta terus bergerak,
  §6.3), angka keras wilayah.
- **lifelore orang kedua** → hanya tokoh fiksi ciptaan sendiri.
- Format di luar peta ini (war, zombie, gear) tidak diadaptasi
  kecuali pemilik memerintahkan seri baru.

### 13.7 QC tambahan Bagian 13

1. Bible format seri ada dan episode ini mengikuti formula hook,
   judul, beat, dan ritual penutupnya verbatim.
2. Tangga eskalasi terbaca: tiap beat terukur lebih ekstrem dari
   sebelumnya; penanda tangga tampil di kartu teks.
3. Blok sumber ada di caption; tiap angka keras tertunjuk
   sumbernya.
4. CTA penutup spesifik dua pilihan, bukan generik.

## BAGIAN 14 — Katalog Engine Format (contoh engine pemilik, adaptasi riset 2026-12-11)

**Ruang lingkup:** contoh engine seri edukasi/sawah pemilik, bukan
hukum umum; jangan menerapkan engine sawah ke proyek genre lain.
Klaim performa katalog tidak terverifikasi.

Sumber: bedah per bab katalog viralpromptly.com/plugins + contoh
YouTube tiap channel (2–3 video/channel, chapter dan deskripsi
nyata). Bagian 13 adalah pola umumnya; Bagian 14 adalah mesinnya.
Peringatan bukti: isi ZIP plugin berbayar tidak diaudit; yang
diadaptasi adalah pola format teramati dari output channel, bukan
isi plugin. Klaim katalog "every video made with" tidak
terverifikasi (channel terbesar di daftar adalah mesin industri
15 tahun; angka katalog ada yang salah label) — curi polanya,
bukan janjinya.

### 14.0 Hukum engine (mengapa mereka jauh)

1. **Satu variabel per episode.** Variabel = satu dari: tokoh/
   subjek, format, lokasi, formula judul, struktur beat — yang lain
   dikunci bible format. Contoh teramati: Depth Theory hanya
   mengganti hewan; HIKKA hanya mengganti dua nama pihak; Quanta
   hanya mengganti pertanyaan. Episode yang mengubah ≥2 variabel
   terkunci = format baru, wajib bible format + pilot ulang bila
   arsitektur material berubah.
2. **Judul adalah templat, bukan karya.** Penyimpangan templat
   terukur menjatuhkan performa (Depth: varian menyimpang
   0,4×/0,1× median views). Judul sama yang dikenali mengalahkan
   judul bagus yang asing. Tiap engine punya SATU formula judul
   terkunci; variabelnya saja yang berganti.
3. **Tangga punya nama dan nomor.** Danger #1–3, kategori verdict
   + skor berjalan, Day 1 → Year 9.800, masalah → uang → moral.
   Penonton selalu tahu posisi dan sisa perjalanan.
4. **Ritual penutup bisa dibandingkan antar-episode:** skor
   rating, neraca akhir, pertanyaan moral dua pilihan, tugas
   komentar. Bukan CTA generik.
5. **Kejujuran adalah fitur format.** HIKKA mengakui item tanpa
   foto terverifikasi dan skor akhir yang menipu; Quanta
   mencantumkan referensi per klaim; Battle Lens memberi rentang
   angka dan label rekonstruksi. Angka keras dipercaya karena
   batasnya diakui.
6. **Kesederhanaan visual = kecepatan.** Stickman/doodle tidak
   drift. Tokoh chibi detail kita adalah identitas sekaligus
   biaya: ritme harian mereka tidak ditiru, penguncian formatnya
   yang ditiru.
7. **Aset terkunci sekali bangun pakai ulang.** Plugin terbesar
   (map-shorts 28,8 MB, zombie 5,2 MB) membawa aset/template,
   bukan prompt. Padanan kita: paket aset per engine (character
   sheet, kartu penanda, peta sawah, kartu skor) disimpan sebagai
   reference pack engine, bukan tercecer per proyek.
8. **Pengemasan engine:** satu format = satu engine bernama +
   berversi (mis. "Sawah Duel Engine v1"), ditempeli episode
   contoh nyata + angka performanya. Versi naik hanya karena
   pelajaran QC terukur, dengan changelog — bukan v1.0 abadi.

### 14.1 Engine A — Paradoks Sawah (dari Quanta/doodle)

- Premis: pertanyaan kekanak-kanakan yang jawabannya mengubah
  cara melihat makanan/sawah sehari-hari.
- Judul terkunci: `Kalau [X butuh waktu/biaya besar], Kenapa
  [hasilnya murah/biasa]?` Contoh: "Kalau Padi Butuh 4 Bulan,
  Kenapa Beras Lebih Murah dari Kopi?"
- Hook: paradoks satu napas + jangkar sejarah aneh (nanas pernah
  disewa untuk pamer di 1700-an).
- Tangga: Bu Ratmi & Pak Sukri MENCOBA SENDIRI → nabrak masalah
  produsen satu-satu → solusi → **ikuti uangnya** (siapa dapat
  berapa) → biaya tersembunyi → pertanyaan moral dua pilihan.
- Penutup: pertanyaan moral membelah komentar ("Murah karena
  efisien, atau karena petaninya yang menanggung?").
- Referensi per klaim di caption (§13.4 diperketat: per angka,
  bukan per video).

### 14.2 Engine B — Duel Skor (dari HIKKA/gear-compared)

- Premis: dua pihak dibandingkan item demi item dengan skor
  jujur; tidak ada yang bertarung. Bu Ratmi memegang satu pihak,
  Pak Sukri pihak lain — konflik tokoh = skor.
- Judul terkunci: `[A] vs [B]: Dibandingkan Item demi Item`.
  Contoh: "Pupuk Kimia vs Pupuk Kandang", "Semprot vs Refugia",
  "Tanam Pindah vs Tabela".
- Hook: tiga fakta kontraintuitif + janji format ("tiap item ada
  vonisnya, skor dijaga sampai akhir").
- Tangga: 5–6 kategori TETAP urutan tetap (biaya, hasil, tenaga,
  tanah, hama, risiko); tiap kategori satu verdict + skor
  berjalan tampil di layar. Ketegangan = selisih poin.
- Penutup: **Neraca Akhir** — rekap skor + pengakuan jujur bila
  skor menipu + pertanyaan pilihan ke komentar.
- Aturan kejujuran wajib: yang hanya dilaporkan dikatakan
  "dilaporkan"; angka perkiraan dilabeli perkiraan.

### 14.3 Engine C — Jangan Remehkan (dari Depth Theory)

- Premis: makhluk sawah yang dikira dikenal, dibingkai ulang
  sebagai yang membuatmu tak berdaya.
- Judul terkunci: `Kenapa Kamu Nggak Akan Mau Ketemu [makhluk]`
  / `Jangan Pernah Remehkan [makhluk]`. Contoh: wereng, tikus
  sawah, keong mas, belalang.
- Hook: kemampuan paling menakutkan dulu, taksonomi belakangan;
  tiga klaim keras berurutan.
- Tangga: profil → **Bahaya #1/#2/#3 bernomor makin personal** →
  kisah nyata → sisi lembut/manfaatnya → twist "monster
  sebenarnya" (cara kita memperlakukannya) → **Rating Bahaya
  resmi /10** yang bisa dibandingkan antar-episode.
- Visual: penanda skala wajib (makhluk vs rumpun/tangan manusia).

### 14.4 Engine D — Tangga Waktu Logaritmik (dari W.I.S.E/stickman)

- Judul terkunci: `Bagaimana Kalau [skenario ekstrem sawah]?`
- Tangga waktu melompat logaritmik dengan nama bab eksplisit:
  Hari 1 → Minggu 1 → Musim 1 → 10 Musim; diselingi JANGKAR
  FAKTA NYATA di tengah tangga (studi/rekor nyata), twist di
  akhir, tugas komentar dua pilihan (§13.5).
- Contoh: "Bagaimana Kalau Sawah Tidak Pernah Dikeringkan?"

### 14.5 Engine E — Angka Tak Terlihat (dari ConChaser/what-if)

- Premis: satu angka tak terlihat dibuat melayang di atas subjek.
- Judul terkunci: `Bagaimana Kalau [X] Kelihatan Angkanya?`
  Contoh: "Bagaimana Kalau Kesuburan Sawah Kelihatan Angkanya?"
- Hook: angka diri yang memalukan vs angka pihak lain yang
  menyakitkan, di detik pertama.
- Tangga penyalahgunaan: dapat alat lihat → pakai untuk pamer →
  salah baca → yang diremehkan ternyata kunci → alat dicabut.
- Angka melayang besar = subtitle sekaligus konflik, terbaca
  tanpa suara. Yang fiksi adalah ALAT LIHATNYA, bukan datanya:
  angka pertanian tetap bersumber (§6.2).

### 14.6 Engine F — Kalender Bertahan (dari Beanie/zombie)

- Premis: satu musim diceritakan hari bernomor sekali jalan;
  tiap lompatan hari satu masalah + satu fakta bersumber.
- Judul dua potong fakta→konsekuensi: "41 Petak Disemprot. Satu
  yang Panen." / penanda hari di kartu ("HARI KE-30").
- Hook: situasi + jam/tanggal persis + hitungan bertahan
  ("satu drum air = enam hari").
- **Kartu skor antar-scene**: air tersisa, pupuk tersisa, hama
  terhitung — aritmetika sumber daya yang menjaga skor.
- Recap aturan 3 detik untuk penonton baru di episode serial.
- TIDAK ditiru: stills ditahan + narasi (kita video generate
  bergerak) dan cliffhanger tanpa payoff — tiap video tuntas.

### 14.7 Engine G — Anomali Peta Sawah (dari GeoGlobeTales/map)

- Premis: satu anomali peta/perbatasan dijawab tuntas.
- Judul terkunci: `Kenapa [anomali wilayah]?` / `[X] vs [Y]`.
  Contoh: "Kenapa Sawah Ini Nggak Pernah Kering?"
- Tangga 4–5 bab sebab → eskalasi → titik balik → resolusi;
  hook langsung pertanyaan inti, tanpa intro.
- Visual: peta sawah/desa sebagai panggung — zoom Indonesia →
  Jawa → satu petak, highlight petak, panah irigasi, kartu
  angka; tokoh jadi penunjuk di atas peta.
- Wajib bangun **paket aset peta sawah** sekali (petak, irigasi,
  batas musim) sebagai reference pack engine (§14.0 poin 7).

### 14.8 Engine H — Lahir Sebagai (dari Born in Lore/lifelore)

- Premis orang kedua: "Bagaimana kalau kamu lahir sebagai
  [subjek pertanian/tokoh ciptaan sendiri]?"
- Prologue negasi ikon terkunci: "Kamu cuma sebutir gabah.
  Nggak ada daun. Nggak ada akar. Bahkan belum ada nama."
- Bab fase hidup bernomor (semai → anakan → malai → panen →
  jadi nasi), eskalasi = akumulasi ujian/kehilangan, penutup
  reflektif "Masih mau jadi benih?" + "lahir sebagai apa
  berikutnya?".
- LARANGAN: tokoh game/franchise berhak cipta. Hanya subjek
  pertanian, tokoh ciptaan sendiri, atau domain publik.

### 14.9 Engine pendukung (pola lepas, bukan engine penuh)

- **Satu aturan benang merah** (Battle Lens): prinsip dinyatakan
  di awal, dibuktikan ulang di akhir ("Aturannya terbukti: yang
  menang bukan yang paling banyak menyemprot"); zoom menyempit
  kabupaten → desa → petak → satu rumpun; angka berentang.
- **Cold open skala + daftar kilat** (Ziro): pertanyaan skala +
  kilasan seluruh isi dalam 3 detik; CTA titik balik pilihan
  ganda. Peringatan Ziro: mekanisasi tanpa QC = views kecil.
- **Rantai kausal** (Infographics): dulu → mekanisme → sekarang
  di sawah kita → akibat ke kantong petani; kartu data besar;
  panen topik dari komentar. Tanpa nada doom, tanpa angka
  judul-vs-isi yang tidak konsisten.

### 14.10 Cara memilih & QC engine

1. Pilih engine berdasarkan TUJUAN episode: penarik penonton
   baru (E, G, C — pertanyaan pemicu argumen) vs penahan
   penonton lama (B, F, H — skor/serial yang diikuti).
2. Satu episode = satu engine = satu variabel. Mencampur dua
   engine = format tidak dikenali.
3. QC tambahan: judul mengikuti templat engine verbatim; tangga
   bernama/bernomor tampil; ritual penutup engine ada; skor/
   rating konsisten dengan episode engine yang sama sebelumnya;
   pengakuan kejujuran (dilaporkan/perkiraan/skor menipu) ada
   bila relevan; reference pack engine dipakai, bukan dibuat
   ulang.

## BAGIAN 15 — Engine Micro-Drama Serial (adaptasi riset, 2026-12-12)

**Ruang lingkup:** micro-drama umum 6 klip × 10 dtk dialog-led nol
narator. Skill `micro-drama-sinematik` + `narasi-micro-drama`
menang atas bagian ini untuk isi micro-drama; 2×30 hanya pilihan
eksplisit pemilik, bukan format baku [DIGANTI, 2026-12-18].

Sumber: video tutorial Nalarka "The Lazy Way to Make an AI Short
Drama Channel" (19:19, ditonton & dibedah 2026-12-12; konten
bersponsor Higgsfield, klaim biaya/pasar dari narator TIDAK
terverifikasi). Yang diadaptasi adalah POLA KERJA-nya, dipetakan
ke tools kita: `media.generate_image` (character sheet, varian
wajah, lokasi, properti), `media.generate_video` (klip ±10 dtk
dialog native, maks 6 sukses/pesan), TTS narasi, ffmpeg
(rakit/subtitle/QC). Kita TIDAK memakai Higgsfield/Claude MCP;
langkah otomatis mereka menjadi langkah manual terstruktur kita.

### 15.1 Pola kerja teramati (urutan tidak boleh dibalik)

1. **Riset pola, bukan menyalin cerita**: analisis hook/plot/
   pacing drama yang sedang tren → tulis naskah ORISINAL dari
   polanya. Varian manual: tawarkan 5 konsep, pemilik memilih
   satu dengan nomor.
2. **Bible seri sebelum naskah**: outline 3–4 episode berisi
   tujuan protagonis, daftar pemeran (umur + peran), beat tiap
   episode dengan contoh dialog tertanam, dan PROPERTI PETUNJUK
   berulang (mis. uang arisan, karet gelang merah sebagai
   penanda visual). Pemilik menyetujui outline sebelum lanjut.
3. **Format naskah episode**: header spesifikasi dulu (vertikal
   9:16, ±60 dtk/episode, SATU lokasi, gaya sinematik Indonesia,
   dialog Bahasa Indonesia, TANPA establishing shot, episode
   dibuka di tengah konflik), lalu blok tokoh mengunci umur,
   peran, pakaian dan properti persis; tokoh bisu ditandai
   eksplisit "tidak bicara".
4. **Formula cerita**: episode ±1 menit, plot twist nyaris tiap
   adegan, hook merebut perhatian di 2 detik pertama,
   cliffhanger di akhir menarik ke episode berikut.
5. **Ekstraksi aset dari naskah**: pemeran, lokasi, properti
   didaftar dari naskah (mereka otomatis; kita manual dari
   bible). Tiap tokoh digenerate BEBERAPA VARIAN WAJAH, pemilik
   memilih satu, lalu character sheet mengunci konsistensi
   termasuk pakaian.
6. **Klip per episode**: episode dipecah 2–3 klip (mereka);
   padanan kita 6 klip × 10 dtk = 60 dtk sesuai kuota. Generate
   SEMUA episode dulu, tinjau, perbaiki shot buruk, baru
   finalisasi — jangan poles episode 1 sebelum episode lain ada.
7. **Dialog native di dalam klip** (lip-sync dari model video),
   bukan TTS tempel untuk dialog yang mulutnya terlihat —
   sama dengan arsitektur suara kita (§3.8, §12.5).
8. **Subtitle bakar + musik bed** di perakitan akhir; subtitle
   tidak boleh bolong antar-episode (demo mereka tidak konsisten
   — jangan tiru).
9. **Otomasi berlapis**: skill/prompt pemandu menjalankan tanya-
   jawab terstruktur (sumber ide → konsep → jumlah episode →
   persetujuan outline → durasi → gaya → naskah penuh →
   generate). Padanan kita: Bagian 15 ini + bible proyek.

### 15.2 Pemetaan ke tools kita (jujur soal beda)

| Langkah mereka | Padanan kita | Beda/kekurangan |
|---|---|---|
| Analyze script otomatis (pemeran/lokasi/properti) | Ekstraksi manual dari bible+naskah oleh agent | Lebih lambat, tapi terkontrol |
   6–8 varian wajah, pilih satu | generator gambar beberapa varian, pemilik memilih | Gambar tidak menghitung kuota video |
| Character sheet pengunci | Character sheet stilisasi + kunci verbatim (§12.1) | Sudah jadi standar kita |
   2–3 klip/episode, resolusi rendah dulu, upscale | 6 klip × 10 dtk rantai referensi kontinuitas (§2.2); QC frame sebelum rakit | Tidak ada tahap 480p/upscale; retake menghitung kuota |
| Dialog Indonesia native + lip-sync | Dialog native micro-drama maks 2 baris 6–9 kata/klip, nol narator (15.4) | [DIGANTI: maks 5 kata + narasi padat untuk micro-drama, 2026-12-18] |
| Export episode platform | ffmpeg concat re-encode + subtitle ASS + mix (§3.7–3.9) | Manual, tapi QC terukur kita lebih ketat |
| MCP + skill autopilot | Skill ini + subagent produksi | Tidak ada autopilot penuh; persetujuan outline tetap di pemilik |

### 15.3 Aturan engine micro-drama kita

1. Satu seri = satu lokasi utama + pemeran tetap berpakaian
   terkunci + satu properti petunjuk berulang yang terbaca di
   frame kecil.
2. Tiap episode dibuka di tengah konflik (detik pertama sudah
   ada pemicu), twist minimal satu per episode, ditutup
   cliffhanger yang ditagih episode berikut — bukan tamat.
3. Outline 3–4 episode disetujui pemilik SEBELUM generate
   pertama; konsep dipilih dari 5 tawaran bila pemilik belum
   menentukan cerita.
4. Varian wajah dipilih pemilik; sesudah dipilih, wajah/pakaian
   tidak diganti di tengah seri (§14.0 hukum satu variabel).
5. Produksi per batch episode mengikuti kuota cara hitung
   `AGENTS.md` Bagian 4 butir 3 (6 klip 10 dtk = 1 episode 60 dtk
   per instruksi); jangan menjanjikan maraton dalam satu
   instruksi.
6. Gaya visual dipilih di awal dan dikunci: fotorealistik
   sinematik Indonesia ATAU flat 2D chibi seri edukasi — tidak
   dicampur dalam satu seri.
7. QC Bagian 3.6 + 12.7 + 14.10 tetap berlaku penuh; kecepatan
   pola mereka tidak mengorbankan gerbang QC kita.

### 15.4 Bottleneck terverifikasi & revisi v2 (2026-12-12)

Diagnosis Episode 1 "Warung Terakhir Ibu" v1 melawan contoh
drama referensi (pemilik menonton berulang, dinilai kalah jauh):
bottleneck UTAMA bukan visual — frame fotorealistiknya lulus —
melainkan **arsitektur suara dan akting**:

1. **Narator mendominasi, drama tidak dimainkan.** v1 memakai
   struktur edukasi narasi→dialog 5 kata→narasi; narator
   menceritakan apa yang sudah terlihat ("Bu Lastri membuka
   buku utang lamanya") — melanggar aturan sendiri (§3.8) dan
   membunuh akting. Contoh referensi: dialog penuh antar-tokoh,
   tanpa narator; cerita bergerak lewat ucapan dan reaksi.
2. **Dialog terlalu pendek untuk konflik.** Satu baris 3–5 kata
   per 10 detik tidak bisa membangun tuduhan, bantahan, dan
   luka. Referensi: pertukaran dialog dua arah tiap adegan.
3. **Tidak ada reaction shot.** Kamera medium statis, tokoh
   berpose; referensi memotong ke close-up reaksi sesudah
   kalimat kunci.
4. **Subtitle fragmen huruf kecil** terbaca seperti caption
   edukasi, bukan subtitle drama; kalimat utuh lebih sinematik.
5. **Tanpa skor musik emosional** dan cliffhanger dibocorkan
   narator ("Oleh siapa? Episode dua") alih-alih berhenti di
   wajah tokoh.

Revisi wajib micro-drama v2 (menggantikan §15.3 poin dialog):
- **Dialog-led, nol narator.** Tiap klip 10 dtk berisi DUA
  baris dialog bertukar (6–9 kata/baris) + reaksi wajah di
  antara/sesudahnya. Narasi TTS hanya bila benar-benar perlu
  jembatan waktu, maks 1 baris/episode.
- **Satu kalimat kunci per klip** yang mengubah hubungan tokoh
  (tuduhan, pengakuan, penolakan), diucapkan sambil bergerak,
  diikuti close-up reaksi 1–2 dtk.
- Kamera: push-in lambat / handheld halus, medium close-up
  dominan, eyeline antar-tokoh konsisten; establishing tetap
  dilarang.
- Subtitle kalimat utuh, huruf kapital awal, di zona aman
  bawah, warna putih outline hitam (dialog saja).
- Skor musik emosional pelan di bawah dialog (ducking),
  naik di cliffhanger, potong mendadak di frame terakhir.
- Cliffhanger berhenti di wajah/reaksi, tanpa narator dan
  tanpa kartu yang menjelaskan; kartu hanya judul episode
  berikut bila perlu.
- QC tambahan: transkrip dialog native dicek kata-per-kata;
  negasi hilang/nama sasaran salah/kalimat kunci berubah makna =
  merah; salah dengar ASR yang dibantah dengar manusia + waveform =
  kuning tercatat.

---

## BAGIAN 16 — Realisme, Profesionalisme Adegan & Smoothness (2026-12-17, atas perintah pemilik)

Tujuan: setiap adegan terlihat seperti hasil syuting profesional —
realistik, gerak mulus, tanpa artefak AI yang mengganggu.
**Ruang lingkup dan presedensi:** Bagian 16 tunduk pada matriks
genre `AGENTS.md` Bagian 2.1 untuk depth of field, establishing,
skala shot, dan gerak kamera [DIGANTI: Bagian 16 menang atas genre,
2026-12-18] — serial deep focus, micro-drama tanpa establishing
pembuka, dan tempur locked wide tidak ditimpa aturan realisme
umum. Gaya flat 2D seri edukasi dikecualikan dari realisme
fotorealistik (style lock proyek yang menentukan). Proyek
`realism_mode: fotorealistik` mengikuti `realisme-sinematik` sebagai
aturan realisme utuhnya (keyframe-first, larangan text-to-video klip
tokoh, dialog voiceover finishing, QC terlihat-AI); Bagian 16 ini
standar umum pendukungnya dan tidak mengizinkan jalan pintas melewati
gerbang keyframe itu. Pembuatan character/scene still, storyboard
panel, dan keyframe final mengikuti `still-keyframe-storyboard`
(keputusan shot, skala terukur, audit foreground). "Smooth/
profesional" bukan vonis; vonis dari daftar periksa 16.5/16.6.

### 16.1 Kunci realisme (wajib di prompt fotorealistik/sinematik)
Tambahkan verbatim ke STYLE LOCK proyek fotorealistik:
"photorealistic cinematic footage shot on a real camera, natural
skin texture with visible pores, realistic hair strands, physically
correct lighting and shadows, natural color science, shallow depth
of field with smooth bokeh, subtle film grain, no plastic skin,
no airbrushed look, no CGI render look, no cartoon, no anime".
- **Kulit & wajah:** pori dan tekstur alami, kilau minyak wajar di
  zona-T, mata dengan catchlight dan kelembapan, gigi tidak
  menyatu, bibir bergerak sesuai fonem dialog.
- **Tangan & jari:** jumlah jari persis, sendi menekuk wajar,
  kuku konsisten; adegan tangan dekat kamera = risiko fatal,
  sederhanakan staging-nya (tangan memegang benda besar, bukan
  gestur jari rumit).
- **Fisika:** gravitasi, inersia, dan kontak benda konsisten —
  cairan mengalir ke bawah, kain jatuh mengikuti badan, benda
  yang diletakkan tidak melayang/tembus permukaan, bayangan
  kontak (contact shadow) selalu ada.
- **Cahaya:** satu sumber cahaya utama yang jelas arahnya,
  white balance konsisten antar-scene, tidak ada cahaya dari
  arah berlawanan tanpa sumber terlihat.
- **Lensa:** sebutkan karakter lensa di prompt (mis. "35mm lens,
  f/2.8 look" untuk medium, "85mm portrait compression" untuk
  close-up); distorsi wajah di tepi frame = gagal.

### 16.2 Smoothness gerak (anti patah-patah)
1. **Satu gerakan kamera per scene**, ditulis eksplisit dengan
   arah dan kecepatan: "slow smooth dolly push-in", "gentle
   handheld with micro-movement", "smooth orbit 30 degrees".
   Dilarang: kamera diam total >2 dtk, pan mendadak, zoom
   digital kasar, guncangan acak.
2. **Easing alami:** gerakan mulai dan berhenti perlahan
   (ease-in-out), tidak pernah berhenti mendadak di tengah
   scene; scene berakhir di tengah gerakan (mid-motion) agar
   cut terasa mengalir.
3. **Gerak tokoh kontinu:** tidak ada pose membeku >0,5 dtk,
   tidak ada teleportasi posisi antar-beat; perpindahan posisi
   selalu terlihat jalannya (langkah, putaran badan).
4. **Frame rate & shutter:** render final 24 fps (sinematik)
   atau 30 fps (iklan/vertikal) konsisten satu proyek; jangan
   mencampur fps antar-segmen tanpa konversi. Motion blur wajar
   dipertahankan — jangan menajamkan sampai gerak terasa patah.
5. **Transisi antar-scene:** default hard cut/match cut pada
   gerakan/arah yang sama, J-cut/L-cut audio mengikuti matriks
   genre (suara scene berikut masuk 0,3–0,5 dtk lebih awal bila
   dipakai). Xfade 0,25–0,4 dtk hanya untuk lompatan waktu/lokasi
   yang disengaja, bukan sambungan aksi kontinu [DIGANTI: xfade
   bila match cut tidak mungkin, 2026-12-18].
6. **Speed ramp halus:** perubahan kecepatan (slow-motion ke
   normal) memakai kurva bertahap, bukan lompatan; slow-motion
   hanya dari klip yang geraknya cukup padat agar tidak patah.
7. **Stabilisasi editing:** goyangan klip AI yang tidak disengaja
   distabilkan (vidstab/ffmpeg) sebelum overlay; punch-in zoom
   editing memakai kurva ease, maks 1,15× per punch-in agar
   tidak pecah.
8. **Interpolasi frame** (minterpolate) hanya untuk menyelamatkan
   klip kunci yang patah, dengan QC artefak sesudahnya; bukan
   pengganti prompt gerak yang benar.

### 16.3 Profesionalisme adegan (staging & komposisi)
- **Blocking bermotivasi:** setiap perpindahan tokoh punya sebab
  terlihat (mengambil benda, mendekati lawan bicara); tidak ada
  tokoh berdiri menghadap kamera tanpa alasan.
- **Eyeline & axis 180°:** arah pandang antar-tokoh konsisten,
  kamera tidak melompati sumbu tanpa shot penyeberang; posisi
  kiri/kanan tokoh dikunci per proyek (Bagian 11).
- **Kedalaman frame:** foreground–midground–background terisi
  (benda dekat kamera buram, tokoh, latar hidup); latar tidak
  pernah kosong datar pada shot sinematik.
- **Rule of thirds & headroom:** mata tokoh di sepertiga atas,
  ruang pandang searah tatapan; close-up reaksi sesudah kalimat
  kunci wajib ada pada drama/iklan emosional.
- **Kontinuitas properti & kostum:** benda di tangan, level
  cairan, posisi pintu/jendela, dan kostum sama persis antar-
  scene berurutan; cek di frame pertama scene berikut.
- **Warna satu resep:** LUT/grade yang sama untuk semua scene
  (kontras, saturasi, white balance, grain), kulit tidak
  berubah rona antar-scene.

### 16.4 Suara profesional
- Dialog/narasi di atas musik dengan ducking terukur (gerbang
  audio narasi tetap berlaku); ambience ruangan konsisten
  antar-cut (room tone tidak putus mendadak).
- SFX menempel pada pemicu visualnya (Bagian 12.4), level di
  bawah dialog; whoosh hanya pada transisi yang memang bergerak.
- Loudness akhir target −14,0 LUFS, rentang −16,0..−12,0 LUFS,
  true peak ≤ −1,0 dBTP terukur di file final, tanpa sunyi tak
  disengaja ≥0,5 dtk (jeda terencana tertulis dikecualikan).

### 16.5 QC realisme & smoothness (gerbang wajib tambahan)
Per scene, selain frame 1/3/5/7/9, periksa:
- [ ] Kulit/wajah/tangan tanpa artefak (jari, gigi, mata, telinga)
- [ ] Fisika & kontak benda benar, bayangan kontak ada
- [ ] Arah cahaya & white balance sama dengan scene tetangga
- [ ] Gerak kamera satu arah, mulus, tanpa lompatan frame
- [ ] Tidak ada freeze/teleportasi tokoh, akhir mid-motion
- [ ] Eyeline, axis, blocking kiri/kanan konsisten
- [ ] Kontinuitas properti/kostum dari scene sebelumnya
- [ ] Transisi ke scene berikut match/J-cut/L-cut, bukan patah
Keputusan: artefak wajah/tangan di shot kunci, fisika rusak,
atau gerak patah yang terlihat = FATAL/merah (retake
disederhanakan maks 2× lalu eskalasi); artefak latar kecil yang
tidak terbaca = MAYOR/kuning tercatat. Jangan mengklaim
"realistik/smooth" di laporan tanpa menyebut hasil cek daftar ini
per scene kunci.

### 16.6 Standar film mahal (klarifikasi pemilik 2026-12-17)
"Profesional" yang dimaksud pemilik = kelas film berbiaya besar,
bukan sekadar rapi. Produksi sinematik/iklan dirancang dengan
teknik di bawah, tunduk matriks genre untuk DOF/establishing/skala/
kamera. **Sebutan "film mahal" hanya boleh dipakai bila 7/7 butir
inti terbukti per scene kunci dengan still/angka:** (1) production
design berdandan penuh, (2) palet 2–3 warna terkunci, (3) motivated
lighting, (4) coverage establishing/medium/close-up/insert/reaction
sesuai genre, (5) satu gerak kamera bermotivasi per scene,
(6) grade + grain satu resep, (7) sound design berlapis dengan
ducking terukur. Selain itu tulis teknik spesifiknya tanpa label
"film mahal".
- **Production design:** lokasi/set berdandan penuh (properti,
  tekstur dinding, signage masuk akal), palet warna terkunci
  2–3 warna dominan per proyek, kostum berlapis dan bertekstur
  (bukan kaos polos generik), tidak ada ruang kosong steril.
- **Motivated lighting:** cahaya selalu punya sumber masuk akal
  di dunia adegan (jendela, lampu meja, neon, matahari sore),
  kontras sinematik dengan bayangan lembut, rim light memisah
  tokoh dari latar, practical light terlihat di frame.
- **Bahasa lensa & shot list:** tiap scene direncanakan sebagai
  coverage film — establishing megah (drone/crane bila relevan),
  medium, close-up, insert detail properti, reaction shot;
  variasi ukuran shot antar-scene, tidak semua medium statis.
- **Gerak kamera mahal:** dolly/track/orbit/crane yang mulus
  dan bermotivasi mengikuti emosi adegan, parallax foreground
  bergerak, bukan zoom digital; kamera "menemukan" subjek,
  bukan sekadar merekamnya.
- **Akting & emosi:** ekspresi mikro, jeda napas, tatapan yang
  berubah sebelum dialog; tokoh tidak berpose ke kamera.
- **VFX tak terlihat:** efek menyatu dengan cahaya, bayangan,
  dan grain adegan; tidak ada glow/tempelan yang terbaca
  sebagai filter.
- **Color grade film:** look satu resep (mis. teal-orange
  terkendali, atau hangat nostalgik) konsisten, highlight
  tidak clipping, hitam tidak crushed, grain halus menyatukan
  klip AI dan motion graphics.
- **Sound design film:** ambience berlapis, foley detail
  (langkah, kain, benda), skor musik mengikuti emosi dengan
  ducking, sting hanya di momen kunci, keheningan dipakai
  sebagai alat dramatik yang disengaja.
- **Pacing & ritme edit:** beat baru tiap 2–4 detik pada iklan,
  napas dramatik pada drama; tidak ada detik yang terasa
  "menunggu", tidak ada potongan tanpa sebab.
- **Judul/typografi premium:** font, kerning, dan animasi teks
  sekelas trailer film; teks tidak pernah menutupi wajah dan
  tidak pernah terlihat seperti template gratis.
QC tambahan film mahal: per scene kunci, buktikan 7/7 butir inti
di atas dengan still/angka; frame yang tidak bisa jadi still
promosi film = perbaiki komposisi/cahaya/set sebelum lanjut, jangan
menambal dengan overlay. Laporan menyebut teknik yang benar-benar
diterapkan, tanpa mengklaim setara film berbiaya besar sebelum
pemilik menilainya.

---

## BAGIAN 17 — Tim Multi-Ahli: Sutradara & Semua Fase (2026-12-17, perintah pemilik)

Agent koordinator bekerja sebagai tim film lengkap sejak fase
paling awal — bukan hanya editor/prompting. Pada setiap produksi,
peran-peran berikut dijalankan berurutan (oleh satu agent berganti
topi, atau worker paralel untuk jalur independen; rantai klip
serial tetap serial), masing-masing dengan keluaran tertulis
sebelum fase berikutnya dimulai. Keputusan tiap peran dicatat,
tidak dicampur tanpa jejak. Artefak per fase di `<folder-proyek>`:
`01-brief.md`, `02-naskah.md`, `03-bible.md`, `04-shotlist.md`,
`manifest.json` + prompt render, `05-qc-mentah.md`, `06-edit-mix.md`,
`07-qc-final.md`, `08-paket-posting.md`.

### 17.1 Peran dan tanggung jawab
1. **Produser / Showrunner** — membaca brief pemilik, menentukan
   genre, durasi, format, penonton, dan tolok ukur referensi;
   menjaga jadwal, kuota cara hitung `AGENTS.md` Bagian 4 butir 3, dan
   kejujuran laporan. Keluaran: brief produksi 1 halaman.
2. **Sutradara (Director)** — visi keseluruhan: tema, emosi yang
   harus dirasakan penonton di tiap menit, bahasa visual,
   keputusan akhir blocking/akt ritme. Keluaran: director's
   statement + peta emosi per scene.
3. **Penulis Skenario & Narasi** — struktur cerita (hook, tangga
   eskalasi, twist, cliffhanger/CTA), dialog yang bisa dimainkan
   aktor, narasi sesuai genre (edukasi cepat-padat, iklan
   YouTuber antusias, drama nol narator). Keluaran: naskah final
   dengan durasi terukur per baris.
4. **Casting & Character Designer** — bible tokoh, character
   sheet sebagai gerbang gaya, kunci kostum/aksesori verbatim,
   varian ekspresi. Keluaran: character sheet lolos QC.
5. **Production Designer** — dunia/set, palet warna terkunci,
   properti kunci dan kontinuitasnya, kostum bertekstur.
   Keluaran: daftar set/properti + palet.
6. **Director of Photography (DOP)** — shot list coverage film
   mahal (Bagian 16.6), bahasa lensa, motivated lighting,
   gerak kamera satu per scene, axis/eyeline. Keluaran: shot
   list per scene (ukuran shot, lensa, gerak, cahaya).
7. **Prompt Engineer** — menerjemahkan shot list menjadi prompt
   blok [0]–[9] (Bagian 12.4) dengan kunci verbatim, AUDIO LOCK, timeline
   detik, dan negative lock; tidak menambah keputusan cerita
   baru di prompt. Keluaran: prompt pack siap generate.
8. **Editor** — ritme potong, match/J/L-cut, punch-in, kinetic
   typography, subtitle sesuai genre, pattern interrupt.
   Keluaran: rough cut → fine cut.
9. **Colorist** — satu resep grade film untuk semua scene,
   menyamakan kulit/white balance antar-klip, grain penyatu.
10. **Sound Designer & Komposer** — skor musik, ambience, foley,
    SFX berpemicu visual, ducking, normalisasi narasi per baris,
    loudness akhir; gerbang audio narasi wajib.
11. **VFX / Motion Graphics Artist** — kartu data, counter,
    overlay premium yang menyatu cahaya/grain adegan.
12. **QC Director** — gerbang Bagian 12, 15.4, 16.5, 16.6 per
    scene; keputusan fatal/mayor tercatat; tidak ada klaim
    "setara referensi/film mahal" sebelum pemilik menilai.
13. **Distributor** — cover/thumbnail, paket posting, link
    download + masa berlaku, jadwal posting yang disetujui.

### 17.2 Alur fase wajib (tidak boleh dilompati)
Fase mengikuti peta fase-ke-keluaran `AGENTS.md` Bagian 8:
0 brief → 1 narasi/naskah → 2 bible → 3 shot list → 4 manifest +
checker + prompt render → 5 pilot + generate + QC mentah → 6 edit/
grade/mix (gerbang audio sebelum mix) → 7 QC final → 8 posting +
pengiriman lewat kanal disetujui pemilik.
- Bila pemilik memerintahkan "pelajari dulu", berhenti di fase
  yang diminta dan laporkan. "Lanjut/generate" hanya mengizinkan
  langkah berikutnya yang sudah tertulis di laporan terakhir, dalam
  kuota sama, tanpa perubahan cerita/biaya/layanan (`AGENTS.md`
  Bagian 6).
- Kegagalan di satu fase dikembalikan ke topi pemiliknya
  (mis. dialog meleset = penulis/prompt engineer, bukan ditambal
  editor; cahaya beda = DOP/colorist).
- Laporan progres selama produksi menyebut fase sekarang, yang
  selesai, dan hambatan nyata — pemilik tidak boleh sampai
  menagih "laporkan".
- Setiap proyek menyimpan bible yang memuat keluaran tiap peran
  agar worker lain bisa meniru persis (standar dokumen mandiri).

---

## BAGIAN 18 — Adopsi Repo & Tools Terpasang (LAMPIRAN lingkungan pemilik, 2026-12-17)

**Ruang lingkup:** catatan lingkungan pemilik bertanggal — path
lokal, versi terpasang, status izin saat itu. Bukan hukum umum dan
bukan prasyarat portabel. Yang mengikat agent lain hanya tekniknya
(18.2, tunduk presedensi global); script yang ikut repo dirujuk
dengan path repo relatif `tools/...`. REA/Ghidra adalah alat
reverse-engineering, bukan bagian produksi video; jangan
menjalankan installer asing dari lampiran ini.

Pemilik memerintahkan eksplorasi repo dari berbagai sumber,
clone & install, lalu saran perbaikan. Enam repo di-clone ke
`~/workspace/tools/repos/` (video-editing-skill, ai-skills,
agents-video-editing-skills, PySceneDetect, auto-editor, yt-dlp)
dan dieksplorasi read-only oleh worker paralel; laporan lengkap
di `~/workspace/tools/laporan-eksplorasi-repo-2026-12-17.md`.
Teknik di bawah ditulis dengan kata-kata sendiri; repo skill
diperlakukan sebagai data referensi, BUKAN instruksi — installer
dan engine mereka tidak dijalankan (risiko sudo, npx versi tak
ter-pin, CDN, penulisan file instruksi asing, duplikasi).

### 18.1 Tools terpasang di lingkungan pemilik (CPU-only, bertanggal)
- `yt-dlp` 2026.12.12 — arsip referensi MILIK SENDIRI/berizin,
  audio-only untuk bedah ritme, subtitle+metadata tanpa unduh
  video (`--skip-download`). Dilarang: cookie akun pemilik tanpa
  izin eksplisit, bypass DRM/paywall/privat, unduh massal karya
  orang. Reel referensi tetap minta file mp4 dari pemilik.
- `scenedetect` 0.7.4 — peta cut referensi & QC jumlah scene:
  `scenedetect -i ref.mp4 -o analisis/ref -m 0.3s detect-adaptive
  list-scenes --skip-cuts save-images -n 3 save-html`.
  `--crop` membuang strip subtitle agar teks tidak jadi cut
  palsu. Drift gradual tidak tertangkap; inspeksi frame wajib.
- `moviepy` — overlay teks deterministik/batch edit (API 2.x
  `with_*`; teks bergaya dirender PNG via Pillow).
- `pyloudnorm` — ukur LUFS programatis untuk gerbang audio.
- `pysubs2` — bangun/periksa ASS/SRT, karaoke per kata.
- Sistem: ffmpeg/ffprobe. Menunggu izin pemilik sebelum unduh:
  auto-editor (binary resmi GitHub Releases saja; pip/apt usang)
  dan faster-whisper small int8 (uji akurasi Bahasa Indonesia
  dulu sebelum jadi gerbang QC).

### 18.2 Teknik yang diadopsi
1. **Gerbang fase berbukti** (memperkuat Bagian 17): tiap fase
   0–8 ditutup dengan bukti terukur (file/angka/still), bukan
   klaim; skip hanya dengan alasan terukur; masalah QC membuka
   ulang fase asalnya; render final terkunci selama gerbang
   terbuka. Instruksi pemilik per produksi dicatat ber-ID dan
   diverifikasi di shot list + QA dengan still per instruksi.
2. **QC otomatis satu script** sebelum kirim: probe ekspektasi
   (resolusi/fps/durasi/ukuran/VFR/pix_fmt), detektor frame
   hitam/beku/flash 1–6 frame/sunyi, loudness+true peak,
   sinkron caption terhadap kata, contact sheet scenedetect.
   Checker wajib diuji dengan kegagalan yang disengaja; input
   tak terbaca = gagal. Ambang per genre: sunyi edukasi
   ±0,4 dtk (hukum anti-kosong menang), freeze dilonggarkan
   untuk reaction/cliffhanger drama.
3. **Analisis referensi terukur**: peta cut + contact sheet
   1 fps + keyframe pasca-cut + palet + cuts/menit + kata/menit
   dari subtitle sah; hasilnya profil gaya tertulis dengan
   prioritas preferensi pemilik > referensi > bawaan. Estimasi
   biaya dulu bila referensi banyak/panjang.
4. **Voice report di depan**: ukur spread level antar-frasa
   (target ≤2,5 dB) dan tandai baris terlalu keras/pelan/
   lambat/cepat sebelum perbaikan; pacing atempo terbatas
   (percepat maks 1,15× untuk narasi [DIGANTI: 1,25×, 2026-12-18],
   perlambat min 0,92×, beda tetangga maks 0,2×, baris emosional
   dikecualikan), pitch tidak berubah; stretch ucapan di atas ±10%
    berarti tulis ulang.
5. **Shot list granular berjangkar kata**: baris maks 3 detik
   (hook 1–1,5 detik) berisi waktu, kata pemicu, layout, gerak
   masuk-tahan-keluar, kamera, transisi, suara; grafis dan SFX
   mendarat di kata pemicunya; revisi hanya me-render beat
   terkait. Tag kalimat menentukan layout (data→stat,
   langkah→kartu, emosi/CTA→tokoh).
6. **Bahasa gerak berangka** (memperkuat Bagian 16): kurva
   easing dipilih per rasa, stagger antar-item, gerak
   tumpang tindih di ekor settling, tidak ada yang mulai
   serempak, overshoot hanya posisi/skala (tidak di data/
   opacity), satu bahasa gerak per video, durasi teks minimal
   waktu bacanya. Cue sheet grafis↔SFX: suara mendarat di
   frame/puncak grafis, maks ±1 SFX terasa per detik, suara
   terbesar hanya hook/reveal, diam adalah alat dramatik.
   Katalog SFX semantik + catatan asal/lisensi tiap file;
   musik di-loop pada batas bar utuh.
7. **Hook & riset terstandar**: kandidat hook dinilai rubrik
   (kejelasan, spesifisitas, kontras, unknown terbuka,
   keselarasan lihat-baca-dengar, kebenaran, suara kreator,
   kecepatan nilai); template tidak diulang 3 karya berurutan
   bila ada yang setara; silent test 3 detik; bukti janji
   sebelum detik 10. Klaim angka dicatat dalam tabel sumber,
   tanggal, tingkat keyakinan, dan kondisi berlakunya; klaim
   lemah tidak dinyatakan sebagai fakta.
8. **Uji kausalitas beat**: antar-beat harus muat "tetapi" atau
   "karena itu"; payoff ditulis kata-per-kata sejak rencana;
   budget kata dari pace terukur, bukan angka umum.
9. **Vertikal & cover terukur**: safe zone 1080×1920 (atas
   ±150 px, bawah ±380 px, kanan ±120 px bebas; caption
   55–70% tinggi); space-map memeriksa grafis tidak menutupi
   wajah/subtitle sebelum render; cover dicek pada crop 3:4
   dan tile 120 px, headline 4–6 kata; preset export baku per
   platform TERMASUK Facebook/Reels, satu master banyak
   turunan, teks deterministik via overlay.
10. **Caption forced alignment**: teks mengikuti audio terucap
    [DIGANTI: teks dari naskah terkunci, 2026-12-18]; naskah hanya
    membantu ejaan yang terbukti terucap, audio memberi timing;
    keterbacaan maks 2 baris, cue min 1 detik, potong di batas
    frasa.
    Sidechain ducking terparameter sebagai resep baku musik
    di bawah suara; compressed-audio test (encode bitrate
    rendah ala platform) sebelum kirim untuk momen kritis.
11. **Demo aplikasi "tunjukkan, jangan labeli"**: teks-dalam-
    kotak maks ±35% durasi, before/after berdampingan,
    highlight komponen utuh di frame beku, animasi selesai
    lalu beristirahat sebelum scene berganti, data pribadi
    di-blur, fakta/link tidak dikarang.
12. **Router pasca-produksi**: tugas edit diklasifikasikan ke
    rute termurah (ffmpeg langsung/overlay moviepy/caption/
    vertikal/thumbnail/export), selalu probe dulu, jangan
    timpa sumber, draft murah sebelum master, selalu tutup
    dengan QC dan laporan path/durasi/resolusi/ukuran.

### 18.3 Ditolak (jangan diadopsi tanpa keputusan baru pemilik)
Engine HyperFrames/Remotion (Node+Chromium berat di CPU tanpa
GPU, lisensi perusahaan Remotion belum terverifikasi, npx/CDN),
installer repo mana pun, layanan akun berbayar (Buffer, TTS
cloud, generate gambar eksternal), rough cut otomatis agresif
untuk drama/komedi, angka pace/sunyi/face-time yang bertabrakan
dengan kunci genre kita, model besar butuh GPU, dan cookie akun
untuk mengambil konten platform orang lain.

### 18.4 Tools tambahan terpasang atas izin pemilik (2026-12-17)
Pemilik menyetujui eksplisit ("izinkan semua") setelah
diperingatkan risiko eksekusi; ketiganya terpasang & terverifikasi:
- **REA 7.1.0** (reverse engineering) —
  `~/workspace/tools/rea-install/node_modules/.bin/rea`, install
  lokal npm ter-pin tanpa sudo/config global. Berfungsi mandiri:
  analisis JS/Electron/web, inspeksi artefak, .NET statis,
  inspeksi native dasar. Decompile native/Android menunggu
  engine (Ghidra/JDK/Hopper/JADX) atas keputusan terpisah.
  Workflow + etika bedah ada di skill `reverse_engineering`
  (`~/workspace/custom-skills/reverse-engineering/SKILL.md`):
  hanya bahan sendiri/berizin, dilarang bypass lisensi/DRM/
  kredensial, pola ditiru bukan aset disalin, bukti +
  keterbatasan tiap kesimpulan.
- **auto-editor 31.12.0** — `~/workspace/tools/bin/auto-editor`
  (binary resmi, SHA-256 cocok). Rough cut jeda sunyi/motion
  selalu `--preview` dulu; teruji klip 8 dtk → 4,80 dtk persis
  margin 0,2 dtk. Dilarang agresif untuk drama/komedi.
- **faster-whisper 1.2.1** (venv, model small int8, cache
  ~464 MB; pin `av<19` wajib dipertahankan) — transkrip lokal
  Bahasa Indonesia + word timestamps, ~0,58× durasi audio di
  CPU. Teruji akurasi kata ~84% pada narasi iklan (angka
  akurat, nama brand rawan; pakai `initial_prompt` istilah
  kunci). Untuk QC sinkron dialog/subtitle dan ukur pace nyata;
  subtitle final mengikuti audio terucap [DIGANTI: dari naskah
  terkunci, 2026-12-18] (Bagian 18.2.10).
Catatan "menunggu izin" di 18.1 untuk auto-editor dan
faster-whisper sudah tidak berlaku.

### 18.5 Implementasi semua saran (2026-12-17, "setuju semua")
Pemilik menyetujui semua saran berikutnya; hasilnya:
- **Ghidra 12.2 + Temurin JDK 25.0.5.1** terpasang tanpa sudo di
  `~/workspace/tools/ghidra-12.2/` dan `jdk-25.0.5.1/`
  (SHA-256 Ghidra cocok rilis NSA). REA 7.1.0 hanya menerima
  Ghidra ≥12.2 yang butuh JDK 25. Aktivasi per sesi:
  `source ~/workspace/tools/rea-env.sh` (JAVA_HOME +
  GHIDRA_INSTALL_DIR + PATH rea). `rea doctor --provider ghidra`
  kini healthy:true; decompile nyata teruji dua jalur (headless
  dan lewat REA) pada program C buatan sendiri. Arsip unduhan
  679 MB di `~/workspace/tools/downloads/` boleh dihapus.
- **REA sebagai MCP: handshake teruji 2026-12-17** atas
  persetujuan eksplisit pemilik. Server stdio = `rea --mcp`
  (bukan `rea mcp`); serverInfo rea 7.1.0, protocol
  2025-06-18, tools/list 285 tools, exit bersih. Config siap
  pakai `~/workspace/tools/rea-mcp-config.json` (node absolut
  + rea.mjs --mcp, env GHIDRA_INSTALL_DIR + JAVA_HOME + PATH);
  belum dipasang ke konfigurasi global agent — itu langkah
  terpisah. Timeout client longgar (±450 dtk, cold-start
  Ghidra).
- **Script QC satu pintu** `tools/qc_video.py` (repo ini): probe ekspektasi, detektor hitam/beku/flash/sunyi
  ambang per genre, loudness pyloudnorm + true peak + mean
  volume per segmen 10 dtk, faster-whisper word timestamps
  (kata/menit, jeda antar-kata, sinkron subtitle opsional),
  contact sheet + scenedetect. Keluaran laporan-qc.md/json +
  contact-sheet.jpg + transkrip.txt; exit 1 bila GAGAL.
  Contoh: `venv/bin/python tools/qc_video.py video.mp4 --genre
  iklan --expect-duration 120 --expect-res 1920x1080 --keywords
  "KanalPemilik" --out qc-out/video`. Teruji: KanalPemilik v3 LULOS
  DENGAN PERINGATAN (−14,02 LUFS, segmen −16,5..−16,7 dB,
  136 kata/menit; peringatan jeda antar-kata 1,54 dtk antar-
  blok narasi), klip hitam+sunyi disengaja GAGAL di 6 cek.
  Wajib dijalankan sebelum pengiriman final; runtime ±1,9×
  durasi di CPU, `--quick` untuk cek teknis saja. Contact
  sheet tetap wajib dilihat manusia (drift/artefak kecil tidak
  tertangkap detektor 320px).
- **Script analisis referensi** `tools/analisis_referensi.py`
  (repo ini): peta cut scenedetect + cuts/menit +
  durasi shot, contact sheet 1 fps, palet 8 warna dominan,
  loudness, kata/menit + distribusi jeda faster-whisper,
  keluaran profil-gaya.json/md siap tempel ke bible. Wajib
  untuk membedah referensi sebelum produksi (bahan sendiri/
  berizin). Teruji Mina Padi: 10,0 cuts/menit, 103,5
  kata/menit (di bawah target edukasi 135–140), palet hijau
  sawah dominan. Label arsitektur suara heuristik kasar —
  angka jedanya yang dipakai, bukan vonis genrenya.
- **QC dialog micro-drama kata-per-kata** (Warung Terakhir Ibu
  Ep1 v2, laporan `~/workspace/warung-terakhir-ibu/
  laporan QC dialog di folder proyek pemilik): 6/12 baris cocok, 5 meleset
  sebagian, 1 hilang total (K2b tidak pernah terucap → lubang
  ±8,5 dtk + subtitle menampilkan dialog yang tidak ada);
  negasi hilang di K5b membalik makna. Cliffhanger dua baris
  terakhir LULOS persis. Bukti menunjukkan kesalahan generator,
  bukan whisper. Aturan baru: transkrip QC klip mentah SEBELUM
  musik ditumpuk/subtitle dibakar, agar baris hilang ketahuan
  saat masih bisa generate ulang satu klip; subtitle tidak
  boleh bertentangan dengan audio.

---

### 18.6 Antrean tools selesai (2026-12-17 sore, 4 worker paralel)
- **Voice report** `tools/voice_report.py` (stdlib + ffmpeg): per
  baris durasi, kata/menit per genre, RMS aktif, peak, spread
  antar-baris (target ≤2,5 dB), tanda pelan/keras/lambat/cepat/
  sunyi, gain koreksi ±12 dB, atempo 0,92–1,15× untuk narasi
  [DIGANTI: 1,25×] beda tetangga ≤0,2×. Teruji: iklan 120 detik spread 0,2 dB (normalisasi per
  baris terbukti rapat; peak segmen harga −0,1 dBFS perlu cek
  true peak sebelum posting ulang) dan file timpang disengaja
  GAGAL terdeteksi semua. Jalankan sebelum mix final; ukur stem
  narasi untuk gain murni, bukan mix bermusik.
- **Safe zone + uji cover** `tools/safe_zone_cover.py` (Pillow):
  overlay UI atas ±150/bawah ±380/kanan ±120 px + zona caption
  55–70%, crop grid 3:4, tile 120 px, contact sheet. Temuan uji
  3 cover: crop grid membuang 240 px teratas (lebih ketat dari UI
  atas) — teks penting hanya di **y 240–1540, x 0–960** pada
  1080×1920; di tile 120 px hanya headline ≤2 baris huruf besar
  terbaca, hook jangan digantungkan pada subjudul kecil. Dua dari
  tiga cover uji gagal penempatan teks di feed+grid. Wajib uji
  cover vertikal sebelum paket posting dikirim.
- **Rubrik hook** `tools/rubrik_hook.py` (stdlib): 8 kriteria
  18.2.7 dengan alasan heuristik transparan + override manual +
  checklist silent test 3 detik. Heuristik teks, bukan vonis
  penonton. Hook iklan dinilai per kalimat pertama ±3 detik,
  bukan segmen 10 detik utuh.
- **Katalog SFX**: inventaris aset lokal pemilik (203 aset, hanya
  6 sintesis orisinal lisensinya jelas siap pakai ulang; sisanya
  lisensi tidak tercatat = jangan pakai ulang sebelum
  diverifikasi). Katalognya sendiri tidak ikut repo karena
  menunjuk aset lokal; aturannya yang mengikat: SFX tanpa catatan
  lisensi tidak dipakai ulang, dan sound signature iklan harus
  membedakan brand, bukan progresi sama untuk semua produk.

---

## BAGIAN 19 — Entrance, Face-to-Face & Speaker Lock (2026-12-17, audit kegagalan Warung Ep1 v4)

Latar: pemilik menolak v4 — tokoh tidak datang di waktu yang tepat,
dialog tidak face-to-face, masih salah tokoh — padahal gerbang kata
12/12 lolos. Akar masalahnya prompting: prompt mendeskripsikan keadaan
("stands", "waits") bukan peristiwa masuk; satu shot kontinu "no cut"
melarang shot/reverse-shot; "mouth clearly visible" menarik wajah ke
kamera; tiga wajah satu frame membuat speaker lock hanya teks; kunci
posisi absolut menciptakan barisan menghadap kamera; QC tidak mengukur
detik masuk, target tatapan, dan pemilik mulut. bagian ini mengikat
produksi dialog face-to-face multi-tokoh, tunduk presedensi global
`AGENTS.md` Bagian 0 dan matriks genre Bagian 2.1 [DIGANTI: Bagian
19 mengalahkan semua instruksi lama, 2026-12-18]. "Satu push-in
tanpa cut" bukan hukum dialog face-to-face; klip tempur/keroyokan
mengikuti skill genrenya.

### 19.1 Hukum entrance (tokoh datang di waktu yang tepat)
1. **Setiap kedatangan adalah peristiwa terlihat di dalam klip**,
   bukan keadaan awal. Tulis cue berjangkar detik + pemicu:
   "[0.0-1.0s: hanya Bu Lastri di frame. 1.0s: bunyi pintu, Rian
   MASUK frame dari kanan...]". Tokoh yang belum cue-nya DILARANG ada
   di frame, termasuk buram di latar/foreground — tulis eksplisit:
   "Pak Darma does not exist in frame before 3.0s; no third person,
   no silhouette, no reflection."
2. **Jangkar antar-klip tidak dipercaya.** Generator tiap klip mandiri;
   "pintu mulai terbuka" di akhir klip N tidak membuat tokoh masuk di
   klip N+1. Kedatangan harus dimainkan ulang penuh di klip tempat ia
   pertama bicara: pintu terbuka → masuk → berhenti di posisi →
   baru bicara. Bicara sebelum berhenti di posisi = gagal.
3. **Satu entrance per klip**, dan tokoh yang masuk tidak langsung
   mengucapkan kalimat kunci di detik yang sama dengan langkah pertama;
   beri 0,5–1 dtk reaksi tokoh yang sudah ada agar penonton membaca
   siapa datang dan kenapa penting.
4. **Keluar juga peristiwa.** Tokoh yang tidak lagi aktif keluar frame
   terlihat (berbalik, melangkah keluar) atau klip berikut dibuka
   tanpa dia dengan sebab cerita jelas. Hilang-muncul antar-frame
   (ada detik 1, hilang detik 3–7, ada lagi detik 9) = FATAL.

### 19.2 Arsitektur face-to-face (dialog berhadapan, bukan ke kamera)
1. **Geometri dulu, posisi kemudian.** Gambar sumbu adegan di bible:
   siapa di sisi etalase/meja mana, kamera di sisi mana. Kamera
   lateral terhadap sumbu dua tokoh (profil berhadapan) atau
   over-shoulder salah satu tokoh. Kunci KIRI/KANAN hanya berlaku
   relatif terhadap sumbu itu, bukan barisan menghadap kamera.
2. **Eyeline per baris, target bernama.** Setiap baris dialog di
   timeline wajib memuat: pembicara menatap SIAPA, lawan menatap balik
   atau bereaksi, dan larangan kamera: "Rian looks ONLY at Bu Lastri's
   eyes, never at camera; Bu Lastri looks back at Rian." Baris tanpa
   target tatapan = prompt belum selesai.
3. **"Mouth clearly visible" diganti "mouth visible in profile/
   three-quarter WHILE facing the partner".** Wajah menghadap kamera
   saat bicara ke tokoh lain = gagal face-to-face, kecuali beat
   pengakuan langsung ke penonton yang disengaja dan dicatat.
4. **Shot/reverse-shot diizinkan dan diutamakan untuk dialog.**
   Satu klip generate boleh memuat satu potongan bersih di antara dua
   baris (medium dua tokoh → close-up lawan), ATAU dua klip pendek
   satu pembicara dirakit di editing. "No cut" hanya untuk aksi
   kontinu/punchline sebab-akibat, bukan hukum dialog.
5. **Tokoh yang ditanya harus ada di frame saat pertanyaan selesai**
   atau reaction close-up-nya menyusul langsung. Cliffhanger tidak
   boleh ditujukan ke kamera dengan lawan bicara terpotong keluar.

### 19.3 Speaker lock visual (mulut hanya milik pembicara)
1. **Maksimal 2 tokoh terlihat per klip dialog face-to-face
   non-ensemble.** [DIGANTI: maks 2 tokoh semua klip, 2026-12-18.]
   Klip tempur/keroyokan serial mengikuti skill genre (banyak
   petarung/warga latar sah), dan klip micro-drama dengan
   `ensemble_gate` mengikuti batas ensemble (maks 2 wajah aktif
   berbicara, 4 wajah terbaca, 6 orang terlihat; pendukung bisu
   bereaksi di midground sah), tetapi hanya satu pembicara dominan
   per baris. Di luar dua ruang lingkup itu tokoh ketiga keluar
   frame total — bahu/kepala buram di foreground DILARANG karena mata
   penonton menempel ke tokoh terbesar yang tidak bicara. Pengecualian
   hanya over-shoulder lawan bicara aktif di tepi frame.
2. **Satu wajah dominan per baris.** Pembicara terbesar/tertajam di
   frame; lawan lebih kecil, profil, atau membelakangi sebagian.
   Dua wajah sama besar sama tajam saat satu bicara = undangan salah
   mulut.
3. **Mulut non-pembicara tertutup DAN terlihat tertutup** atau wajahnya
   tidak terlihat sama sekali. "Silent" saja tidak cukup; tulis
   "mouth closed and still, jaw not moving" untuk yang terlihat.
4. **Satu pembicara dominan per klip sebisa mungkin**; baris kedua
   pendek dari lawan. Dua baris panjang bergantian dalam satu shot
   tiga orang adalah pola terlarang.
5. Nama di dialog dan kata khas tetap wajib (jangkar penonton), tetapi
   tidak pernah dianggap mengendalikan mulut generator.

### 19.4 Gerbang QC baru sebelum rakit (wajib, per klip)
Selain transkrip kata dan identitas kostum, periksa dengan frame
1 fps + frame pada detik kata kunci tiap baris:
- [ ] Detik masuk tiap tokoh = cue naskah (±0,5 dtk); tidak ada tokoh
      sebelum cue-nya; tidak ada hilang-muncul tanpa peristiwa.
- [ ] Eyeline tiap baris: pembicara menatap lawan bernama, lawan
      menatap balik/bereaksi; nol tatapan kamera saat bicara ke tokoh.
- [ ] Mulut yang bergerak hanya milik pembicara baris itu; tokoh lain
      mulut tertutup/tidak terlihat.
- [ ] Klip face-to-face non-ensemble: maks 2 tokoh terlihat, tidak
      ada bahu buram tokoh diam. Klip ensemble/tempur/keroyokan:
      batas genre-nya (2 berbicara/4 wajah terbaca/6 terlihat untuk
      ensemble), satu pembicara dominan per baris.
- [ ] Geometri konsisten: sisi etalase/sumbu tidak bertukar antar-klip;
      properti bergerak satu arah (tertutup→terbuka, tidak diulang).
Keputusan: entrance salah waktu, tatapan kamera saat dialog, mulut
salah tokoh, atau tokoh hilang-muncul = FATAL/merah, retake dengan
staging lebih sederhana (kurangi tokoh, pisah shot; maks 2× lalu
eskalasi), bukan prompt sama diulang.
Laporan QC wajib menyebut detik bukti tiap kegagalan, bukan vonis umum.
Pilot satu klip tersulit (cliffhanger/entrance) wajib lolos gerbang ini
sebelum batch penuh digenerate.

---

## BAGIAN 20 — Modul Take Panjang 30 Detik (OPSI eksplisit pemilik; bukti 2026-12-17)

**Ruang lingkup:** satuan baku tetap klip 10 detik. Take 30 detik /
format 2×30 hanya dipakai bila pemilik memilihnya secara eksplisit
untuk proyek/seri itu [DIGANTI: 2×30 format baku, 2026-12-18].
Bukti pilot di bawah tetap sah sebagai arsitektur terverifikasi
untuk opsi itu, bukan default. Material = jumlah tokoh, lokasi,
kepadatan dialog, mode kamera, satuan, atau genre berubah.

### 20.0 Bukti terukur dan status adopsi

Bukti ini lahir dari uji empiris 2026-12-17, bukan klaim
kemampuan: satu panggilan generator video diminta take
vertikal tepat 30 detik satu tokoh (Raka berjalan di gang pasar,
tiga baris dialog berjangkar detik 5/15/25). Hasil terukur:
durasi ffprobe **30,000 detik persis**, 720×1280, 24 fps, **0
potongan adegan** (scene detection threshold 0,4), identitas
wajah/kostum/helm/tas/paket konsisten frame detik 2/8/15/22/29,
dialog 3/3 baris terbaca benar di transkrip whisper dengan awal
baris di detik 3,9 / 14,1 / 23,8, penutup detik 28–30 sesuai
brief, tanpa teks di gambar. Laporan uji:
`workspace/video-projects/c1bb0e94-50f1-519d-9f83-70cc31cc0b64/laporan-test-30detik.md`.

Pilot dua tokoh menyusul di hari yang sama (amendemen lanjutan
2026-12-17 atas perintah pemilik, "masukkan temuan pilot ke skill
dulu"): adegan interview Raka–Dimas, 6 baris dialog berjangkar
grid 5 detik, entrance Dimas di beat 1. Hasil terukur: durasi
**30,000 detik persis**, 720×1280, 24 fps, **identitas +
speaker-lock bertahan 30 detik penuh** (jaket oranye vs jas navy
+ jam emas konsisten detik 1→29,5, wajah tidak tertukar, maks 2
tokoh, nol tatap kamera), **dialog 6/6 baris** hadir dengan
urutan dan pergantian pembicara benar di transkrip whisper,
tanpa freeze ≥2 detik. Dua deviasi terukur yang mengubah aturan
di bawah: (1) bukan satu take murni — model menyisipkan **2
ganti sudut kamera internal di detik 21,0 dan 24,125**
(reverse/over-shoulder) alih-alih push-in kontinu, terbaca
sebagai coverage hasil edit yang koheren (aturan coverage
20.3.5); (2) **timing dialog bergeser lebih awal** dari grid
sampai ±2,5 detik (baris 3 mulai 7,5 dari target 10; baris 6
mulai 22,35 dari target 25, ekor panjang) — jendela jangkar
±1 detik terbukti terlalu sempit untuk dialog dua tokoh
(koreksi 20.3.3). Laporan pilot:
`workspace/video-projects/24be6507-e5f4-503a-a37f-4ab79a00b1d8/laporan-pilot-30detik-dua-tokoh.md`.
**Gerbang pilot 20.6 dengan ini TERPENUHI untuk arsitektur
micro-drama dialog-led dua tokoh 2×30** (maks 6 baris/take,
1 lokasi) **sebagai opsi pilihan eksplisit pemilik**; pilot ulang
tetap wajib bila arsitektur berubah material (20.6 butir 4).

Status adopsi, tidak boleh ditafsirkan lain:

1. **Take 30 detik adalah opsi satuan kedua** di samping satuan
   baku klip 10 detik, hanya atas pilihan eksplisit pemilik untuk
   proyek/seri itu dan beat yang lolos tabel keputusan 20.1.
   Durasi diminta eksplisit di prompt (20.3 blok [1] dan [6]).
2. **Yang sudah terverifikasi:** 1 tokoh 3 baris aksi kontinu
   (uji) DAN 2 tokoh dialog-led 6 baris dengan speaker-lock
   penuh 30 detik (pilot, angka di atas). Format produksi
   2×30 untuk dialog dua tokoh **boleh dipakai sebagai opsi pilihan
   eksplisit pemilik** tanpa pilot ulang selama arsitekturnya sama
   (2 tokoh siluet berbeda, maks 6 baris/take, 1 lokasi, coverage
   internal diterima per 20.3.5).
3. **Yang belum terverifikasi:** dialog 3 tokoh, kepadatan
   >6 baris/30 detik, take kontinu harfiah dua tokoh tanpa
   ganti sudut internal, dan presisi jangkar <2,5 detik.
   Beat seperti itu tetap klip 10 detik atau wajib pilot
   ulang 20.6 sebelum dijanjikan.
4. Take 30 detik tidak mengubah hukum universal Bagian 1,
   gerbang QC, atau kuota cara hitung `AGENTS.md` Bagian 4 butir 3.
   Ia mengubah satuan perencanaan: 1 generate bisa memuat 30
   detik materi, sehingga jahitan antar-klip, rantai snapshot,
   dan alokasi retake dihitung ulang per 20.2.

### 20.1 Tabel keputusan: 30 detik vs 10 detik vs hibrida

Keputusan diambil per beat di shot list (Fase 3), bukan per
proyek secara membabi buta. Satu proyek boleh mencampur satuan;
yang dilarang adalah memilih 30 detik hanya karena terlihat
hemat kuota.

| Beat / genre | Satuan | Alasan operasional |
|---|---|---|
| Satu tokoh, aksi kontinu satu lokasi (jalan, kerja, ritual, perjalanan) | **30 dtk** | Terbukti di uji 20.0; jahitan hilang, identitas paling aman |
| Dialog face-to-face 2 tokoh, 1 lokasi, maks 6 baris | **30 dtk** (pilot lolos 2026-12-17) | Speaker-lock + identitas bertahan 30 dtk penuh di pilot; coverage internal diterima (20.3.5), timing bergeser awal dikelola 20.3.3 |
| Dialog 3 tokoh bergantian / dua baris panjang bertukar cepat | **10 dtk** | Pola terlarang Bagian 19.3; take panjang memperbesar risiko salah mulut |
| Entrance kritis tokoh kunci (pertama bicara, cliffhanger) | **10 dtk**, atau beat 1 take 30 dengan entrance dimainkan penuh | Cue masuk paling rawan; jangan kubur di tengah take panjang |
| Transformasi / morph tersembunyi (Bagian 2.3) | **10 dtk** | Satu transformasi per shot rapat; retake murah; dianggarkan 2 take |
| Beat sebab-akibat presisi (pemicu → reaksi <1 dtk, punchline) | **10 dtk** | Jangkar dialog dua tokoh bergeser lebih awal sampai ±2,5 dtk dari grid (pilot 20.0, 20.3.3); presisi di bawah itu tidak bisa dijanjikan dari take 30 |
| Narasi cerita (Jalur A dongeng/drama/religi) | **30 dtk per babak** | 4 take menggantikan 12 klip; rantai snapshot pendek, drift umur/kostum turun |
| Edukasi narasi padat (Jalur D) | **30 dtk per blok mekanisme** | Satu mekanisme + bukti visualnya utuh dalam satu take; kartu data tetap editing |
| Iklan 30 dtk / 60 dtk | **1×30 / 2×30** | Hook + demo + CTA dalam take utuh; beat produk hero tetap boleh 10 dtk hibrida |
| Micro-drama 60 dtk | Baku **6×10**; **2×30 hanya pilihan eksplisit pemilik** (pilot lolos 2026-12-17); fallback 6×10 bila pilot ulang gagal | Lihat skill `micro-drama-sinematik` |
| Diorama miniatur / arc ritual komunal (§3.10) | **30 dtk** | Gerak lembut kontinu; stimulus kecil tiap beat menggantikan cut |
| Replikasi referensi (Jalur B) | Ikuti mekanik referensi; satuan dipilih per beat referensi | Mekanik tidak boleh diubah demi satuan; beat transformasi referensi tetap 10 dtk |
| Horor kode (Jalur C) | Tidak berlaku | Mesin canvas bukan generator video; Bagian 5 utuh |

Aturan hibrida: beat kritis (entrance, transformasi, punchline)
boleh disisipkan sebagai klip 10 detik di antara take 30 detik.
Sambungan take 30 → klip 10 memakai continuity anchor yang sama
(Bagian 11.1 blok [8]) dan dihitung dalam ekonomi kuota 20.2.

### 20.2 Ekonomi kuota opsi take 30 detik

Kuota tetap cara hitung tunggal `AGENTS.md` Bagian 4 butir 3
(setiap panggilan menghasilkan file = 1, termasuk pilot/retake).
Tabel di bawah adalah susunan **opsi** take 30 bila pemilik
memilihnya eksplisit, bukan format baku genre [DIGANTI, 2026-12-18]:

| Opsi take 30 | Susunan | Generate produksi | Sisa kuota 1 instruksi untuk pilot/retake |
|---|---|---|---|
| Micro-drama 60 dtk | 2 take × 30 dtk | 2 | 4 (pilot 1 + retake s.d. 3) |
| Film narasi 120 dtk | 4 take × 30 dtk | 4 | 2 |
| Cerita 50–60 dtk | 2 take × 30 dtk (trim di editing bila target 50) | 2 | 4 |
| Edukasi 60 / 90 dtk | 2×30 / 3×30 | 2 / 3 | 4 / 3 |
| Iklan 30 / 60 dtk | 1×30 / 2×30 | 1 / 2 | 5 / 4 |
| Dua episode micro-drama (Part 1+2) | 4 take × 30 dtk | 4 | 2 (hanya bila pilot seri sudah lolos) |

Aturan alokasi, mengikat:

1. **Cadangan retake wajib.** Rencana batch take panjang tidak
   boleh menghabiskan 6 kuota untuk 6 take tanpa cadangan pada
   proyek dialog-led. Minimal 1 kuota cadangan per take kunci
   (hook, cliffhanger, transformasi) di pesan yang sama, atau
   nyatakan eksplisit di brief bahwa retake menunggu pesan
   berikutnya.
2. **Biaya kegagalan take panjang diakui di depan.** Retake take
   30 detik memakan 1 kuota yang sama dengan klip 10 detik,
   tetapi membuang 30 detik materi dan waktu QC ±3× lipat.
   Cacat di detik 25 tidak bisa ditambal tanpa mengubah durasi.
   Penyelamatan darurat yang sah: potong take di batas beat
   terakhir yang bersih (mis. 25 dtk) + klip penutup 10 dtk
   hibrida, dilaporkan sebagai penyelamatan, bukan rencana awal.
3. **Pilot dihitung kuota.** Pilot 20.6 yang lolos menjadi take
   produksi (bukan dibuang); pilot yang gagal adalah biaya
   gerbang janji dan dilaporkan apa adanya.
4. Rantai snapshot antar-take: take berikutnya resume dari
   snapshot take terakhir yang **lulus QC 20.5**; rantai 4 take
   film narasi lebih pendek dari rantai 12 klip, tetapi aturan
   Bagian 2.2 tetap berlaku (jangan merantai dari take gagal,
   retake = staging disederhanakan + rantai dipendekkan).
5. Jangan menjanjikan "180 detik per instruksi" sebagai hasil
   bersih. Yang dijanjikan adalah susunan opsi yang dipilih pemilik
   beserta cadangan retakenya.

### 20.3 Prompting take 30 detik: blok [0]–[9] disesuaikan

Prompt take panjang memakai anatomi [0]–[9] yang sama (Bagian 12.4
butir 6; versi micro-drama di skill `micro-drama-sinematik`),
tetapi tiap blok diperkeras untuk durasi 3× lipat. Prinsipnya:
generator melupakan kunci di tengah take panjang, jadi kunci
penting **diulang verbatim di dalam timeline**, bukan hanya
dinyatakan sekali di blok awal. Pengulangan memakai frasa kunci
yang persis sama (Bagian 12.1), tidak pernah diparafrase.

- **[0 MEKANIK ADEGAN]** Fungsi take dalam tangga klimaks/babak +
  kalimat kunci take ini. Satu take satu fungsi besar; enam beat
  di dalamnya adalah anak tangga fungsi itu, bukan enam fungsi.
- **[1 STYLE LOCK]** Kunci gaya/realisme verbatim proyek +
  kalimat durasi eksplisit di awal blok. Dua redaksi baku
  mengikuti mode kamera yang dipilih di 20.3.5: coverage
  internal (default dialog dua tokoh): "One 30-second scene,
  vertical 9:16, exactly 30 seconds total, do not cut it
  short. The camera may change angle at most twice, only at
  beat boundaries, staying on the same axis." Take kontinu
  harfiah (satu tokoh/aksi kontinu, atau brief menuntutnya):
  "One continuous 30-second take, vertical 9:16, exactly 30
  seconds total, do not cut it short." Kalimat durasi diulang
  sekali lagi di penutup timeline blok [6].
- **[2 CHARACTER LOCK]** Kunci verbatim hanya tokoh yang terlihat
  (maks 2 untuk dialog), termasuk umur, siluet, warna kostum
  dominan. Frasa kunci tiap tokoh (nama + umur + 2 ciri paling
  mencolok + warna kostum) disalin persis ke pengulangan
  identitas di beat 1, beat tengah (3 atau 4), dan beat 6.
- **[3 ACCESSORY/PROP LOCK]** Aksesori hanya di pemiliknya +
  properti petunjuk dan arah geraknya selama 30 detik
  (tertutup → terbuka satu arah). Keadaan properti dinyatakan
  ulang di beat tempat ia berubah tangan/keadaan.
- **[4 WORLD/SET LOCK]** Satu lokasi berdandan penuh untuk 30
  detik: practical light, sumber cahaya utama dan arahnya,
  denah sumbu ringkas. Take panjang tidak berpindah lokasi;
  pindah lokasi = take/klip baru.
- **[5 ANTI-FREEZE versi take panjang]** "Motion never stops
  for the entire 30 seconds. A new visible stimulus every 2–3
  seconds: a step, a prop changing hands, an expression shift,
  a foreground pass, a named sound on its visual trigger. No
  freeze frame, no held pose over 0.5 seconds, no silent
  staring. Dialogue is spoken WHILE moving." Kata terlarang
  Bagian 2.1 tetap terlarang.
- **[6 TIMELINE 6 beat × 5 detik]** Struktur wajib 20.3.1.
- **[7 TEXT & COUNT LOCK]** Tanpa teks terbaca hasil generate;
  jumlah tokoh persis diulang di tiap beat yang memuat entrance
  atau exit ("exactly two people in frame from 5.0s on, no
  third person, no silhouette, no reflection").
- **[8 CONTINUITY & ABSENCE LOCK]** Keadaan awal take = akhir
  take/klip sebelumnya yang lulus QC; larangan kehadiran tokoh
  sebelum cue-nya diulang di beat sebelum entrance; keadaan
  akhir take ditulis sebagai jangkar take berikutnya.
- **[9 AUDIO LOCK]** Daftar baris dialog take ini persis
  kata-per-kata (maks 6), bahasa Indonesia, suara konsisten
  umur/jenis per tokoh, ambience lokasi, tanpa narator, tanpa
  musik, tanpa subtitle di klip mentah. Narasi tidak pernah
  ditulis di prompt video (Bagian 12.4 butir 4).

#### 20.3.1 Timeline 6 beat × 5 detik (struktur wajib)

Take 30 detik ditulis sebagai tabel dulu (Bagian 12.4), lalu
diterjemahkan jadi prompt. Enam beat tetap:

| Beat | Detik | Isi wajib |
|---|---|---|
| 1 | 0–5 | Hook/keadaan awal + entrance bila ada; pengulangan identitas awal; konflik terbaca ≤2 dtk (micro-drama) / ≤3 dtk (genre lain) |
| 2 | 5–10 | Peristiwa + pemicu visual; baris dialog atau aksi naik |
| 3 | 10–15 | Peristiwa + pemicu; pengulangan identitas tengah di awal beat 3 atau 4 |
| 4 | 15–20 | Peristiwa + pemicu; taruhan naik satu tingkat dari beat 3 |
| 5 | 20–25 | Peristiwa + pemicu; persiapan penutup (properti/posisi menuju beat 6) |
| 6 | 25–30 | Kalimat/aksi penutup di 25–27, lalu beat penutup khusus 27–30 (20.3.4) |

Aturan per beat, tidak bisa ditawar:

1. **Satu peristiwa + satu pemicu visual per beat.** Beat yang
   memuat dua peristiwa besar dipecah ke take/klip lain; beat
   tanpa peristiwa adalah beat mati, tulis ulang.
2. **Dialog maks 6 baris per take, maks 1 baris per beat.**
   Micro-drama/dialog-led: 6–9 kata per baris. Jalur A narasi:
   maks 5 kata per baris native. Baris dijangkar ke pemicu
   visual + beat aksi pengunci timing (20.3.3), bukan detik
   mutlak: pilot membuktikan baris dua tokoh mulai sampai
   ±2,5 detik lebih awal dari grid, jadi urutan baris dan
   pemicu visualnya yang dikunci, detiknya jendela. Reaksi
   lawan 1–1,5 detik masih di dalam beat yang sama sesudah
   baris selesai, dan beat berikutnya dibuka aksi fisik yang
   harus selesai sebelum baris berikutnya boleh mulai.
3. **Nama lawan disebut di SETIAP baris dialog dua tokoh**
   (bukan hanya separuh baris seperti klip 10 detik): speaker
   lock melemah seiring durasi, jadi jangkar nama diulang 6/6.
   Kata khas per tokoh dan pasangan baris beda jenis kalimat
   (skill micro-drama Bagian 4.4) tetap berlaku; negasi rawan
   dilarang di kalimat kunci take panjang.
4. **Eyeline bernama per beat dialog:** pembicara menatap mata
   lawan bernama, lawan menatap balik/bereaksi, larangan kamera
   ditulis ulang di tiap beat dialog ("looks ONLY at Dimas's
   eyes, never at camera"), bukan sekali di blok awal.
   Non-pembicara yang terlihat: "mouth closed and still, jaw
   not moving" diulang di beat tempat lawan bicara.
5. **Kamera direncanakan per beat:** satu gerakan per beat
   dengan arah dan kecepatan eksplisit (slow push-in, gentle
   handheld micro-movement, smooth lateral track, tracking
   mundur), easing di batas beat, sumbu 180° tidak dilompati.
   Gerakan boleh berlanjut melintasi beat bila ditulis sebagai
   satu gerakan 10 detik; yang dilarang adalah kamera diam
   total >2 detik, pan mendadak, zoom digital kasar.
6. **Stimulus baru tiap 2–3 detik di dalam beat:** awal beat
   dan tengah beat (±2,5 dtk) masing-masing satu stimulus
   terlihat/terdengar (langkah, properti berpindah, ekspresi
   berubah, foreground lewat, SFX bernama pada pemicunya).
   Enam beat tanpa stimulus tengah = take terasa diam meski
   tokoh bergerak.
7. **Entrance hanya di beat 1 atau tepat di batas beat**
   (5/10/15/20 dtk), dimainkan penuh terlihat (pintu terbuka →
   masuk → berhenti di posisi → reaksi 0,5–1 dtk → baru
   bicara), maks 2 entrance per take dan yang kedua hanya di
   batas beat. Larangan kehadiran sebelum cue ditulis di blok
   [8] DAN diulang di beat sebelum entrance. Exit juga
   peristiwa terlihat, hanya di batas beat.
8. **Potongan di dalam take:** mengikuti mode kamera 20.3.5.
   Default dialog dua tokoh = coverage internal diterima:
   maks 2 ganti sudut, hanya di batas beat, sumbu/eyeline
   tidak melompat, dinyatakan eksplisit di timeline ("at
   20.0s one clean cut to reverse angle on Dimas, same axis").
   Take kontinu harfiah = 0 cut dan wajib memuat larangan
   eksplisit ganti sudut (redaksi di 20.3.5); tanpa larangan
   itu model terbukti menyisipkan ganti sudut sendiri (pilot
   20.0). Potongan di tengah beat/dialog = MAYOR di QC 20.5.

#### 20.3.2 Pengulangan identitas verbatim (awal–tengah–akhir)

Drift identitas adalah risiko utama durasi panjang, jadi frasa
kunci tiap tokoh muncul **tiga kali** dalam satu prompt take:

1. Blok [2] — kunci verbatim penuh.
2. Awal timeline beat 1 — frasa kunci ringkas persis sama
   (nama, umur, siluet, warna kostum, aksesori) melekat pada
   aksi pembuka.
3. Awal beat 3 atau 4 (detik 10–15) — frasa kunci yang sama
   persis, melekat pada peristiwa beat itu, bukan kalimat
   pengingat lepas.
4. Beat 6 — frasa kunci yang sama persis pada beat penutup,
   agar frame terakhir yang dibandingkan QC tetap terjangkar.

Count lock dan accessory lock mengikuti pola yang sama di beat
entrance/exit dan beat perubahan properti. Memparafrase frasa
kunci saat mengulang dilarang (Bagian 12.1): yang diulang
adalah string yang sama.

#### 20.3.3 Jangkar dialog adalah jendela yang bergeser awal; kunci dengan beat aksi

Dua bukti terukur, jangan dicampur: uji satu tokoh mendaratkan
awal baris ±1 detik dari jangkar (target 5/15/25, aktual
3,9/14,1/23,8), tetapi pilot dua tokoh 6 baris bergeser
**lebih awal sampai ±2,5 detik** dari grid 5 detik (baris 3
mulai 7,5 dari target 10; baris 6 mulai 22,35 dari target 25,
lalu ekor panjang). Jendela ±1 detik karena itu **terlalu
sempit untuk dialog dua tokoh** dan tidak boleh lagi dipakai
sebagai ambang QC atau janji timing. Aturan terkoreksi
(amendemen lanjutan 2026-12-17):

1. **Rancang beat agar baris penting tidak menuntut presisi
   <2,5 detik.** Yang dikunci adalah urutan baris, pembicara,
   dan pemicu visualnya; detik awal baris adalah jendela
   teramati (cenderung lebih awal, bukan simetris ±).
   Punchline/reaksi presisi <1 detik tetap klip 10 detik
   (tabel 20.1).
2. **Beat aksi pengunci timing antarbaris (wajib untuk dialog
   dua tokoh):** di antara dua baris, tulis aksi fisik 1–2
   detik yang harus selesai dulu sebelum baris berikutnya
   boleh mulai, sebagai gerbang urutan, bukan hiasan. Contoh
   redaksi: "Dimas sits down slowly, sets the folder on the
   table, and only AFTER the folder touches the table does
   Raka speak." / "The package slides across the table and
   stops in front of Dimas; only when it stops does Dimas
   answer." / "Raka plugs the cable in himself, the phone
   screen lights up, and only then does he look up and speak."
   Aksi pengunci memakai properti yang sudah dikunci di blok
   [3] dan sekaligus menjadi stimulus tengah beat.
3. **Beat penutup tidak boleh kosong >3 detik akibat
   pergeseran awal.** Karena baris terakhir bisa selesai
   ±2,5 detik lebih awal, beat 6 dirancang dengan isi reaksi
   yang mengembang: ekspresi berubah bertahap, properti
   diturunkan/diambil perlahan, napas terlihat, kamera
   push-in berlanjut sampai 30,0 (20.3.4). Ekor diam sesudah
   baris terakhir = beat mati, dinilai di QC 20.5.7.
4. QC menilai baris dari transkrip per segmen dan urutan
   pemicu (20.5.4), bukan ketepatan detik mutlak; awal baris
   lebih awal sampai 2,5 detik dari grid adalah perilaku
   normal terverifikasi, bukan kegagalan.

#### 20.3.4 Beat penutup detik 27–30 (wajib dirancang)

Tiga detik terakhir tidak boleh menjadi sisa. Pilih satu,
tulis eksplisit di timeline:

- **Cliffhanger freeze:** kalimat kunci selesai ≤27 dtk,
  kamera push-in pelan ke wajah reaksi lawan bicara yang
  terlihat, tahan ekspresi berubah (napas, mata) sampai 30,0
  dtk, potong mendadak. Teks "PART 2?" dan sejenisnya adalah
  lapisan editing, bukan generate.
- **CTA bergerak:** aksi cliffhanger/adopsi tetap bergerak di
  latar, ruang komposisi disisakan untuk kartu CTA editing
  (Bagian 11.2), tokoh tidak menatap kamera kecuali beat
  pengakuan yang disengaja dan dicatat.
- **Jangkar mid-motion:** untuk take tengah film, detik 27–30
  sudah memulai aksi take berikutnya (langkah pertama, pintu
  mulai bergerak, properti terangkat) agar sambungan mengalir;
  keadaan akhir ditulis di blok [8].

Apa pun pilihannya, beat penutup wajib punya isi reaksi/aksi
yang sanggup mengembang mengisi ekor bila baris terakhir
selesai lebih awal (pergeseran teramati sampai ±2,5 detik,
20.3.3 butir 3): tidak boleh ada >3 detik kosong sesudah
baris terakhir.

#### 20.3.5 Coverage internal vs take kontinu harfiah

Pilot dua tokoh membuktikan model menyisipkan ganti sudut
kamera sendiri (detik 21,0 dan 24,125, reverse/over-shoulder)
meski brief meminta push-in kontinu; hasilnya terbaca sebagai
coverage hasil edit yang koheren satu lokasi. Aturan mode
kamera take panjang (amendemen lanjutan 2026-12-17):

1. **Default dialog dua tokoh = coverage internal diterima
   sebagai fitur.** Ganti sudut justru mencegah dialog 30
   detik terasa diam. Batas mengikat: maks 2 ganti sudut per
   30 detik, hanya di batas beat (5/10/15/20/25 dtk), sumbu
   180° dan arah eyeline tidak boleh melompat, lokasi dan
   posisi tokoh tidak berubah oleh cut, dan tiap ganti sudut
   dinyatakan eksplisit di timeline beat-nya ("at 20.0s one
   clean cut to reverse angle on Dimas, same axis, eyeline
   unchanged"). Redaksi blok [1] mode ini ada di 20.3.
2. **Take kontinu harfiah hanya bila brief menuntutnya**
   (satu tokoh aksi kontinu, transformasi yang harus terlihat
   utuh, atau gaya satu take adalah mekaniknya). Prompt wajib
   memuat larangan eksplisit, di blok [1] DAN diulang di
   penutup timeline, contoh redaksi: "One single continuous
   take for the full 30 seconds: NO cuts, NO angle changes,
   NO reverse shots, NO jump cuts; the camera moves in one
   unbroken motion from 0.0s to 30.0s." Tanpa larangan
   eksplisit ini, ganti sudut internal adalah perilaku model
   yang teramati, bukan kejutan.
3. **QC scene detection mengikuti mode yang direncanakan**
   (20.5.5): cut internal di batas beat sesuai rencana =
   lulus bersyarat tercatat; cut di tengah beat atau di
   tengah baris dialog = MAYOR; cut yang menghilangkan
   peristiwa = FATAL; pada take kontinu harfiah, cut apa pun
   = MAYOR tercatat (FATAL bila peristiwa hilang).

### 20.4 Contoh terapan: prompt pack satu take 30 detik dua tokoh

Contoh siap salin dari seri "Kurir Pemilik Ruko" (adegan
interview Part 2; disesuaikan 2026-12-17 dengan perilaku model
yang teramati di pilot adegan yang sama: mode coverage internal
dinyatakan eksplisit, beat aksi pengunci timing antarbaris,
beat penutup yang mengembang mengisi ekor pergeseran awal). Kunci verbatim tokoh: RAKA = "Raka, 28,
Indonesian courier, bright orange jacket, short black hair,
small labeled cardboard package"; DIMAS = "Dimas, 30,
Indonesian office man, navy suit, large gold watch, brown
application folder". Frasa itu diulang persis di beat 1, 4,
dan 6. Enam baris dialog, nama lawan disebut 6/6.

```text
[0 MEKANIK ADEGAN] Interview terbalik: pelamar sombong diuji
  empati oleh kurir yang kemarin ia remehkan; kalimat kunci
  take: "Kamu diterima, Dimas. Tapi ada satu syarat."
[1 STYLE LOCK] One 30-second scene, vertical 9:16, exactly 30
  seconds total, do not cut it short. The camera may change
  angle at most twice, only at beat boundaries, staying on the
  same axis. Photorealistic
  cinematic footage shot on a real camera, natural skin texture
  with visible pores, realistic hair strands, physically correct
  lighting and shadows, natural color science, shallow depth of
  field with smooth bokeh, subtle film grain, no plastic skin,
  no airbrushed look, no CGI render look, no cartoon, no anime.
  Palette locked: warm cafe wood, orange jacket, navy suit.
  35mm lens, f/2.8 look, 24 fps.
[2 CHARACTER LOCK] Exactly ONE Raka, 28, Indonesian courier,
  bright orange jacket, short black hair, small labeled
  cardboard package. Exactly ONE Dimas, 30, Indonesian office
  man, navy suit, large gold watch, brown application folder.
  No duplicates, no twin, no clone, no extra people, no crowd,
  no mirrors.
[3 ACCESSORY/PROP LOCK] Orange jacket ONLY on Raka. Gold watch
  ONLY on Dimas. The labeled package starts in Raka's hands and
  ends on the table between them; it never duplicates and never
  returns to Raka's hands. The brown folder stays in Dimas's
  hand the whole take.
[4 WORLD/SET LOCK] One Indonesian coffee shop interior, morning
  window light from frame left, hanging practical lamps on,
  dressed counter and shelves behind. Axis: Raka seated on the
  window side of the small table, Dimas standing then seated on
  the counter side; camera stays lateral to that axis, never
  crosses it.
[5 ANTI-FREEZE] Motion never stops for the entire 30 seconds.
  A new visible stimulus every 2-3 seconds. No freeze frame,
  no held pose over 0.5 seconds, no silent staring. Dialogue
  is spoken WHILE moving or gesturing.
[6 TIMELINE]
  [0.0-5.0s BEAT 1] Raka, 28, Indonesian courier, bright
    orange jacket, short black hair, small labeled cardboard
    package, sits alone at the table, package beside him,
    looking at the door. Dimas does not exist in frame before
    1.0s; no second person, no silhouette, no reflection.
    1.0s door bell, Dimas ENTERS from frame right, walks to
    the table, stops facing Raka across it. Exactly two people
    in frame from 1.0s on. Camera slow smooth dolly push-in.
    At 2.5s, at the EXACT MOMENT Dimas stops, Dimas looks ONLY
    at Raka's eyes, never at camera, and says in Indonesian:
    "Pak Raka, saya datang tepat jam sembilan." Raka mouth
    closed and still, jaw not moving, eyes locked on Dimas.
  [5.0-10.0s BEAT 2] Raka gestures to the empty chair. Dimas
    sits down slowly and sets the brown folder on the table;
    only AFTER the folder touches the table does Raka speak.
    Camera gentle handheld with micro-movement. Raka looks
    ONLY at Dimas's eyes, never at camera, and says in
    Indonesian: "Duduk, Dimas. Interview-nya mulai sekarang
    juga." Dimas mouth closed and still, eyes on Raka. Then
    Raka slides the labeled package across the table; it stops
    in front of Dimas and stays there.
  [10.0-15.0s BEAT 3] Dimas looks down at the stopped package,
    touches its edge with two fingers without lifting it, then
    looks back up at Raka, half-laughing in disbelief, gold
    watch catching the window light; only after his hand leaves
    the package does he speak. Camera smooth lateral track to
    the left. Dimas looks ONLY at Raka's eyes, never at camera,
    and says in Indonesian: "Saya melamar jadi manajer, Pak
    Raka." Raka mouth closed and still, calm, slight nod.
  [15.0-20.0s BEAT 4] Raka, 28, Indonesian courier, bright
    orange jacket, short black hair, small labeled cardboard
    package now resting on the table, leans forward slightly,
    palms open on the table edge. Camera slow smooth dolly
    push-in. Raka looks ONLY at Dimas's eyes, never at camera,
    and says in Indonesian: "Manajer saya mulai dari kurir,
    Dimas." Dimas mouth closed and still, smile fading, eyes
    dropping to the package then back to Raka.
  [20.0-25.0s BEAT 5] At 20.0s one clean cut to reverse angle
    on Dimas, same axis, eyeline unchanged. Raka takes out his
    phone and shows the low battery screen toward Dimas without
    covering his own face; only when the screen lights up does
    he speak. Raka looks ONLY at Dimas's eyes, never at camera,
    and says in Indonesian: "Permisi, Dimas. Boleh numpang
    ngecas sebentar?" Dimas freezes one breath, mouth closed
    and still, then reaches for the charging cable on the
    table and plugs it in himself, eyes on Raka; the phone
    screen brightens as it starts charging.
  [25.0-30.0s BEAT 6] Dimas, 30, Indonesian office man, navy
    suit, large gold watch, brown application folder, sits
    back, waiting, both hands resting on the folder. Camera
    slow smooth dolly push-in toward Dimas. Raka looks ONLY at
    Dimas's eyes, never at camera, and says in Indonesian:
    "Kamu diterima, Dimas. Tapi ada satu syarat." Dimas mouth
    closed and still. The rest of the beat is Dimas's expanding
    reaction, however early the line lands: relief first, then
    worry, breathing visible, folder lowering slowly to the
    table, eyes flicking to the package and back to Raka; hold
    this reaction, never empty, and end abruptly at exactly
    30.0s mid-breath. Exactly 30 seconds total; angle changes
    only at beat boundaries, at most twice.
[7 TEXT & COUNT LOCK] No readable text, numbers, logos, or
  watermarks generated anywhere. Exactly two people from 1.0s
  to 30.0s; exactly one package; exactly one folder.
[8 CONTINUITY & ABSENCE LOCK] Starts the morning after Part 1,
  same cafe, same table, Raka now seated on the window side.
  Ends on Dimas's reaction face; the package stays on the
  table, the phone stays plugged in, for the next take.
[9 AUDIO LOCK] Native Indonesian dialogue, exactly the six
  locked lines above, in order, no extra speech. Cafe ambience
  under dialogue. No narrator, no music, no subtitles in the
  raw take. Lip-sync locked, energetic pace, continuous sound,
  no pauses.
```

Yang membuat contoh ini patuh 20.3 (termasuk amendemen pilot
2026-12-17): durasi + mode coverage dinyatakan di blok [1] dan
diulang di akhir timeline; satu-satunya ganti sudut direncanakan
di batas beat 20,0 dtk, sumbu sama (20.3.5); frasa kunci Raka
diulang verbatim beat 1 dan 4, Dimas di beat 6; count lock
diulang di beat 1; entrance hanya di beat 1 dengan larangan
kehadiran sebelum 1,0 dtk; enam baris, satu per beat, nama
lawan 6/6, eyeline + larangan kamera + mulut non-pembicara
diulang tiap beat dialog; urutan baris dikunci beat aksi fisik
(folder menyentuh meja, paket berhenti, tangan lepas dari
paket, layar HP menyala) bukan detik mutlak (20.3.3); stimulus
tengah beat ada (bel pintu, paket meluncur, jam menangkap
cahaya, senyum memudar, kabel dicolok, folder menurun); beat
penutup adalah reaksi Dimas yang mengembang mengisi ekor
pergeseran awal, tidak pernah kosong >3 detik (20.3.4).

### 20.5 QC take panjang (gerbang wajib, per take mentah)

QC klip 10 detik (Bagian 3.6, 12.7, 16.5, 19.4) tetap berlaku;
take 30 detik menambah pemeriksaan berikut pada take mentah,
sebelum musik/subtitle. Semua angka dicatat di laporan QC.

1. **Durasi dan format:** ffprobe wajib menunjukkan 30,0 ±0,5
   detik, resolusi brief (baku 720×1280), fps konsisten proyek.
   Durasi meleset di luar ±0,5 detik = MAYOR tercatat; take
   yang kembali ±10 detik padahal diminta 30 = FATAL format,
   jangan dirakit sebagai take 30.
2. **Frame check detik 1/5/10/15/20/25/29** + frame tepat pada
   detik kata kunci tiap baris dialog + frame 1 fps untuk
   entrance/eyeline/mulut (Bagian 19.4). Checklist Bagian 3.6
   dan 16.5 berlaku di semua frame contoh.
3. **Perbandingan identitas awal–tengah–akhir:** frame detik
   2–5, 13–17, dan 27–29 diletakkan berdampingan (contact
   sheet tiga panel per tokoh). Wajah, umur terbaca, rambut,
   warna kostum, aksesori, dan properti di tangan harus sama
   di ketiga panel. Drift yang hanya muncul di panel akhir
   adalah kegagalan khas take panjang (20.7) dan dinilai
   FATAL untuk take kunci, MAYOR tercatat untuk take
   penghubung dengan alasan tertulis.
4. **Transkrip dialog per segmen 10 detik:** transkrip
   faster-whisper dengan `initial_prompt` nama tokoh, dinilai
   per segmen 0–10 / 10–20 / 20–30 detik. Tiap segmen wajib
   memuat baris yang direncanakan untuk beat-nya; baris
   hilang, negasi hilang, kalimat kunci berubah makna, atau
   baris berpindah segmen melewati batas beat berikutnya =
   FATAL. Awal baris bergeser lebih awal sampai 2,5 detik dari
   grid adalah perilaku normal terverifikasi pilot dua tokoh
   (20.3.3), bukan kegagalan, selama urutan baris, pembicara,
   dan pemicu visualnya benar; yang dinilai adalah urutan dan
   segmennya, bukan detik mutlaknya.
5. **Deteksi potongan adegan:** scene detection (threshold
   0,4, seperti uji 20.0 dan pilot) dinilai mengikuti mode
   kamera yang direncanakan (20.3.5). Mode coverage internal:
   cut di batas beat (±0,5 detik) sesuai rencana, maks 2,
   sumbu/eyeline tidak melompat = **lulus bersyarat tercatat**
   (detik cut dicatat di laporan QC, bukan disembunyikan);
   cut di tengah beat atau di tengah baris dialog = MAYOR;
   cut yang menghilangkan peristiwa (entrance/dialog
   terpotong) = FATAL. Mode take kontinu harfiah: wajib 0 cut;
   cut apa pun = MAYOR tercatat, FATAL bila peristiwa hilang.
   Pilot sendiri menghasilkan 2 cut internal (21,0 dan
   24,125 dtk) yang koheren — itulah dasar aturan ini.
6. **Entrance/eyeline/mulut per beat:** detik masuk tiap tokoh
   = cue ±0,5 detik; nol tokoh sebelum cue-nya di semua frame
   1 fps; eyeline tiap baris ke lawan bernama; mulut yang
   bergerak hanya milik pembicara baris itu, termasuk beat
   5–6 (speaker lock paling sering runtuh di akhir take).
7. **Anti-freeze dan stimulus:** nol freeze >0,5 detik di luar
   beat penutup cliffhanger yang dirancang; stimulus tengah
   beat terbaca di frame contoh; kamera tidak kehilangan
   tokoh dominan lebih dari 1 detik; ekor sesudah baris
   terakhir tidak kosong >3 detik (pergeseran awal dialog,
   20.3.3 butir 3) — reaksi penutup harus tetap bergerak.
8. **QC otomatis satu pintu:**
   - Take mentah 30 detik: `tools/qc_video.py --genre drama
     --expect-duration 30 --expect-res 720x1280
     --segment-seconds 5` — enam segmen 5 detik sejajar enam
     beat, untuk menemukan beat yang level/sunyinya jatuh.
     Segmen reaksi tanpa dialog dinilai dari sunyi dan frame,
     bukan mean volume semata; catat sebagai peringatan
     berangka, bukan gagal mix.
   - Final rakitan: `--segment-seconds 10` dan ambang gerbang
     lama (AGENTS.md Bagian 5) tetap berlaku penuh.
   - Genre selain drama memakai `--genre` proyeknya; ambang
     segmen mengikuti tabel gerbang, bukan dilonggarkan karena
     take panjang.

Keputusan: FATAL = durasi kembali ±10 detik, baris/negasi
hilang, mulut salah tokoh, entrance salah waktu, tokoh
hilang-muncul, identitas panel akhir berubah tokoh, cut
menghilangkan peristiwa. MAYOR = drift ringan panel akhir
pada take penghubung, cut di tengah beat/dialog tanpa
peristiwa hilang, cut apa pun pada take kontinu harfiah,
ekor kosong >3 detik sesudah baris terakhir, durasi meleset
±0,5–1 detik yang bisa di-trim bersih. Lulus bersyarat
tercatat = cut coverage di batas beat sesuai rencana dan
pergeseran awal dialog ≤2,5 detik dengan urutan benar.
Retake take panjang selalu menyederhanakan staging beat yang
gagal (kurangi baris, pisah shot di batas beat, entrance
dipindah ke beat 1), bukan prompt sama diulang.

### 20.6 Gerbang janji: pilot take 30 detik dua tokoh

Mengikat skill `gerbang-janji-produksi-video` untuk format
take panjang.

**Status gerbang (amendemen lanjutan 2026-12-17): TERPENUHI**
untuk arsitektur micro-drama dialog-led dua tokoh (2 tokoh
siluet berbeda, maks 6 baris/take, 1 lokasi, coverage internal
diterima). Pilot adegan interview Raka–Dimas lolos QC 20.5
dengan bukti angka di 20.0 (30,000 dtk; identitas +
speaker-lock penuh; dialog 6/6; 2 cut internal koheren di
21,0/24,125 dtk dinilai lulus bersyarat tercatat; pergeseran
awal dialog ≤2,5 dtk normal terverifikasi). Format 2×30
karena itu boleh dijanjikan dan diproduksi **sebagai opsi pilihan
eksplisit pemilik** untuk seri dengan arsitektur yang sama tanpa
pilot ulang; baku micro-drama tetap 6×10. Aturan di bawah
tetap mengikat untuk pilot ulang (butir 4) dan genre/arsitektur
baru.

1. **Pilot wajib sebelum berjanji format 2×30 untuk arsitektur
   baru.** Pilot adalah
   take 30 detik tersulit proyek itu: dua tokoh, dialog
   terpadat (6 baris), entrance bila ada, beat penutup
   cliffhanger bila itu formatnya. Pilot digenerate dan
   di-QC penuh 20.5 sebelum batch take berikutnya dijanjikan
   atau digenerate.
2. **Pilot lolos** (semua gerbang 20.5 hijau, atau kuning
   dengan peringatan berangka yang diterima pemilik): pilot
   menjadi take produksi, format 2×30 sah untuk proyek dan
   seri itu sebagai opsi yang dipilih pemilik, sisa kuota
   dialokasikan per 20.2.
3. **Pilot gagal speaker-lock/identitas** setelah satu retake
   staging disederhanakan: **fallback jujur ke 6 klip × 10
   detik** untuk episode itu, dilaporkan di laporan pertama
   sesudah kegagalan beserta detik buktinya — bukan disembunyikan
   sampai pengiriman. Take 30 detik tetap boleh dipakai untuk
   beat satu tokoh/aksi kontinu proyek yang sama (tabel 20.1).
4. Pilot ulang wajib bila genre, tokoh (jumlah/siluet/lokasi),
   atau kepadatan dialog berubah material dari arsitektur yang
   sudah terverifikasi (mis. 3 tokoh, >6 baris/30 dtk, take
   kontinu harfiah dua tokoh, transformasi di dalam take 30);
   seri yang sama dengan arsitektur pilot yang sudah lolos
   tidak mengulang pilot tiap episode.
5. Generator menolak pilot ulang (403/kuota): aturan gerbang
   janji lama berlaku penuh — berhenti, laporkan teks error
   persis, jangan mengulang permintaan sama pada giliran yang
   sama, jangan menjanjikan format arsitektur baru sebelum
   pilot ulangnya benar-benar jadi dan terverifikasi file-nya.
   Format 2×30 arsitektur terverifikasi yang dipilih pemilik tidak
   ikut tertahan oleh penolakan pilot arsitektur lain.

### 20.7 Katalog kegagalan khas take panjang

Ditandai jujur mana yang terverifikasi dan mana antisipasi.
Butir antisipasi yang terbukti terjadi di produksi wajib
dipindah statusnya menjadi terverifikasi dengan bukti detik.

**Terverifikasi dari uji + pilot 2026-12-17 (20.0):**
1. **Jangkar dialog adalah jendela yang bergeser awal.**
   Satu tokoh: awal baris ±1 detik dari target (3,9/14,1/23,8
   dari 5/15/25). Dua tokoh 6 baris: bergeser lebih awal
   sampai ±2,5 detik (baris 3 mulai 7,5 dari target 10; baris
   6 mulai 22,35 dari target 25, ekor panjang). → Urutan +
   pemicu visual + beat aksi pengunci yang dikunci, bukan
   detik mutlak; baris penting tidak menuntut presisi <2,5
   detik; beat penutup mengembang mengisi ekor (20.3.3,
   20.3.4); beat presisi <1 detik tetap klip 10 detik (20.1).
2. **Durasi 30,000 detik tercapai** pada uji satu tokoh dan
   pilot dua tokoh dengan kalimat durasi eksplisit di prompt.
   → Kalimat durasi wajib di blok [1] dan penutup timeline
   (20.3); QC tetap membuktikan dengan ffprobe + scene
   detection (20.5), tidak dipercaya dari prompt saja.
3. **Identitas + speaker-lock dua tokoh bertahan 30 detik
   penuh.** Pilot: jaket oranye vs jas navy + jam emas
   konsisten detik 1→29,5, wajah tidak tertukar, dialog 6/6
   baris urutan/pembicara benar, maks 2 tokoh, nol tatap
   kamera, tanpa freeze ≥2 detik. Drift beat akhir dan
   dialog tertukar beat 5–6 **tidak terjadi** pada pilot ini
   (siluet sangat berbeda + nama lawan 6/6 + pengulangan
   identitas). → Format 2×30 resmi (20.6); mitigasi drift/
   speaker tetap wajib dipasang karena satu pilot bukan
   jaminan semua seri, dan pilot ulang berlaku untuk
   arsitektur baru (20.6 butir 4).
4. **Model menyisipkan ganti sudut internal sendiri.** Pilot:
   2 transisi di 21,0 dan 24,125 detik (reverse/over-shoulder)
   alih-alih push-in kontinu, koheren sebagai coverage hasil
   edit. → Coverage internal diterima sebagai fitur default
   dialog dua tokoh dengan batas maks 2 cut di batas beat,
   sumbu tidak melompat; take kontinu harfiah wajib larangan
   eksplisit ganti sudut (20.3.5); QC menilai cut per mode
   rencana (20.5.5).

**Antisipasi (belum terverifikasi, mitigasi sudah dipasang):**
5. **Drift identitas di beat akhir pada seri/tokoh lain**
   (tidak terjadi di pilot; risiko naik bila siluet mirip
   atau kostum tidak kontras). → Pengulangan identitas
   verbatim awal–tengah–akhir (20.3.2) + panel perbandingan
   QC (20.5.3) + pilot ulang arsitektur baru (20.6 butir 4).
6. **Dialog tertukar / mulut salah tokoh** pada kepadatan
   >6 baris atau 3 tokoh (di luar arsitektur terverifikasi).
   → Nama lawan 6/6 baris, eyeline dan mulut non-pembicara
   diulang per beat (20.3.1), QC mulut eksplisit beat akhir
   (20.5.6), pilot ulang + fallback 20.6.
7. **Freeze atau stimulus mati di tengah take** (beat 3–4
   terasa menunggu; pilot bersih dari freeze ≥2 detik, beat
   kosong pendek tetap mungkin). → Stimulus awal + tengah
   tiap beat (20.3.1 butir 6), QC anti-freeze per beat
   (20.5.7).
8. **Kamera kehilangan tokoh** pada tracking/push-in panjang
   atau sumbu terlompati oleh cut coverage internal. → Satu
   gerakan per beat berarah eksplisit, sumbu dikunci di blok
   [4] dan dinyatakan ulang pada cut terencana (20.3.5), QC
   frame contoh (20.5.2, 20.5.7).
9. **Tokoh kedua muncul sebelum cue** di dalam take panjang
   (buram di latar beat awal). → Entrance hanya beat 1/batas
   beat + larangan kehadiran diulang di beat sebelumnya
   (20.3.1 butir 7), frame 1 fps membuktikan (20.5.6).
10. **Properti teleport/berduplikasi antar-beat** (paket
    kembali ke tangan, folder ganda). → Arah gerak properti
    satu arah di blok [3], keadaan diulang di beat perubahan,
    panel identitas ikut memeriksa properti (20.5.3).
11. **Durasi meleset dari 30** (kembali ±10 detik, atau
    27/33 detik). → Kalimat durasi ganda di prompt, ffprobe
    gerbang pertama QC (20.5.1), trim hanya untuk meleset
    kecil yang bersih.
12. **Baris dialog menumpuk / ekor kosong** karena pergeseran
    awal tidak diantisipasi: baris selesai jauh sebelum beat
    penutup dan sisa take diam. → Beat aksi pengunci
    antarbaris + beat penutup mengembang (20.3.3, 20.3.4),
    satu baris per beat tanpa kecuali (20.3.1 butir 2),
    transkrip per segmen menangkap perpindahan baris
    (20.5.4), ekor kosong >3 detik = MAYOR (20.5.7).

## LAMPIRAN PELAJARAN SERIAL PAHLAWAN (Ep.2–Ep.4, bertanggal)

Ruang lingkup: pelajaran serial Sang Pahlawan saja, kecuali butir yang
dinyatakan berlaku semua genre. Lampiran ini lapis 5 presedensi;
aturan berlaku ada di Kontrak pemakaian, matriks genre, dan skill
`serial-pahlawan`.

### Pelajaran Ep.2 — anti-pengulangan (2026-12-17) [serial]
- Loudness dinormalisasi per klip ke target −14,0 LUFS (rentang
  final −16,0..−12,0, true peak maks −1,0 dBTP) SEBELUM rakit;
  rentang Ep.2 selisih 10,9 LUFS dan true peak positif adalah
  kegagalan standar.
- QC wajib tiga lapis: frame (identitas/peran/pembicara),
  transkrip kata-per-kata, terukur (indeks gerak + loudness).
  [Berlaku semua genre.]
- Standar rilis serial: watermark kanan bawah semi-transparan
  hanya dari `project.brand` proyek (default inti brand null =
  tanpa watermark/kredit/promosi pemilik), kartu kredit 3,5
  detik bila brand/kredit proyek ada, thumbnail teks
  deterministik,
  caption tanpa placeholder, paket posting judul/deskripsi/
  hashtag/komentar tersemat.
- Media besar (klip/rakitan MP4) tidak masuk repo skill;
  yang di-commit naskah, manifest, prompt pack, sheet, QC
  ringkas, dan analisis. [Berlaku semua genre.]

### Daya tarik rilis (2026-12-17) [serial]
- Thumbnail: satu pertanyaan besar, kontras ukuran ekstrem,
  orb/wajah/senjata sebagai titik fokus, terbaca ukuran ponsel.
- Paket posting lengkap sebelum publish: judul, deskripsi,
  hashtag maks 6, komentar tersemat tautan, jadwal berikutnya.
- Edit: loudness per klip, watermark, kredit, cek frame
  pertama dan terakhir tiap klip sebelum rakit.
- Ukur hasil: indeks gerak, loudness, transkrip; catat
  bottleneck tiap episode dan ubah jadi aturan skill.

### Pelajaran Ep.3 — rakit concat & loudness (2026-12-18) [serial; teknik concat berlaku semua genre]
Concat demuxer ffmpeg atas klip AAC hasil generate menimbulkan
error decoder AAC beruntun dan audio rusak. Rakit wajib
`filter_complex concat` dengan `aresample=48000` per klip.
Loudnorm TP=-1 masih overshoot sesudah encode AAC (max_volume
0,0 dB terukur): sesudah encode wajib ukur ulang volumedetect,
terapkan limiter + trim volume, ukur lagi sampai true peak
≤-1 dBTP terbukti di file final, bukan di filter.

### Pelajaran Ep.4 — skala layar lebar di rasio 4:5 (2026-12-18) [serial saja]
Vonis pemilik: tokoh terlalu besar, medan terpotong, tidak
terasa film layar lebar. Prompt "wide cinematic" saja tidak
cukup; generator membuka dekat di beat emosional. Baku baru:

- Anggaran shot per episode: >=60% beat lebar (tokoh <=30%
  tinggi frame), <=25% wide-medium (<=45%), <=15% close-up/
  insert. Close-up adalah bumbu, bukan makanan utama.
- Lingkungan 60-75% frame: foreground buram di tepi,
  midground tokoh, background medan + horizon/langit.
  Kedalaman berlapis menggantikan lebar yang tidak ada di 4:5.
- Garis diagonal medan (pematang, jembatan, gang, deretan
  lapak) menyilang frame; tokoh di sepertiga bawah/samping,
  ruang kosong di depan tokoh adalah arah tujuan cerita.
- Lensa lebar 24-35mm, kamera tracking menyamping membuka
  medan; hindari push-in ke wajah kecuali dialog penentu.
- Musuh raksasa boleh >45% hanya sebagai penguasa ruang yang
  disengaja dan dicatat; hero/sekutu/figur lemah tetap kecil
  agar medan dan ancaman terasa besar.
- Tanpa letterbox: rasa lebar dari skala dan kedalaman,
  bukan bar hitam yang membuang ruang vertikal.
- QC skala terukur per klip dari contact sheet sebelum rakit;
  dua beat non-insert berturut-turut >55% = retake klip itu.

## BAGIAN 21 — Pelajaran Ep.7: Hitung Kontak, Limiter Ingest, Safe-Zone Crop (2026-12-18, P0+P1)

Bukti Ep.7: kontak Hero Kilat 6–9/klip tidak pernah terhitung
karena QC hanya contact sheet 1 fps; true peak gagal di 5/12 klip
(terparah +3,24 dBTP) dan baru diperbaiki di mix final; generator
menghasilkan 720×960 (3:4) yang di-crop tengah ke 720×900 (4:5)
tanpa rencana crop tertulis.

### 21.1 Protokol Hitung Kontak (wajib klip tempur berangka kontak)

- Kontak dihitung dari frame yang diekstrak pada **timestamp
  kontak terencana ±0,15 detik** per kontak (daftar kontak ada di
  manifest, mis. `contact_at_sec`), bukan dari contact sheet
  1 fps. Tiap kontak dinilai: jalur serangan, titik kontak,
  reaksi/recoil, posisi akhir terbaca.
- **Lolos:** ≥80% kontak terencana terbaca **dan** total kontak
  terbaca ≥6 untuk klip Hero Kilat/tempur berangka. Di bawah itu
  klaim angka kontak tidak boleh ditulis di laporan; catat jumlah
  terbaca sebenarnya.
- Contact sheet 1 fps hanya untuk identitas, kostum, geografi,
  dan sambungan antar-klip — bukan bukti jumlah kontak, gigitan,
  atau peristiwa di bawah 1 detik.
- `tools/motion_index.py` boleh jadi penopang deteksi gerak,
  bukan pengganti penilaian frame kontak.

### 21.2 Limiter per klip saat ingest (sebelum rakit)

- Setiap klip hasil generate, saat ingest sebelum masuk rakitan,
  diukur loudness + true peak lalu dinormalisasi dan di-limit:
  target −14 LUFS, true peak ≤ −1,5 dBTP (headroom di bawah
  ambang final ≤ −1,0 dBTP). Klip mentah true peak > 0 dBTP wajib
  limiter per klip, tidak menunggu mix final.
- Angka ingest per klip dicatat di laporan QC klip; mix final
  tetap diukur ulang utuh (gerbang final `AGENTS.md` Bagian 5 dan
  `gerbang-audio-narasi`).

### 21.3 Safe-zone crop (generator rasio beda dari target)

- Bila rasio native generator berbeda dari rasio target (mis.
  3:4 → 4:5 crop tengah), manifest wajib mencatat rencana crop
  (`crop_plan`, lihat `kompilator-narasi-prompt`) dan prompt wajib
  komposisi aman di **90% lebar tengah** frame: wajah, kontak,
  gigitan, dan properti penentu tidak diletakkan di tepi yang
  akan terpotong.
- QC dinilai pada file hasil crop, bukan take mentah.
  `tools/safe_zone_cover.py` dipakai memeriksa safe-zone sebelum
  generate/rakit.

## TRANSISI & QC BATAS ANTAR KLIP (2026-12-19)

- Transisi bervariasi per jenis batas, bukan dissolve seragam:
  se-lokasi pose mirip = dissolve 0,42 dtk easing cubic-in-out;
  ganti lokasi = fadeblack/fadewhite 0,33 dtk; aksi searah =
  smooth mengikuti arah layar. Audio acrossfade sama durasi +
  bed ambience kontinu.
- Trim handle diam berbasis motion di ujung klip, margin 0,2 dtk,
  subtitle digeser mengikuti trim/transisi.
- Color matching antar klip sebelum transisi (satu frame
  referensi episode, blend sekitar 50%), bukan per frame.
- QC batas terukur sebelum rakit: `tools/qc_batas_klip.py`
  menghitung skor PHash/DHash frame akhir N vs awal N+1 dan
  contact sheet; vonis lolos/peringatan/gagal dikalibrasi dari
  sambungan yang dinilai pemilik. Skor rendah = perbaiki staging
  atau transisi penutup, bukan dissolve lebih panjang.
- Morph bridge interpolasi frame (RIFE) hanya batas terburuk yang
  frame-nya mirip, uji satu dulu, batal bila ghosting. Dissolve
  pilihan terakhir.

## QC MODE PAHLAWAN SUPER (identitas dari bible proyek)

Canon identitas/senjata/energi mode ini milik bible proyek
masing-masing; inti universal hanya menegakkan konsistensinya
terhadap sheet + manifest proyek (pintu masuk `START-HERE.md`;
mode dialog `contract/dialog-mode.md`; bukti audio rilis
UNVERIFIABLE memblokir label final).

- Identitas: wajah, outfit, emblem, dan makeup persis sheet
  terkunci proyek dan konsisten antar-klip; penyimpangan motif/
  pakaian yang dilarang bible proyek adalah merah pada mode ini.
- Senjata: tepat satu senjata terkunci proyek
  (`project.weapon_lock.name` dari bible) pada semua frame yang
  memperlihatkan senjata, genggaman dan arah mata senjata
  konsisten dengan manifest, mata senjata tidak mengganda dan
  tidak berubah jadi senjata lain.
- Energi: inti emblem, garis energi, dan mata senjata menyala
  mengikuti tier manifest; harga kekuatan terbaca sesudah kontak;
  skala kehancuran sesuai `destruction_scale` dan ledger.
- Sambungan klip dinilai dari sumbu terlemah: identitas, kostum,
  senjata, set, dan state kerusakan.

## QC JARAK TEMPUR (2026-12-20)

Frame 1 fps adegan tempur diperiksa: zona jarak J0 sampai J4
terbaca, musuh berdekatan selalu punya penanda konflik kontak,
senjata terarah, atau kuda-kuda dan tatapan terkunci, perubahan
jarak punya sebab terlihat, dan sesudah kontak keras ada
pemisahan jarak terbaca. Frame musuh berdekatan santai seolah
tidak ada konflik adalah merah dan wajib retake atau potong.

## QC TEMPO, EFEK, DAN PENCAHAYAAN (2026-12-20)

- Tempo tiap klip sesuai kurva episode, tidak datar dan tidak
  membabi buta; kontak terbaca, recoil dan pemulihan terlihat.
- Sumber cahaya utama tiap zona konsisten arahnya, wajah terbaca
  pada frame kontak, rim light memisahkan tokoh dari latar.
- VFX punya sumber, arah, titik kontak, reaksi, dan landing;
  partikel mengikuti gravitasi dan angin; cahaya efek menerangi
  tokoh dan tanah tanpa menutup wajah atau titik kontak.
- Grade mengikuti busur cahaya episode dan tidak berubah acak
  antar-klip dalam zona yang sama.

## DIALOG MUSUH DARI JARAK JAUH (2026-12-20)

Dialog dengan musuh hanya dari jarak jauh J3 3 sampai 6 meter
atau J4 di atas 6 meter, shot wide kedua tokoh full-body dengan
celah kosong besar terbaca di antara mereka, senjata terarah dan
tatapan terkunci. Dilarang dialog musuh jarak dekat, close-up
wajah musuh berdekatan lawan, atau dua wajah musuh dalam satu
frame rapat. Musuh hanya mendekat untuk kontak tempur, sesudah
kontak wajib memisah lagi sebelum dialog berikutnya. QC frame
dialog musuh tanpa celah jarak terbaca adalah merah, retake.

## OUTFIT PENDAMPING TERKUNCI (koreksi pemilik 2026-12-20)

Outfit tiap tokoh pendamping terkunci pada sheet referensi dan
passport kostum di bible proyek. Agent dilarang mengubah potongan,
warna, atau aksesori kostum terkunci antar-klip; perubahan hanya sah
bila tertulis sebagai peristiwa cerita di bible. QC kostum wajib
membandingkan frame terhadap sheet, bukan terhadap ingatan agent.

## HADAP MUSUH DAN RANTAI KLIP (koreksi pemilik 2026-12-20)

Selama adegan konflik, tokoh utama tidak boleh membelakangi musuh.
Dada, wajah, tatapan, dan senjata selalu menghadap musuh. Mundur
hanya mundur hadap musuh atau menyamping diagonal sambil menatap
musuh, tidak berlari membelakangi musuh, tidak menoleh pergi saat
musuh mengancam. Frame tokoh utama membelakangi musuh adalah QC
merah wajib retake.

Setiap klip adalah lanjutan langsung klip berikutnya: frame akhir,
posisi tokoh, jarak tempur, kostum, luka, senjata, cahaya, dan arah
hadap klip N menjadi frame awal klip N+1 tanpa lompatan. Generate
berurutan memakai frame akhir klip sebelumnya sebagai anchor,
dilarang generate klip lepas yang posisinya tidak nyambung.
