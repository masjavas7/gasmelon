---
name: "micro-drama-sinematik"
description: "Skill mandiri produksi micro-drama sinematik vertikal ±60 detik dialog-led (mode dialog: contract/dialog-mode.md): bible seri, penulisan naskah/dialog anti-tertukar, hook 2 detik, tangga klimaks, cliffhanger spesifik, prompting 10 label [0]–[9], format baku 6 klip × 10 detik (2 take × 30 detik Bagian 16 hanya pilihan eksplisit pemilik, pilot lolos 2026-12-17), kunci identitas, entrance cue berjangkar detik, dialog face-to-face, speaker lock, pilot klip risiko terbesar, sound design ducking, subtitle kalimat utuh, dan gerbang QC transkrip mentah + frame 1 fps + qc_video. Pakai untuk membuat, merevisi, atau menilai micro-drama/short drama/drama serial pendek AI. Bukan untuk serial PAHLAWAN (pakai serial-pahlawan). Jangan pakai untuk film edukasi narasi padat, iklan narator YouTuber, komedi hewan tanpa dialog, gerak sama persis dari driving video (pakai motion-control-referensi), atau bedah aplikasi/binary (pakai reverse-engineering)."
---

# MICRO-DRAMA SINEMATIK — Skill Mandiri

> **Presedensi global (redaksi identik di semua skill):**
> keselamatan & izin pemilik > `AGENTS.md` (perilaku/routing/
> kuota/keamanan) > skill genre/episode spesifik tugas ini
> (untuk canon: state episode/master bible episode) > standar
> umum > lampiran/pelajaran bertanggal. Amendemen baru wajib
> menandai aturan lama `[DIGANTI: <pengganti + tanggal>]` atau
> menghapusnya; menumpuk aturan bertentangan tanpa penanda
> dilarang. Konflik dicatat di laporan dan aturan lebih tinggi
> dipakai; dua aturan setingkat yang bertentangan = berhenti
> dan tanya pemilik, jangan memilih sendiri.
>
> **Lampiran lingkungan pemilik (opsional, bukan hukum genre):**
> akun, tautan, watermark, preferensi biaya/format, dan
> kebiasaan perangkat pemilik hanya mengikat proyek pemilik
> atau bila brief tertulis menyebutnya; di proyek lain bagian
> itu boleh dilewati tanpa melanggar skill ini.

**Ruang lingkup:** skill ini HANYA untuk micro-drama umum NON-Sang Pahlawan: baku 6 klip × 10 dtk vertikal 9:16 (720×1280, 24 fps), 1 lokasi utama, tanpa establishing pembuka. Tugas yang menyebut Sang Pahlawan/tokoh serialnya/kelanjutan episodenya BUKAN skill ini: pakai `skills/serial-pahlawan/SKILL.md` (12×10, min 3 zona, establishing tiap zona). Dialog/tempur mengikuti sumber kanonik `skills/narasi-micro-drama/SKILL.md`; ringkasan penerapan di akhir skill ini.

## Definisi operasional bersama (ambang angka, identik di semua skill)

| Istilah | Definisi + uji |
|---|---|
| Terbaca | Penonton awam (cold viewer di bawah) menyebut tokoh, aksi, dan harga/taruhan yang dimaksud dari frame selebar 320 px dalam 2 dtk. Satu unsur salah/kosong = tidak terbaca. |
| Jelas (info/cliffhanger) | Penonton awam menyebut persis info/pertanyaan yang belum terjawab tanpa membaca bible. Hanya "menggantung/seru" = tidak jelas. |
| Baris pendek (serial/tempur) | 2–8 kata DAN ≤14 suku kata DAN estimasi ucap ≤2,0 dtk (ambang checker kompilator untuk baris tempur). Di luar salah satu ambang = bukan baris pendek. |
| Baris micro-drama non-tempur | 6–9 kata DAN ≤18 suku kata DAN estimasi ucap ≤3,0 dtk. Total ucap semua baris ≤6,5 dtk per klip 10 dtk. |
| Kontak | Frame terlihat senjata/tangan/kaki/benda menyentuh target, atau dampaknya (target terpental/berubah arah). Klip kontak nyata = ≥1 kontak + reaksi target terlihat. |
| Pertukaran (tuntas) | Satu frasa utuh: serangan → tangkis/elak/kontak → balasan → reaksi/pemulihan posisi. Kontak kecil di antaranya bukan pertukaran. Target klip keroyokan: 6 pertukaran tuntas/10 dtk. |
| Jeda napas | ≥0,8 dtk tanpa kontak, tokoh terpisah jarak/eyeline bertemu, ambience/napas terdengar. Dialog tempur hanya di jeda napas, sebelum kontak pertama, atau sesudah dampak. |
| Info baru | Fakta keinginan/aturan/harga/pengkhianatan/kelemahan/relasi yang belum diketahui penonton DAN mengubah pilihan atau taruhan. Pengulangan bervariasi bukan info baru. |
| Filler | Klip tanpa info baru DAN tanpa perubahan terukur posisi/harga/relasi. Maks 1 klip filler berturut-turut, dan filler tetap wajib mengubah posisi/harga terlihat. |
| Pilot | SATU klip risiko tertinggi menurut urutan: (1) state permanen baru, (2) dialog tersulit, (3) kontak/keroyokan terberat, (4) entrance/cliffhanger. Seri = pilih klip paling akhir. Skor tiap kandidat ditulis di manifest; pilot lolos menjadi klip produksi. |
| Cold viewer | Agent/worker yang TIDAK menulis naskah, hanya menerima kartu beat + dialog (tanpa bible). Simulasi oleh penulis sendiri tidak sah sebagai gerbang. |
| Lolos QC | Semua gerbang terukur hijau; kuning hanya sah bila peringatan + angkanya ditulis di laporan. Satu gerbang merah/FATAL = gagal QC, apa pun kesan visualnya. Vonis lolos rilis/selera tetap milik pemilik. |
| Loudness | Target rilis −14,0 ±1,0 LUFS terintegrasi, true peak ≤−1,0 dBTP. Di luar ±1,0 tetapi dalam −16..−12 LUFS = kuning (remix, kecuali pemilik menerima tertulis); di luar −16..−12 = merah. Metode: `tools/qc_video.py` dari root repo (pyloudnorm untuk LUFS, filter loudnorm ffmpeg untuk true peak). Mean volume tiap baris dialog −18..−13 dB, spread antarbaris ≤2,5 dB, ducking musik/ambience lembut 2-6 dB + EQ pocket saat dialog. |
| Kuota | Maks 6 generate video SUKSES per instruksi pemilik yang mengizinkan generate, termasuk pilot dan retake; still/keyframe tidak terhitung. "Batch 6" = kuota per instruksi, BUKAN izin generate paralel. Token agent bukan kuota video. |
| Berhenti 403 | Generator menolak (403/kuota/wilayah): berhenti mengulang permintaan yang sama pada giliran yang sama, laporkan teks error persis, jangan ganti fallback diam-diam; lanjut hanya sesudah sinyal/izin pemilik. |


Skill ini, bersama `skills/narasi-micro-drama/SKILL.md` (cerita
sebelum naskah dikunci + sumber kanonik dialog),
`skills/kompilator-narasi-prompt/SKILL.md` (manifest + checker
prompt wajib sebelum generate), dan
`skills/gerbang-audio-narasi/SKILL.md`, memproduksi satu episode
micro-drama umum ±60 detik dari brief sampai paket posting.
Presedensi mengikuti blok presedensi global di kepala skill ini.
Satuan baku 6 klip × 10 detik. Aturan produksi di sini lahir dari
kegagalan nyata terverifikasi (Warung Terakhir Ibu v1–v4,
Negatif Terakhir); lampiran pelajaran Sang Pahlawan di ekor adalah
contoh berpresedensi terendah, bukan hukum micro-drama umum.

## Kontrak pemakaian (baca sebelum apa pun)

- **Pemicu:** permintaan membuat/merevisi/menilai micro-drama,
  short drama, drama serial pendek, atau episode drama vertikal
  dialog antar-tokoh.
- **Input wajib:** brief pemilik (tema/konsep atau izin menawarkan
  konsep), durasi target, jumlah episode bila seri. Bila konsep
  belum dipilih pemilik, berhenti dan tawarkan 5 konsep bernomor;
  jangan generate sebelum pemilik memilih.
- **Keluaran wajib:** artefak narasi (`narasi-micro-drama`:
  kontrak seri, promise ledger, episode contract, kartu beat),
  bible seri tertulis, naskah final terkunci, voice bible,
  character sheet lolos gerbang gaya, shot list, manifest lolos
  checker + prompt pack hasil render (`kompilator-narasi-prompt`),
  klip AI generate nyata, laporan QC klip mentah, final ter-QC
  terukur, cover, paket posting, laporan format Bagian 13.
- **Larangan mutlak:** narator mendominasi/menjelaskan yang terlihat (maks 1 baris jembatan
  waktu per episode micro-drama umum; kartu teks bukan narator);
  substitusi slideshow/motion-comic untuk video generate; tiga
  wajah aktif satu frame dialog; tokoh muncul sebelum cue masuknya;
  dialog menatap kamera; subtitle bertentangan audio terucap;
  mengulang generate yang ditolak 403 pada giliran yang sama;
  klaim "setara referensi/film mahal" sebelum pemilik menilai;
  unggah bahan pemilik atau rute berbayar/berakun tanpa izin
  eksplisit yang menyebut layanan dan bahannya.
- **Gerbang lolos/gagal:** tabel Bagian 12. Satu gerbang merah
  (FATAL) = tidak lolos; retake staging lebih sederhana atau mix
  ulang, bukan kirim. "Lolos dengan peringatan" hanya sah bila
  tiap peringatan disebut beserta angkanya di laporan.
- **Kuota:** maks 6 generate video SUKSES per instruksi pemilik yang mengizinkan generate,
  termasuk pilot dan retake; still/keyframe tidak terhitung.
  Satu episode 60 detik = 6 klip × 10 detik; pilot adalah salah
  satu dari 6 klip itu dan lolos menjadi klip produksi, retake
  menggeser klip terakhir ke pesan berikutnya. "Batch" = kuota
  per pesan, bukan generate paralel: klip dependen (state_in
  bergantung klip sebelumnya) digenerate berurutan rantai frame,
  tidak diparalelkan. Hitungan kuota ditulis di dry-run. Format alternatif 2 take × 30 detik
  (Bagian 16 skill ini, amendemen 2026-12-17) = 2 generate produksi +
  cadangan retake; pilot dua tokohnya sudah lolos 2026-12-17
  (`skills/standar-produksi-video/SKILL.md` Bagian 20.0/20.6), pilot ulang hanya untuk genre,
  tokoh, atau kepadatan dialog baru; fallback-nya tetap 6×10. Token agent (bahan kerja
  berpikir/tools) BUKAN kuota generator video; keduanya terpisah
  dan token tidak bisa ditukar menjadi kuota video.

## 1. Definisi operasional (makna tunggal)

- **Micro-drama sinematik (ruang lingkup skill ini):** episode
  umum non-Sang Pahlawan vertikal 9:16 ±60 detik (720×1280, 24 fps),
  SATU lokasi utama berdandan penuh, pemeran tetap berpakaian
  terkunci, satu properti petunjuk berulang, dialog antar-tokoh
  sebagai penggerak cerita (mode native|voiceover|hybrid menurut
  contract/dialog-mode.md — fotorealistik default aman voiceover), dibuka di tengah konflik
  tanpa establishing shot, ditutup cliffhanger. Aturan zona/
  establishing serial Sang Pahlawan tidak berlaku di sini, dan
  sebaliknya.
- **Dialog-led:** cerita bergerak lewat ucapan dan reaksi wajah.
  Mode dialog ditentukan
  [contract/dialog-mode.md](../../contract/dialog-mode.md), bukan
  diasumsikan native. Narator/TTS tempelan di atas dialog native
  dilarang (suara ganda); TTS hanya klip terbukti kosong/salah kata
  + exception pemilik di `audio_ledger`, dan tidak pernah
  menceritakan apa yang sudah terlihat di frame.
- **Hook:** gambar konflik/ancaman sudah terjadi pada frame
  pertama, pertanyaan terbaca ≤2 dtk; dialog hook (tuduhan/
  keputusan/pertanyaan yang mengubah hubungan) boleh menyusul
  detik 2–4 dan wajib lulus 5 pintu. Bukan salam/basa-basi,
  bukan dialog penjelasan tanpa gambar konflik. Angka resmi
  2 dtk, bukan 3.
- **Tangga klimaks:** tiap klip menaikkan taruhan satu tingkat yang
  bisa disebutkan (keputusan → rahasia lama → bukti angka →
  tuduhan → pengakuan → pengungkapan). Klip yang taruhannya sama
  dengan klip sebelumnya adalah klip mati; tulis ulang.
- **Cliffhanger jelas:** pertanyaan spesifik yang penonton bisa
  sebutkan persis apa yang belum terjawab (siapa pengirimnya, apa
  isi suratnya), ditujukan ke lawan bicara yang TERLIHAT di frame,
  dipotong mendadak di wajah reaksi. Cliffhanger yang hanya
  "menggantung" tanpa pertanyaan terbaca = gagal.
- **Face-to-face:** pembicara menatap mata lawan bicara yang
  terlihat (atau over-shoulder-nya), eyeline bertemu pada sumbu
  adegan yang sama, tidak pernah menatap kamera saat bicara ke
  tokoh lain.
- **Klip mentah:** hasil generate sebelum musik, subtitle, grade.
  Semua QC dialog/identitas/entrance dilakukan pada klip mentah.
- **Film mahal:** lulus daftar periksa Bagian 6 skill ini; bukan klaim yang
  boleh diucapkan sebelum pemilik menilai hasilnya.
- **Pemilik:** satu-satunya yang berhak menyatakan hasil lolos atau
  setara referensi. Agent melaporkan bukti, bukan vonis selera.

## 2. Tim multi-ahli dan fase wajib

Satu agent memakai banyak topi ahli secara berurutan; keluaran tiap
topi tertulis di bible sebelum fase berikutnya. Fase tidak
dilompati; kegagalan dikembalikan ke topi pemilik fase itu, bukan
ditambal di editing.

| Fase | Topi | Keluaran tertulis wajib |
|---|---|---|
| 0 | Produser/showrunner | Brief: genre, durasi, penonton, tolok ukur referensi, batas kuota |
| 1 | Sutradara + penulis | Director's statement, peta emosi per klip, naskah final terkunci |
| 2 | Casting/character designer + production designer | Character sheet lolos QC, bible set/palet/properti |
| 3 | DOP | Shot list: ukuran shot, lensa, gerak kamera, cahaya, sumbu/eyeline per klip |
| 4 | Prompt engineer | Prompt pack 10 label [0]–[9] per klip, siap generate |
| 5 | Generate + QC director | Pilot klip tersulit lolos, lalu batch; QC klip mentah per klip |
| 6 | Editor + colorist + sound designer | Fine cut, grade satu resep, musik ducking, subtitle ikut audio |
| 7 | QC director | Gerbang final terukur Bagian 12, laporan angka |
| 8 | Distributor | Cover hook, paket posting, pengiriman + laporan Bagian 13 |

Laporan progres selama produksi menyebut fase sekarang, yang
selesai, dan hambatan nyata; pemilik tidak boleh sampai menagih
"laporkan". Perintah singkat "lanjut/generate" berarti kerjakan
batch yang sudah disetujui secara otonom. Perintah "pelajari dulu"
berarti berhenti di fase yang diminta.

## 3. Bible seri (sebelum naskah episode pertama)

Tulis dan kunci sebelum generate pertama:

1. **Premis satu kalimat** + tujuan protagonis + luka/rahasia inti.
2. **Outline 3–4 episode:** beat tiap episode, twist, cliffhanger,
   dan payoff yang ditagih episode berikut. Pemilik menyetujui
   outline sebelum lanjut.
3. **Pemeran tetap:** nama, umur, peran, hubungan, kata khas bicara
   (Bagian 4.4), dan kunci visual mencolok (Bagian 5).
4. **Satu lokasi utama** berdandan penuh + denah sumbu adegan
   (siapa di sisi meja/etalase mana, pintu di mana, kamera di sisi
   mana) — denah ini mengikat semua klip.
5. **Satu properti petunjuk berulang** terbaca di frame kecil
   (amplop tebal, buku bersampul hitam berkaret merah, negatif
   foto), dengan arah gerak satu arah: tertutup → terbuka, tidak
   pernah diulang mundur.
6. **Palet terkunci 2–3 warna dominan** + resep grade + gaya visual
   satu pilihan (fotorealistik sinematik ATAU flat 2D; tidak
   dicampur dalam satu seri).
7. **Aturan dunia** yang tidak boleh dilanggar antar-episode
   (siapa tahu apa, sejak kapan, benda milik siapa).

Satu variabel berubah per episode; wajah, kostum, lokasi, dan palet
tidak diganti di tengah seri tanpa keputusan pemilik.

## 4. Keahlian penulisan naskah, dialog, dan narasi

### 4.1 Struktur episode 60 detik (6 klip × 10 detik, atau 2 take × 30 detik Bagian 16)

- **Klip 1 — Hook (0–2 dtk konflik):** episode dibuka di tengah
  konflik; kalimat pertama mengubah hubungan. Contoh terverifikasi:
  "Bu! Hari ini warung ini kujual!"
- **Klip 2–5 — Tangga klimaks:** tiap klip satu kalimat kunci yang
  mengubah hubungan (tuduhan, bantahan, pengakuan, bukti), diikuti
  reaksi wajah 1–2 detik. Twist minimal satu per episode, idealnya
  taruhan naik tiap klip.
- **Klip 6 — Pengungkapan + cliffhanger:** fakta baru membalik
  makna klip sebelumnya, lalu pertanyaan spesifik belum terjawab,
  potong mendadak di wajah reaksi tokoh yang dituju.
- Uji kausalitas antar-klip: harus muat kata "tetapi" atau "karena
  itu". Klip yang hanya "lalu kemudian" tanpa sebab-akibat ditulis
  ulang.

### 4.2 Arsitektur dialog per klip

- Tiap klip 10 detik micro-drama non-tempur berisi **tepat dua
  baris dialog bertukar** (6–9 kata, ≤18 suku kata, estimasi
  ≤3,0 dtk per baris) + reaksi wajah di antara/sesudahnya,
  kecuali klip reaksi tanpa dialog yang ditandai eksplisit di
  kartu beat. Aturan "tepat dua baris" ini HANYA untuk
  micro-drama umum non-tempur; klip serial/tempur memakai
  1–2 baris pendek 2–8 kata (sumber kanonik
  `skills/narasi-micro-drama/SKILL.md`). Tiap baris wajib lulus
  uji 5 pintu; "Antre. Satu-satu." dilarang pemilik.
  Satu pembicara dominan per klip; baris kedua lebih pendek dari
  lawan bicara. Dua baris panjang bergantian dalam satu shot tiga
  orang adalah pola terlarang.
- Dialog diucapkan **sambil bergerak** (melangkah, meletakkan
  properti, berbalik), bukan berpose; mulut terlihat dalam profil/
  tiga-perempat sambil menghadap lawan bicara.
- Kalimat kunci tidak diucapkan pada detik yang sama dengan langkah
  pertama tokoh yang baru masuk; beri 0,5–1 detik reaksi agar
  penonton membaca siapa datang dan kenapa penting.
- Tokoh bisu dalam satu klip ditandai eksplisit di naskah dan
  prompt: tidak bicara, mulut tertutup terlihat, atau tidak ada di
  frame sama sekali (lebih aman: tidak ada).

### 4.3 Narasi (hampir selalu nol)

- Default: **nol narator penjelas**. Narasi yang menjelaskan gambar
  adalah kegagalan v1 yang membunuh akting. (Mode voiceover dari
  contract/dialog-mode.md bukan narator penjelas: itu jalur dialog
  tokoh di finishing, mulut dalam frame tertutup.)
- Pengecualian tunggal: jembatan waktu/tempat yang tidak bisa
  dimainkan dialog, maks 1 baris per episode, ditulis sebagai
  baris tersendiri di naskah dan diukur durasinya sebelum mix.
- Narasi tidak pernah membocorkan cliffhanger ("Oleh siapa?
  Episode dua") dan tidak pernah menutup episode; episode berhenti
  di wajah tokoh.

### 4.4 Dialog anti-tertukar (penonton dan generator)

Kegagalan v2/v3: tokoh dan dialog tertukar karena dua pria rambut
pendek mirip, tiga wajah satu frame, nama jarang disebut. Hukumnya:

1. **Nama disebut di baris kunci** (baris yang lulus 5 pintu) — target minimal separuh baris
   menyebut nama lawan bicara ("Rian, amplop ini sebenarnya
   untukmu.").
2. **Kata khas per tokoh** konsisten: sapaan, panggilan, dan
   register bahasa berbeda (ibu memakai "Nak", anak membuka dengan
   "Bu", orang luar memakai nama lengkap + gelar). Penonton harus
   bisa menebak pembicara dari teks saja.
3. **Pasangan baris beda jenis kalimat:** pertanyaan dijawab
   pernyataan, tuduhan dijawab bantahan/pengakuan; dua baris
   berstruktur mirip dalam satu klip mudah tercampur generator.
4. **Hindari negasi rawan pada kalimat kunci.** Negasi yang hilang
   membalik makna (terverifikasi: "tidak pernah" hilang di v2).
   Bila negasi wajib, letakkan di awal baris dan verifikasi di
   transkrip mentah; subtitle tidak boleh memulihkan negasi yang
   tidak terucap.
5. **Nama tokoh mudah diucapkan generator** dan dicek pengucapannya
   di pilot; nama yang terdengar berubah (mis. terdengar nama lain
   oleh transkrip) diganti atau dieja ulang di prompt dialog.
6. Dialog final **terkunci kata-per-kata** sebelum prompt pack;
   prompt engineer tidak menambah keputusan cerita baru.

### 4.5 Subtitle naskah

- Subtitle **semua baris terucap, kalimat utuh**, di semua versi
  distribusi; kapital awal, putih outline hitam. Zona aman
  dinyatakan persen agar berlaku semua rasio: teks pada 72–88%
  tinggi frame, margin kiri/kanan ≥6% lebar, maks 2 baris/cue,
  tidak menutupi wajah/watermark/zona platform.
- Teks subtitle berasal dari dialog yang **benar-benar terucap**
  (transkrip klip mentah), bukan naskah bila keduanya beda. Bila
  kalimat kunci meleset makna, klip di-retake — bukan subtitle
  yang mengarang.
- Maks 2 baris per cue, cue minimal 1 detik, potong di batas frasa.
  Lolos: cakupan token ≥95%, offset median ≤0,35 dtk, nol cue
  <1 dtk; di bawah itu subtitle belum lolos, bukan sekadar
  "dilaporkan".


## 5. Casting dan kunci identitas anti-tertukar

1. **Character sheet adalah gerbang gaya.** Generate sheet per
   tokoh (tampak depan + profil kiri/kanan untuk jangkar eyeline),
   periksa visual, kunci sebelum klip pertama. Sheet gagal gaya =
   berhenti, perbaiki sheet, jangan generate klip.
2. **Siluet tidak mungkin tertukar.** Antar-tokoh wajib beda
   mencolok pada minimal tiga sumbu: rambut/penutup kepala, warna
   kostum dominan, usia/postur, aksesori unik. Contoh terverifikasi
   v4: ibu hijab mustard + kacamata leher; pria tua cepak beruban
   berkumis tebal berjas hitam; anak gondrong sebahu berflanel
   merah kotak besar. Dua tokoh "pria rambut pendek jaket gelap"
   adalah desain gagal.
3. **Kostum berlapis dan bertekstur**, bukan kaos polos generik;
   warna kostum masuk palet terkunci dan tidak berubah antar-klip.
4. **Kunci verbatim per tokoh** ditulis sekali di bible dan disalin
   persis ke setiap prompt, tidak pernah diparafrase: umur, rambut,
   wajah, kostum, aksesori, properti yang selalu dibawa.
5. Varian wajah dipilih pemilik bila ada pilihan; sesudah dipilih,
   wajah tidak diganti di tengah seri.
6. Posisi kiri/kanan hanya relatif terhadap **sumbu adegan**
   (Bagian 7), bukan barisan menghadap kamera. Kunci posisi absolut
   tanpa geometri menciptakan barisan — kegagalan v4.

## 6. Production design dan standar film mahal

Setiap episode dirancang seperti produksi film berbiaya besar:

- **Set berdandan penuh:** properti, tekstur dinding, signage masuk
  akal, practical light terlihat (lampu gantung, neon jendela,
  lampu meja). Tidak ada ruang kosong steril; foreground–
  midground–background terisi, benda dekat kamera buram memberi
  kedalaman.
- **Motivated lighting:** satu sumber utama yang masuk akal di
  dunia adegan, arah konsisten antar-klip, kontras sinematik
  bayangan lembut, rim light memisah tokoh dari latar, white
  balance satu resep.
- **Kunci realisme fotorealistik** disalin verbatim ke STYLE LOCK:
  "photorealistic cinematic footage shot on a real camera, natural
  skin texture with visible pores, realistic hair strands,
  physically correct lighting and shadows, natural color science,
  shallow depth of field with smooth bokeh (khusus micro-drama dialog; beat tempur/wide memakai deep focus agar kontak terbaca), subtle film grain, no
  plastic skin, no airbrushed look, no CGI render look, no
  cartoon, no anime". Kulit berpori, mata bercatchlight, gigi tidak
  menyatu, bibir mengikuti fonem.
- **Tangan/jari:** jumlah jari persis; adegan tangan dekat kamera
  risiko fatal — sederhanakan staging (memegang benda besar, bukan
  gestur jari rumit). Fisika kontak benar: benda tidak melayang/
  tembus, bayangan kontak selalu ada, kain jatuh mengikuti badan.
- **Bahasa lensa:** sebutkan di prompt ("35mm lens, f/2.8 look"
  medium; "85mm portrait compression" close-up reaksi). Distorsi
  wajah tepi frame = gagal.
- **Coverage:** variasi ukuran shot antar-klip — medium dua tokoh,
  over-shoulder, close-up reaksi, insert properti petunjuk.
  Establishing shot pembuka dilarang di micro-drama umum (serial
  Sang Pahlawan sebaliknya wajib beat lebar masuk zona); lokasi
  dibaca dari set di belakang konflik. Skala tokoh diukur %
  tinggi frame apa pun rasionya: beat wide/tempur 25–45%,
  close-up hanya dialog/insert, beat non-insert >55% = retake.
  Format generate mengikuti brief tertulis. Tidak semua klip
  medium statis.
- **Gerak kamera mahal dan mulus:** satu gerakan per klip, arah dan
  kecepatan eksplisit ("slow smooth dolly push-in", "gentle
  handheld with micro-movement", "smooth lateral track"), easing
  masuk-keluar perlahan, klip berakhir di tengah gerakan
  (mid-motion). Dilarang kamera diam total >2 detik, pan mendadak,
  zoom digital kasar. Parallax foreground bergerak.
- **Akting:** ekspresi mikro, jeda napas, tatapan berubah sebelum
  dialog; tidak ada pose membeku >0,5 detik, tidak ada teleportasi
  posisi — perpindahan selalu terlihat jalannya.
- **Grade satu resep:** look film konsisten (mis. teal-amber
  terkendali atau hangat nostalgik), highlight tidak clipping,
  hitam tidak crushed, grain halus menyatukan klip. Rona kulit
  tidak berubah antar-klip.
- Uji per klip kunci: "apakah frame ini bisa jadi still promosi
  film?" Bila tidak, perbaiki komposisi/cahaya/set sebelum lanjut;
  jangan menambal dengan overlay.

## 7. Staging, blocking, dan geometri face-to-face

1. **Denah sumbu dulu.** Tulis di bible: sisi etalase/meja tiap
   tokoh, posisi pintu, sisi kamera. Kamera lateral terhadap sumbu
   dua tokoh (profil berhadapan) atau over-shoulder lawan bicara
   aktif. Kamera tidak melompati sumbu 180° tanpa shot penyeberang.
2. **Maksimal 2 wajah aktif berbicara per klip dialog** [DIGANTI:
   aturan lama "maksimal 2 tokoh terlihat" dicabut 2026-12-19;
   ensemble pendukung wajib, lihat bagian ENSEMBLE HIDUP]. Tokoh
   pendukung dan figuran boleh terlihat bereaksi di midground/
   background dengan mulut tertutup, maks 4 wajah terbaca dan maks
   6 orang terlihat per frame. Bahu/kepala buram raksasa di
   foreground tetap dilarang karena mencuri perhatian pembicara.
3. **Satu wajah dominan per baris:** pembicara terbesar/tertajam;
   lawan lebih kecil, profil, atau membelakangi sebagian. Dua wajah
   sama besar sama tajam saat satu bicara mengundang salah mulut.
4. **Blocking bermotivasi:** perpindahan tokoh punya sebab terlihat
   (mendekati lawan, mengambil properti, berbalik pergi). Tidak ada
   tokoh berdiri menghadap kamera tanpa alasan cerita.
5. **Eyeline per baris, target bernama** (ditulis di timeline
   prompt, Bagian 8): pembicara menatap mata siapa, lawan menatap
   balik atau bereaksi bagaimana, larangan kamera eksplisit.
   Baris tanpa target tatapan = prompt belum selesai.
6. **Shot/reverse-shot diizinkan dan diutamakan.** Satu klip boleh
   memuat satu potongan bersih di antara dua baris (medium dua
   tokoh → close-up lawan), atau dua klip pendek satu pembicara
   dirakit di editing. "No cut" hanya untuk aksi kontinu, bukan
   hukum dialog; memaksakannya adalah akar kegagalan v4.
7. **Tokoh yang ditanya ada di frame saat pertanyaan selesai** atau
   reaction close-up-nya menyusul langsung. Cliffhanger tidak
   pernah ditujukan ke kamera dengan lawan terpotong keluar frame.
8. Komposisi: mata di sepertiga atas, ruang pandang searah tatapan,
   headroom wajar; teks/subtitle tidak menutupi wajah.


## ENSEMBLE HIDUP — PEMBANTU DAN PENDUKUNG WAJIB (2026-12-19, arahan pemilik)

[DIGANTI: tafsir lama bahwa episode aman hanya dengan 3 tokoh tampil
dan ruang kosong dicabut 2026-12-19.] Micro-drama dengan hanya tiga
orang terasa hambar dan kosong. Peran pembantu dan pendukung adalah
bagian wajib cerita: mereka memberi saksi sosial, bantuan, hambatan,
info, dan reaksi yang membuat penghinaan serta pembuktian terasa
nyata. Batas keamanan generate bukan jumlah tokoh dalam episode,
melainkan beban wajah dan dialog dalam satu klip.

### Tiga lapis ensemble

- **Lapis A — tokoh utama, maks 3 bernama:** pemilik arc dan dialog
  inti episode. Contoh pola: hero, orang yang dibela/sekutu,
  antagonis.
- **Lapis B — pendukung bernama, 2-4 orang:** tiap pendukung punya
  fungsi cerita yang tidak bisa diganti figuran: saksi yang
  mengesahkan taruhan/payoff, penolong yang membuka jalan,
  penghalang yang menaikkan harga, pembawa info, atau cermin moral
  yang berubah sikap. Tiap pendukung wajib punya satu keputusan,
  tindakan, atau reaksi yang mengubah adegan, maks 2 baris dialog
  per episode, nama disebut saat pertama bicara, character sheet,
  kunci visual verbatim, warna kostum dan siluet yang berbeda dari
  semua tokoh lain, serta voice lock berbeda umur/gender/register.
- **Lapis C — figuran hidup, 3-8 orang:** menghidupkan tempat dengan
  aktivitas bermotivasi (makan, bekerja, mengantre, menonton dari
  jauh), tanpa dialog kunci. Wajah tidak dominan: profil, kecil di
  latar, buram wajar, atau membelakangi sebagian. Seragam/warna
  kelompok dan jumlahnya dikunci per zona; figuran tidak boleh
  muncul-hilang tanpa peristiwa masuk/keluar.

### Batas beban per klip (pengaman generate)

- Klip dialog tetap **maks 2 wajah aktif berbicara** dan satu wajah
  dominan per baris. Pendukung lain boleh terlihat sebagai reaksi
  bisu di midground dengan mulut tertutup, atau diberi reaction
  cut tersendiri; mereka tidak ikut berbicara dalam beat yang sama.
- Maks **4 wajah terbaca per frame** dan maks **6 orang terlihat**
  dalam beat wide. Lapis A di foreground, lapis B di midground,
  lapis C di background. Tidak ada bahu/kepala buram raksasa di
  foreground yang mencuri perhatian dari pembicara.
- Setiap klip wajib masuk **matriks elemen**: baris klip berisi
  tokoh lapis A/B/C yang tampil, lokasi/zona, dan properti berulang.
  Tokoh, lokasi, atau properti yang tampil di 2 klip atau lebih
  wajib punya sheet/referensi gambar sebelum klip pertama
  digenerate; prompt klip merujuk referensi itu, bukan hanya
  mendeskripsikan ulang dengan kata berbeda.
- **Blocking lock per zona** ditulis satu kalimat posisi kiri/
  tengah/kanan dan arah hadap tiap lapis, disalin verbatim ke semua
  klip zona itu. Pendukung tidak bertukar sisi, kostum, atau
  pekerjaan antar-klip tanpa peristiwa terlihat.
- Entrance dan exit pendukung adalah peristiwa terlihat, sama
  seperti tokoh utama. Pendukung yang dipanggil masuk dari arah
  yang masuk akal, berhenti, bereaksi, baru bicara.

### Uji fungsi dan reaksi sosial

- **Uji hapus pendukung:** bila pendukung dihapus dan adegan tidak
  kehilangan saksi, bantuan, hambatan, info, atau reaksi sosial,
  pendukung itu hiasan — beri fungsi nyata atau turunkan menjadi
  figuran.
- Penghinaan, taruhan, pengakuan, dan pembuktian wajib **disaksikan**
  minimal satu pendukung lapis B. Payoff tanpa saksi terasa hambar
  dan belum lolos.
- Minimal **2 beat reaksi pendukung per episode** yang terbaca tanpa
  dialog: menoleh kaget, berbisik, menunduk malu, berhenti bekerja,
  membela dengan tindakan, atau bertepuk tangan. Reaksi berubah
  arah mengikuti tangga klimaks, bukan ekspresi yang sama diulang.
- QC ensemble per klip: jumlah orang sama dengan matriks elemen,
  identitas pendukung konsisten dengan sheet-nya, tidak ada wajah
  acak baru, mulut pendukung tertutup saat bukan gilirannya, dan
  figuran tidak berubah jumlah tanpa sebab.

Referensi pola eksternal yang diadaptasi (bukan disalin): matriks
elemen dan registrasi referensi tiap entitas berulang dari
hamlog-ai/ai-drama-pipeline; continuity lock, first-frame prompt,
dan daftar setting per shot dari zenstory-ai/drama-skills; spatial
blocking sebagai data dan continuity ledger dari
SDSmirnov/AI-Microdrama-Factory. Aturan di atas adalah redaksi
sendiri untuk format dan kuota repo ini.

## 8. Keahlian prompting: 10 label [0]–[9] versi micro-drama

Prompt tiap klip disusun 10 label [0]–[9] berurutan tetap. Blok kunci
disalin verbatim dari bible; hanya timeline dan shot yang berubah
antar-klip. Prompt mendeskripsikan **peristiwa berjangkar detik**,
bukan keadaan diam.

- **[0 MEKANIK ADEGAN]** Fungsi klip dalam tangga klimaks + kalimat
  kunci klip ini. Satu klip satu fungsi; bila fungsi tidak bisa
  disebut satu kalimat, klip dipecah/ditulis ulang.
- **[1 STYLE LOCK]** Kunci realisme Bagian 6 verbatim + palet
  terkunci + resep grade + fps. Negative gaya: no cartoon, no
  anime, no CGI look, no plastic skin.
- **[2 CHARACTER LOCK]** Kunci verbatim HANYA tokoh yang terlihat
  di klip ini: maks 2 wajah aktif berbicara; pendukung/figuran
  ensemble yang terlihat dikunci ringkas (siluet/kostum/posisi),
  total maks 4 wajah terbaca dan 6 orang terlihat. Tokoh yang
  absen tidak disebut sebagai hadir; ketiadaannya dinyatakan
  di blok 8.
- **[3 ACCESSORY/PROP LOCK]** Aksesori unik per tokoh + properti
  petunjuk dan keadaannya di klip ini (tertutup/terbuka, di tangan
  siapa), satu arah gerak.
- **[4 WORLD/SET LOCK]** Lokasi berdandan, practical light, sumber
  cahaya utama dan arahnya, denah sumbu ringkas.
- **[5 ANTI-FREEZE]** Gerak kontinu tokoh dan kamera satu gerakan
  mulus easing; tidak ada pose membeku >0,5 detik; akhir mid-motion.
- **[6 TIMELINE]** Tabel detik: entrance cue, pemicu bunyi/visual,
  baris dialog persis kata-per-kata dengan pembicara dan target
  tatapan, reaksi, exit. Format contoh di bawah.
- **[7 TEXT & COUNT LOCK]** Tidak ada teks terbaca hasil generate
  (judul/subtitle dibuat di editing); jumlah tokoh persis; jumlah
  properti kunci persis.
- **[8 CONTINUITY & ABSENCE LOCK]** Keadaan awal klip yang harus
  sama dengan akhir klip sebelumnya yang lolos QC + larangan
  kehadiran: tokoh di luar cue "does not exist in frame before
  X s; no third person, no silhouette, no reflection, no blurred
  shoulder in foreground".
- **[9 AUDIO LOCK]** Jalur audio sesuai `dialogue_mode` dari
  contract/dialog-mode.md dan `audio_ledger` klip ini: mode native =
  dialog persis baris terkunci (micro non-tempur: tepat dua baris;
  tempur/serial: 1–2 baris pendek), suara tokoh konsisten umur/jenis;
  mode voiceover = tokoh mulut tertutup, dialog dipasang di
  finishing. Satu klip satu jalur, tanpa suara ganda; ambience
  lokasi; tanpa musik/subtitle di dalam klip mentah (lapisan editing).

Bila tool generate membatasi panjang prompt, padatkan blok
deskriptif tanpa mengubah dialog, kunci identitas, cue detik, dan
larangan kehadiran; catat pemadatan di prompt pack.

### 8.1 Hukum entrance (tokoh datang di waktu yang tepat)

1. **Kedatangan adalah peristiwa terlihat di dalam klip**, bukan
   keadaan awal. Tulis cue berjangkar detik + pemicu: "[0.0–1.0s:
   hanya Bu Lastri di frame. 1.0s: bunyi pintu, Rian MASUK frame
   dari kanan, melangkah ke etalase, berhenti menghadap Bu
   Lastri.]" Tokoh sebelum cue-nya dilarang ada di frame, termasuk
   buram di latar/foreground/refleksi.
2. **Jangkar antar-klip tidak dipercaya, kecuali rantai frame.**
   Hukum entrance berlaku untuk kemunculan PERTAMA tokoh di
   episode/zona: kedatangan dimainkan penuh di klip tempat ia
   pertama bicara (pintu terbuka → masuk → berhenti di posisi →
   reaksi lawan 0,5–1 detik → baru bicara; bicara sebelum
   berhenti = gagal). Tokoh yang sudah ada di frame akhir klip
   sebelumnya pada produksi rantai frame tetap ada di awal klip
   berikut dan tidak keluar-masuk ulang tanpa sebab cerita.
3. **Satu entrance pembicara per klip.** Pembicara ketiga yang
   dibutuhkan cerita masuk di klip berikutnya setelah salah satu
   pembicara keluar; pendukung/figuran ensemble yang sudah ada
   di zona boleh tetap terlihat bisu dalam batas ensemble.
4. **Keluar juga peristiwa:** berbalik dan melangkah keluar terlihat,
   atau klip berikut dibuka tanpa dia dengan sebab cerita jelas.
   Hilang-muncul antar-frame (ada detik 1, hilang 3–7, ada lagi 9)
   = FATAL.

### 8.2 Speaker lock visual (mulut hanya milik pembicara)

1. Hanya mulut pembicara baris itu yang bergerak; non-pembicara
   yang terlihat: "mouth closed and still, jaw not moving" —
   kata "silent" saja tidak cukup. Lebih aman wajah non-pembicara
   profil kecil atau tidak terlihat.
2. "Mouth clearly visible" diganti "mouth visible in profile/
   three-quarter WHILE facing the partner"; frasa lama menarik
   wajah menghadap kamera.
3. Nama di dialog dan kata khas adalah jangkar penonton, tidak
   pernah dianggap mengendalikan mulut generator; kendali mulut
   datang dari staging dua tokoh + satu wajah dominan.
4. Bila pilot tetap salah mulut setelah staging disederhanakan,
   cadangan berurutan: (a) pecah jadi dua klip pendek satu
   pembicara, (b) satu baris per klip + reaction close-up,
   (c) dialog di luar frame (off-screen) atas wajah reaksi lawan.
   Laporkan cadangan yang dipakai; jangan mengulang prompt sama.

### 8.3 Contoh timeline klip cliffhanger (pola, bukan naskah salin)

```text
[0.0-1.0s] Rian alone at the counter, looking at the envelope.
  No other person in frame.
[1.0-2.2s] Door bell. Darma ENTERS from frame right, walks to the
  counter, stops facing Rian across it. Rian turns to Darma.
[2.2-5.5s] Darma looks ONLY at Rian's eyes, never at camera, says:
  "Rian, amplop ini sebenarnya untukmu." Rian mouth closed, still,
  eyes locked on Darma, expression shifting.
[5.5s] One clean cut to reverse angle.
[5.5-10.0s] Rian faces Bu Lastri, who is clearly visible across
  the counter; Darma absent entirely. Rian looks ONLY at Bu
  Lastri's eyes, asks: "Siapa sebenarnya yang mengirimnya
  untukku, Bu?" Hold on Bu Lastri's reaction; end abruptly
  mid-breath at 10.0s. No narrator, no music, no subtitles.
```

## 9. Pilot dan generate batch

1. **Pilot dulu** — satu klip risiko tertinggi menurut urutan
   glosarium (state permanen, dialog tersulit, kontak terberat,
   entrance/cliffhanger; seri = klip paling akhir; skor kandidat
   di manifest). Untuk episode ensemble pilot wajib **pilot
   ensemble**: klip beban ensemble tertinggi (orang terlihat +
   wajah terbaca + 2 x pembicara) dengan first-frame storyboard
   approved, ditegakkan checker `project.ensemble_gate` di
   `skills/kompilator-narasi-prompt/SKILL.md` (P0 2026-12-19);
   pilot dua orang tidak membuktikan arsitektur ensemble. Pilot lolos menjadi klip produksi dan terhitung
   kuota. Pilot wajib lolos gerbang Bagian 12
   (transkrip mentah + frame 1 fps) sebelum batch digenerate.
   Pilot gagal = sederhanakan staging (kurangi tokoh, pisah shot,
   satu baris per klip) dan retake; batch tidak jalan di atas
   arsitektur yang belum terbukti.
2. Sisa klip dengan arsitektur pilot yang lolos; klip dependen
   berurutan rantai frame, tidak diparalelkan ("batch" hanya
   kuota per instruksi). Paralel hanya persiapan dan klip terbukti
   independen di graf dependensi manifest. QC klip mentah tiap
   klip sebelum musik/subtitle.
3. **Generator menolak (403/kuota/wilayah):** berhenti, jangan
   ulangi permintaan sama pada giliran yang sama, laporkan teks
   error persis, siapkan bible/prompt pack agar siap generate
   begitu kuota pulih. Jangan ganti slideshow, jangan janjikan
   klip baru sebelum generator terbukti bisa dipakai (klip uji).
   Sinyal pemulihan datang dari pemilik; sesudah sinyal itu satu
   panggilan pilot yang sama dijalankan sebagai gerbang.
4. Retake selalu mengubah staging/prompt berdasarkan bukti
   kegagalan terukur (detik, baris, frame), tidak pernah prompt
   sama diulang berharap hasil beda.
5. Simpan semua klip mentah, prompt pack, dan laporan QC per versi;
   versi gagal tidak ditimpa agar perbandingan bisa dibuktikan.


## 10. Editing, sound design, dan subtitle

### 10.1 Editing

- Rakit 6 klip menjadi tepat durasi target (60,00 detik untuk
  format baku), 720×1280, 24 fps konsisten; konversi fps antar-klip
  bila perlu, jangan campur tanpa konversi.
- Transisi baku: hard cut pada dampak/gerakan (punchline/
  cliffhanger juga hard cut); match cut gerakan/arah sama;
  J-cut/L-cut audio 0,3–0,5 detik. Crossfade hanya bila match
  mustahil, maks 0,25 detik (6 frame @24fps) [DIGANTI: xfade
  0,25–0,4 detik dicabut], dilarang di sambungan kontak/
  cliffhanger.
- Reaction close-up sesudah kalimat kunci dipertahankan; napas
  dramatik boleh, detik "menunggu" tanpa perubahan ekspresi tidak.
- Stabilisasi goyangan tak disengaja sebelum overlay; punch-in
  editing kurva ease maks 1,15×. Interpolasi frame hanya
  menyelamatkan klip kunci patah, dengan QC artefak sesudahnya.
- Grade satu resep untuk semua klip + grain penyatu; samakan rona
  kulit dan white balance antar-klip sebelum menilai final.

### 10.2 Sound design dan musik

- **Skor musik emosional** (piano/strings atau setara) pelan di
  bawah dialog, naik bertahap menuju cliffhanger, berhenti
  mendadak bersama potongan wajah terakhir. Musik tidak pernah
  menutupi kata.
- **Ducking terukur:** musik turun lembut 2-6 dB + EQ pocket saat dialog, pulih
  bertahap sesudahnya (sidechain atau otomasi volume terukur).
- **Normalisasi dialog per klip/baris:** ukur level tiap baris
  sumber sebelum mix; baris di bawah −20 dB mean volume adalah
  pelan dan wajib dinaikkan sendiri-sendiri, bukan satu gain tetap
  untuk semua. Spread antar-baris dijaga rapat (target ≤2,5 dB).
- Ambience lokasi berlapis dan konsisten antar-cut (hujan, kipas,
  jalan jauh); room tone tidak putus mendadak. Foley/SFX menempel
  pemicu visualnya (bel pintu saat pintu bergerak, amplop di meja)
  di bawah dialog; sting hanya momen kunci; keheningan dramatik
  disengaja boleh, sunyi kosong tidak.
- Target akhir: loudness −14,0 ±1,0 LUFS (kuning −16..−12 di
  luar toleransi, merah di luar itu), true peak ≤−1,0 dBTP
  (pasang limiter; dua final terdahulu melanggar −0,15/−0,88
  dBTP), mean volume tiap baris dialog −18..−13 dB, spread
  ≤2,5 dB, ducking lembut 2-6 dB + EQ pocket, nol sunyi interior ≥0,5 detik yang
  tidak disengaja. Metode `tools/qc_video.py` dari root repo
  (glosarium). Detail gerbang audio:
  `skills/gerbang-audio-narasi/SKILL.md`.

### 10.3 Subtitle final

- Semua baris, kalimat utuh dari audio terucap (Bagian 4.5),
  timing dari word timestamps transkrip. Lolos: cakupan token
  ≥95%, offset median ≤0,35 detik, nol cue <1 detik, zona aman
  72–88% tinggi frame.
- Subtitle tidak menutupi wajah/mulut pembicara dan tidak masuk
  zona aman platform.

## 11. Cover dan paket posting

- Cover micro-drama umum 1080×1920 dari frame reaksi/hook
  terkuat; teks cover kalimat hook episode (4–6 kata terbaca
  pada tile kecil 120 px dalam 2 dtk, lolos crop 3:4). Wajah
  tidak tertutup teks. (Thumbnail serial Sang Pahlawan berbeda:
  1280×720, teks maks 3 kata + badge EP.n — lihat
  `skills/serial-pahlawan/SKILL.md`.)
- Paket posting: judul template seri terkunci, caption dengan
  pertanyaan cliffhanger episode ini (tanpa membocorkan jawaban),
  hashtag, komentar sematan dua pilihan yang memancing tebakan
  penonton, jadwal posting yang disetujui pemilik.
- Nama/nomor kontak yang dilarang pemilik tidak tampil di narasi,
  kartu, subtitle, thumbnail, maupun paket posting.

## 12. Gerbang QC terukur (wajib, per klip mentah lalu final)

### 12.1 QC klip mentah sebelum musik/subtitle

Per klip, sebelum rakit:

- [ ] **Transkrip kata-per-kata** (faster-whisper atau setara,
  `initial_prompt` berisi nama tokoh/istilah kunci): semua baris
  terkunci klip ini terucap, cocok naskah; baris hilang, negasi hilang, atau kalimat
  kunci berubah makna = FATAL retake. Catat skor/detik tiap baris.
  Akurasi transkrip bukan 100%; bedakan kesalahan generator dari
  salah dengar transkrip dengan mendengar ulang titik ragu dan
  memeriksa frame mulut.
- [ ] **Entrance:** frame 1 fps + frame detik kata kunci; detik
  masuk tiap tokoh = cue naskah ±0,5 detik; nol tokoh sebelum
  cue-nya; nol hilang-muncul tanpa peristiwa keluar.
- [ ] **Eyeline:** tiap baris pembicara menatap lawan bernama,
  lawan menatap balik/bereaksi; nol tatapan kamera saat bicara ke
  tokoh; sumbu/sisi etalase tidak bertukar antar-klip.
- [ ] **Mulut:** hanya mulut pembicara baris itu bergerak; tokoh
  lain mulut tertutup terlihat atau tidak terlihat; maks 2 wajah
  aktif berbicara, 4 wajah terbaca, 6 orang terlihat (ensemble);
  nol bahu buram tokoh diam di foreground.
- [ ] **Identitas:** frame 1/3/5/7/9; kostum/rambut/aksesori/umur
  konsisten kunci verbatim sampai klip penutup; properti bergerak
  satu arah.
- [ ] **Realisme/gerak mulus terukur** (nol freeze >0,5 dtk, nol teleportasi, satu gerak kamera easing): kulit/wajah/tangan tanpa artefak di
  shot kunci, fisika kontak benar, arah cahaya sama klip tetangga,
  satu gerak kamera mulus, nol freeze/teleportasi, akhir mid-motion.

Keputusan: entrance salah waktu, tatapan kamera saat dialog, mulut
salah tokoh, tokoh hilang-muncul, baris/negasi hilang, artefak
wajah/tangan shot kunci = **FATAL** (retake staging lebih
sederhana). Artefak latar kecil tak terbaca, jeda reaksi terisi
musik, salah dengar transkrip yang terbukti bukan audio = **MAYOR**
tercatat dengan detik buktinya. Laporan QC menyebut detik bukti
tiap kegagalan, bukan vonis umum.

### 12.2 QC final satu pintu

Jalankan script QC otomatis repo (`tools/qc_video.py --genre drama`
bila tersedia) sebelum pengiriman; contact sheet tetap dilihat
manusia karena detektor kecil melewatkan drift/artefak halus.

| Gerbang | Ambang lolos |
|---|---|
| Durasi/resolusi/fps | Persis brief (baku 60,00 dtk, 720×1280, 24 fps) via ffprobe |
| Hitam/beku/flash | 0 kejadian |
| Sunyi interior | 0 sunyi ≥0,5 dtk tak disengaja |
| Loudness/true peak | −14,0 ±1,0 LUFS (kuning −16..−12, merah di luarnya), metode tools/qc_video.py dari root repo; true peak ≤ −1,0 dBTP |
| Level segmen dialog | Mean volume −18 s.d. −13 dB; di bawah −20 dB gagal mix ulang |
| Ducking musik | Turun lembut 2-6 dB + EQ pocket saat dialog, terukur |
| Subtitle | Semua baris ikut audio terucap; cakupan token ≥95%, offset median ≤0,35 dtk, nol cue <1 dtk, zona 72–88% tinggi frame |
| Dialog final | Transkrip final membuktikan semua baris + cliffhanger terucap |
| Identitas/entrance/eyeline/mulut | Lolos 12.1 tiap klip, termasuk klip penutup |

Satu gerbang merah = tidak lolos. Peringatan kuning disebut satu
per satu beserta angkanya; tidak ada "lolos" tanpa angka.

## 13. Format laporan dan kapan berhenti minta izin

Laporan produksi berurutan: (1) fase sekarang 0–8, (2) selesai dan
terverifikasi beserta angka QC, (3) hambatan nyata persisnya
termasuk teks error generator, (4) kekurangan jujur hasil per klip
dengan detik bukti, (5) langkah berikutnya dan keputusan yang
dibutuhkan pemilik. Dilarang menjanjikan jam selesai belum
terverifikasi, mengklaim setara referensi/film mahal sebelum
pemilik menilai, menyembunyikan fallback di catatan kaki.

Berhenti dan tanya pemilik bila: konsep/outline belum dipilih;
rute berbayar/berakun atau unggah bahan ke luar diperlukan;
generator menolak dan fallback mengubah janji hasil; naskah
mengubah akhir cerita dari bible terkunci; dua aturan bertentangan.
Di luar itu kerjakan batch disetujui secara otonom dan laporkan per
tonggak.

## 14. Katalog kegagalan terverifikasi (jangan ulangi)

- **Warung Terakhir Ibu v1:** narator mendominasi struktur edukasi,
  dialog 3–5 kata, tanpa reaction close-up, subtitle fragmen,
  cliffhanger dibocorkan narator. Perbaikan: Bagian 4 (nol narator,
  dua baris bertukar, reaksi, subtitle kalimat utuh).
- **v2:** dialog-led tercapai tetapi QC kata belum ada; transkrip
  belakangan membuktikan 6/12 baris cocok, 5 meleset, 1 hilang
  total (lubang ±8,5 detik + subtitle mengarang), negasi hilang
  membalik makna. Perbaikan: transkrip klip mentah sebelum musik/
  subtitle (12.1), subtitle ikut audio (4.5), negasi rawan (4.4).
- **v3:** kata lolos 12/12 tetapi tokoh/dialog masih tertukar di
  mata pemilik; hook/klimaks/cliffhanger kurang jelas. Perbaikan:
  siluet mencolok + nama disebut + kata khas (4.4, 5), hook konflik
  2 detik + tangga klimaks + cliffhanger spesifik (4.1).
- **v4:** kata dan kostum lolos, tetapi tokoh sudah ada sebelum cue
  masuk, dialog menghadap kamera bukan face-to-face, tokoh
  hilang-muncul, cliffhanger ditujukan ke kamera sementara lawan
  terpotong keluar frame. Akar: prompt keadaan bukan peristiwa,
  "no cut" melarang reverse-shot, kunci posisi menciptakan
  barisan, QC tidak mengukur detik masuk/tatapan/mulut. Perbaikan:
  Bagian 7, 8.1, 8.2, 12.1, pilot klip tersulit (Bagian 9).
- **Negatif Terakhir (contoh lolos gerbang):** satu lokasi kedai
  kopi tengah malam hujan, palet teal-amber + merah bata, dua tokoh
  kiri/kanan konsisten, transkrip mentah 11/12 baris persis,
  cliffhanger tanggal besok dipotong di wajah. Mayor tercatat:
  satu baris meleset sebagian (subtitle mengikuti audio), true peak
  −0,88 dBTP. Pelajaran: dua tokoh satu lokasi + palet terkunci +
  properti insert adalah arsitektur paling aman; limiter wajib.

## 15. Checklist definisi selesai episode

- [ ] Bible + outline disetujui pemilik; naskah terkunci kata-per-kata
- [ ] Character sheet per tokoh lolos; siluet tidak mungkin tertukar
- [ ] Shot list sumbu/eyeline/entrance per klip tertulis
- [ ] Pilot klip tersulit lolos transkrip mentah + frame 1 fps
- [ ] 6 klip mentah lolos 12.1 (kata, masuk, tatapan, mulut, identitas),
      atau format 2×30: arsitektur terverifikasi pilot 2026-12-17
      (atau pilot ulang lolos untuk arsitektur baru) dan kedua take
      lulus QC take panjang `skills/standar-produksi-video/SKILL.md` Bagian 20.5 (Bagian 16)
- [ ] Final tepat durasi/resolusi/fps; grade satu resep; musik ducking
- [ ] Subtitle kalimat utuh ikut audio; loudness/true peak/segmen terukur
- [ ] qc_video lolos atau lolos-dengan-peringatan tertulis berangka
- [ ] Cover hook + paket posting siap; laporan Bagian 13 terkirim
- [ ] Tidak ada klaim lolos/setara sebelum pemilik menilai

## 16. Format 2×30 detik (amendemen 2026-12-17, take panjang — OPSI)

> **Status satuan (P0):** format baku episode adalah 6 klip × 10
> detik sesuai preferensi biaya pemilik. Bagian ini adalah opsi
> yang hanya dipakai bila pemilik memilih take 30 detik secara
> eksplisit untuk proyek itu; bukti pilot di bawah tetap sah dan
> tidak dihapus.

Uji empiris 2026-12-17 membuktikan tool generate bisa membuat
tepat 30,000 detik (1 tokoh 3 baris 0 cut), dan pilot dua tokoh
di hari yang sama membuktikan format ini untuk dialog-led:
adegan interview Raka–Dimas, 6 baris, identitas + speaker-lock
bertahan 30 detik penuh, maks 2 tokoh, nol tatap kamera, tanpa
freeze ≥2 detik. Dua perilaku model teramati dan sudah jadi
aturan: model menyisipkan ganti sudut internal (detik 21,0 dan
24,125; coverage diterima sebagai fitur, `skills/standar-produksi-video/SKILL.md` Bagian 20.3.5) dan
timing dialog bergeser lebih awal sampai ±2,5 detik dari grid
(dikunci beat aksi antarbaris, `skills/standar-produksi-video/SKILL.md` Bagian 20.3.3). Bukti angka dan
modul lengkap: `skills/standar-produksi-video/SKILL.md` Bagian 20.0/20.6.
**Status: pilot LOLOS 2026-12-17 — format 2×30 boleh dipakai
bila pemilik memilihnya eksplisit** untuk arsitektur yang sama
(2 tokoh siluet berbeda, maks 6 baris/take, 1 lokasi); pilot
ulang wajib bila genre, tokoh, atau kepadatan dialog berubah
material. Tanpa pilihan eksplisit itu, episode 60 detik memakai
format baku 6 klip × 10 detik Bagian 4.1:

**Format 2×30:** Take A (0–30 dtk) = hook + tangga klimaks
tingkat 1–3; Take B (30–60 dtk) = tangga tingkat 4–6 +
pengungkapan + cliffhanger. Tiap take ditulis 6 beat × 5 detik
(`skills/standar-produksi-video/SKILL.md` Bagian 20.3.1), maks 6 baris dialog per take, satu
baris per beat, nama lawan disebut 6/6 baris, eyeline bernama
+ larangan kamera + mulut non-pembicara diulang tiap beat
dialog, pengulangan identitas verbatim di beat 1, beat tengah,
dan beat 6, beat penutup cliffhanger freeze di detik 27–30
take B (kalimat kunci selesai ≤27 dtk, tahan wajah reaksi
lawan yang terlihat, potong mendadak; teks PART berikut adalah
lapisan editing).

Aturan mengikat format ini:

1. **Pilot sudah lolos untuk arsitektur baku; pilot ulang
   untuk arsitektur baru.** Speaker-lock dua tokoh 30 detik
   terverifikasi 2026-12-17 (bukti di atas), jadi episode
   dengan arsitektur yang sama langsung produksi 2×30 tanpa
   pilot ulang. Bila genre, jumlah/siluet tokoh, lokasi, atau
   kepadatan dialog berubah material (>6 baris/take, 3 tokoh,
   take kontinu harfiah), take tersulit episode digenerate
   sebagai pilot ulang dan wajib lolos QC take panjang
   (`skills/standar-produksi-video/SKILL.md` Bagian 20.5: frame 1/5/10/15/20/25/29, identitas
   awal–tengah–akhir, transkrip per segmen 10 detik, cut
   coverage hanya di batas beat maks 2 atau 0 cut kontinu
   harfiah) sebelum take satunya dijanjikan/digenerate.
   Pilot lolos menjadi take produksi.
2. **Fallback jujur 6×10.** Pilot ulang gagal speaker-lock/
   identitas sesudah satu retake staging disederhanakan →
   episode itu
   kembali ke format 6 klip × 10 detik Bagian 4.1, dilaporkan
   beserta detik buktinya di laporan pertama. Jangan memaksa
   2×30 demi hemat kuota.
3. **Ekonomi kuota:** 2×30 = 2 generate produksi, sisa 4 kuota
   pesan yang sama untuk retake (dan pilot ulang bila
   arsitektur baru); dua episode (Part 1+2) = 4 generate sah
   untuk arsitektur terverifikasi. Cadangan retake minimal 1
   per take kunci (`skills/standar-produksi-video/SKILL.md` Bagian 20.2).
4. **Yang tidak berubah:** nol narator penjelas (mode dialog per
   contract/dialog-mode.md), hook konflik ≤2 detik
   (beat 1 Take A), tangga klimaks naik tiap beat, maks 2
   tokoh terlihat, entrance hanya beat 1 atau batas beat
   dengan larangan kehadiran sebelum cue, subtitle kalimat
   utuh ikut audio, gerbang QC Bagian 12. QC klip mentah
   Bagian 12.1 berlaku per take dengan frame check take
   panjang `skills/standar-produksi-video/SKILL.md` Bagian 20.5 menggantikan frame 1/3/5/7/9.
5. **Coverage internal adalah default dialog dua tokoh**
   (teramati di pilot: ganti sudut di detik 21,0/24,125):
   maks 2 ganti sudut, hanya di batas beat, sumbu/eyeline
   tidak melompat, dinyatakan eksplisit di timeline; cut di
   batas beat = lulus bersyarat tercatat, cut tengah
   beat/dialog = MAYOR (`skills/standar-produksi-video/SKILL.md` Bagian 20.3.5, 20.5.5). Take kontinu
   harfiah wajib larangan eksplisit ganti sudut di prompt.
   Timing dialog dikunci beat aksi fisik antarbaris, bukan
   detik mutlak: pergeseran awal sampai ±2,5 detik adalah
   normal terverifikasi, beat penutup wajib mengembang
   mengisi ekor, tidak kosong >3 detik (`skills/standar-produksi-video/SKILL.md` Bagian 20.3.3).
   Entrance kritis atau beat presisi <1 detik tetap klip 10
   detik hibrida (standar tabel keputusan 20.1).
6. Contoh prompt pack take 30 detik dua tokoh siap salin ada di
   `skills/standar-produksi-video/SKILL.md` Bagian 20.4; katalog kegagalan khas take panjang
   (terverifikasi vs antisipasi) di `skills/standar-produksi-video/SKILL.md` Bagian 20.7. Bila bagian
   ini bertentangan dengan `skills/standar-produksi-video/SKILL.md` Bagian 20 soal take
   panjang, Bagian 20 yang menang dan konfliknya dicatat.

## LAMPIRAN PELAJARAN EP.2 PAHLAWAN — ANTI-PENGULANGAN (2026-12-17, presedensi terendah; contoh serial, bukan hukum micro-drama umum)
- Kejelasan peran: penanda faksi satu warna/ikon per kubu
  (antagonis mata oranye, sekutu hijau-teal/merah/biru/baja),
  hero terbesar foreground di frame pembuka tiap klip.
- Pembicara wajib terlihat berbicara medium-close, yang lain
  diam menoleh; paspor suara beda kelas (gender/umur/tekstur).
- Identitas tertutup (kain wajah Siluet) dikunci eksplisit di
  prompt dan di-QC pada frame dialog, bukan hanya frame aksi.
- Tempo film laga: kontak kecil tiap 0,5-0,8 detik di antara
  pertukaran tuntas (target keroyokan 6 pertukaran/10 dtk,
  definisi glosarium — kontak kecil bukan pertukaran), satu
  take mengorbit, motion blur; ukur motion index
  `tools/motion_index.py` dari root repo, jangan klaim cepat
  dari kata sifat prompt.

## LAMPIRAN DAYA TARIK VISUAL PAHLAWAN (2026-12-17, presedensi terendah)
- Satu warna aksen per klip (oranye portal, hijau orb, teal
  Ki) melawan latar gelap berkabut; jangan semua warna rata.
- Siluet tokoh terbaca dari bentuk: blangkon+sarung hero,
  hood Siluet, topeng separuh Ki, tanduk Penguasa Bayangan.
- Frame pembuka dan penutup tiap klip adalah poster: tokoh
  terbesar, ancaman jelas, gerakan masih masuk.

## LAMPIRAN PELAJARAN EP.4-5 PAHLAWAN — SKALA, HOOK, PERLAWANAN (2026-12-18, presedensi terendah)
- Skala layar lebar (diukur % tinggi frame apa pun rasionya —
  16:9/4:5/9:16 mengikuti brief episode tertulis): extreme wide
  tokoh <=30% tinggi frame, wide-medium 25–45%, close-up hanya
  insert/dialog, lingkungan 60-75%, kedalaman foreground-
  midground-background, garis diagonal medan, tanpa letterbox.
  Ukur dari contact sheet; beat non-insert >55% adalah retake.
- Frame pertama hook, frame terakhir menggantung.
- Koreografi kekalahan: dominasi -> perlawanan sengit ->
  nyaris menang -> eskalasi -> harga; hero ksatria tegak.
- Produksi serial berurutan memakai frame akhir klip
  sebelumnya sebagai referensi, bukan batch paralel.

## DIALOG & TEMPUR — RINGKASAN PENERAPAN PRODUKSI (rujuk sumber kanonik)

Sumber kanonik lengkap: `skills/narasi-micro-drama/SKILL.md`
bagian **DIALOG NYAMBUNG — UJI 5 PINTU** + **TEMPUR BERCERITA**.
Skill ini tidak menyalin ulang aturannya; amendemen hanya di
sumber kanonik, ringkasan ini lalu diselaraskan. Ringkasan:

- "Antre. Satu-satu." dan variannya DILARANG pemilik sejak
  2026-12-18; one-liner deadpan generik default dilarang.
  Deadpan = delivery tenang, bukan slogan pendek.
- Tiap baris lulus 5 pintu tertulis: pemicu terlihat, sasaran
  hadir, mengubah keadaan (uji hapus), hanya tokoh/momen itu,
  akibat terlihat. Staging wajib memperlihatkan pemicu sebelum
  baris dan reaksi sesudahnya; eyeline ke sasaran, bukan kamera.
- Micro-drama non-tempur: tepat 2 baris 6–9 kata/klip (kecuali
  klip reaksi tanpa dialog ditandai di kartu beat). Klip
  tempur/serial: 1–2 baris pendek 2–8 kata di jeda napas
  antar-pertukaran, bukan saat kontak/mulut mustahil; maks 2
  wajah aktif saat baris diucapkan, petarung ketiga keluar frame.
- Episode tempur 12 klip: min 8/12 klip kontak, min 10/12 klip
  dialog, total 12–16 baris, maks 2 klip tanpa dialog. Tiap
  klip tempur 1 info baru; tanpa info + tanpa perubahan
  posisi/harga = filler, maks 1 berturut-turut. Tabel info per
  klip dikunci sebelum prompt.
- Pola staging: serangan terbaca → jeda napas (terpisah jarak,
  senjata turun sesaat, eyeline bertemu) dialog sebab → balasan
  membuktikan/membantah → akibat/harga. Nama + peran disebut
  saat tokoh pertama tampil episode itu oleh tokoh
  berkepentingan; aturan diulang dialog → overlay/subtitle →
  akibat. Kartu misi/meter overlay deterministik direncanakan
  sebelum generate; subtitle mengikuti ucapan nyata.
- Uji penonton awam (cold viewer bukan penulis, glosarium)
  sesudah klip 3/6/9/12 pada contact sheet + transkrip: siapa
  mau apa, kenapa bertarung, taruhan, perubahan. Gagal =
  perbaiki staging/dialog pembawa info, bukan tambah narator.

## KONTINUITAS ANTAR KLIP MICRO-DRAMA (2026-12-19)

Berlaku sama dengan serial: episode baru `continuity_gate=true`,
Join Contract per pasangan klip, mode `chain` satu lokasi /
`storyboard` ganti zona, continuity lock ber-ID, staging verbatim
per zona, start/end state deklaratif, settling 0,5 dtk awal/akhir,
safety insert terencana. Detail kanonis di skill serial-pahlawan
bagian Kontinuitas Antar Klip; checker manifest menegakkannya.

### Reference pack dan tangga perbaikan (2026-12-19)

- Tepat **satu wajah kanonik** per tokoh (close-up wajah);
  full-body wardrobe tanpa kepala agar model mengambil wajah
  dari close-up; back view dikunci sekali; expression grid
  hanya tahap gambar. Trait pembeda wajib **disebut namanya**
  di lock, bukan hanya ada di gambar. Nama tokoh tercetak di
  sheet agar tidak tertukar saat dilampirkan.
- Perubahan kostum/keadaan dari default = **state-variant pack
  bernama**, bukan kalimat prompt tambahan. Gambar hasil drift
  tidak pernah dipromosikan masuk pack.
- Tangga perbaikan termurah dulu: perbaiki separasi spasial →
  kurangi wajah terbaca → pecah klip match-cut → ganti
  conditioning mode → adapter identitas → LoRA per tokoh.
  Tolak versi lebih tajam tetapi kurang dikenali.
- Audit agregat per episode: contact sheet canon vs frame
  tengah semua klip sebelum batch berikutnya; drift lambat
  terlihat dalam agregat, bukan antar-klip.

## PROP JANGKAR — ANTISIPASI DRIFT MEJA HILANG (2026-12-19)

Pelajaran K05 Episode 1 DIREMEHKAN: meja marmer + tudung saji foreground hadir detik 0-3 lalu hilang detik 6-9 karena generator me-reframe mengikuti aksi duduk; QC orang/identitas tidak menangkapnya. Aturan wajib:

1. Setiap klip ensemble mendeklarasikan `qc_plan.prop_anchors`: prop jangkar zona (meja, pintu, tudung saji, keranjang) dengan `name` dan `frame_position`; checker menolak klip tanpa deklarasi ini. `qc_plan.contact_sheet_sec` wajib `[0, 3, 6, 9]`.
2. Prompt video wajib memuat kalimat kunci: prop jangkar tetap terlihat di posisi frame yang sama sepanjang klip, kamera terkunci, tanpa reframe/pan/zoom mengikuti aksi.
3. First-frame dan last-frame sama-sama memuat prop jangkar; bila generator mendukung referensi awal+akhir, kirim keduanya.
4. Aksi duduk/berdiri/berjalan mengelilingi meja = risiko drift tinggi: pisahkan beat aksi dari beat dialog, atau kunci prop di foreground bawah frame dan kecilkan gerakan kamera jadi nol.
5. QC sebelum PASS: contact sheet 0/3/6/9 (`tools/contact_sheet.py`) diperiksa untuk persistensi setiap prop jangkar, bukan hanya hitung orang dan identitas. Prop hilang = verdict gagal kelas `drift_blocking`, retake dengan staging lebih terkunci, bukan diterima diam-diam.

## STANDAR PASCAPRODUKSI & DISTRIBUSI (bukti Episode 1 DIREMEHKAN, 2026-12-19)

1. **Protokol transport**: error generator 404/500 = kelas
   `transport`, bukan kegagalan brief. Satu retry per klip per
   batch, catat di take ledger, lanjut klip lain, kirim ulang
   batch berikutnya brief sama persis. Dilarang loop dan dilarang
   mengubah brief karena error transport.
2. **Audit identitas sadar pose**: alat audit menilai wajah
   terbesar saja; pose profil/membungkuk menghasilkan DRIFT
   palsu. First-frame wajah tokoh utama wajib 3/4 terbaca.
   Vonis DRIFT wajib diverifikasi visual sebelum retake.
3. **QC transkrip wajib**: klip PASS hanya setelah transkrip
   lokal (faster-whisper) cocok naskah; klip senyap terverifikasi
   kosong. Subtitle dibakar dari timing transkrip aktual.
4. **Pacing**: dialog selesai sekitar detik 8, dua detik
   terakhir reaksi saksi diam.
5. **Ambience klip senyap**: klip tanpa dialog wajib ambience
   zona (dari segmen non-dialog klip tetangga) agar tidak dead
   air; dicek final_qc.
6. **Backsound ducking**: skor orisinal bermotif identitas
   series, turun di bawah dialog mengikuti jendela subtitle,
   naik di beat reaksi, hening sebagai punchline pembuktian,
   loudnorm -16 LUFS true peak -1,5 dB, tanpa lirik.
7. **Watermark zona aman**: nama series semi-transparan kanan
   atas, domain tipis di bawahnya dan jelas di credit card;
   tidak menutupi wajah/subtitle, tahan crop platform.
8. **Thumbnail high-CTR**: judul satu kata raksasa, subjudul
   konflik, tiga ekspresi bercerita, teks bersih, PNG vertikal.
9. **Caption A/B + posting package**: hook, konflik, daftar
   kejanggalan, pilihan A/B komentar, teaser episode berikut,
   tautan, hashtag; paket = video final + thumbnail PNG +
   caption + subtitle.
10. **Aksesori kecil rawan hilang** (tas selempang dsb): sebut
    eksplisit di prompt, cek contact sheet; hilang dua kali =
    naik status jadi prop jangkar resmi klip tersebut.
