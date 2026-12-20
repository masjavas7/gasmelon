---
name: "tempo-gerak-aksi"
description: "Tempo gerak aksi dari video referensi: bedah kecepatan gerakan per aksi bertimestamp (durasi, slow-motion/speed-ramp, ritme jeda-ledakan, kecepatan kamera, pose awal-akhir), susun peta gerak, lalu terjemahkan jadi aturan tempo per klip 10 detik untuk produksi orisinal dengan tokoh pemilik. Pakai saat pemilik minta meniru kecepatan gerakan/aksi video contoh, video terasa lambat, atau aksi perlu tempo terukur. Jangan pakai untuk gerak sama persis frame-per-frame dari driving video (pakai motion-control-referensi), koreografi kontak tempur itu sendiri (pakai tempur-sinematik), atau menyalin tokoh, kostum, dialog, dan aset video referensi."
---

# TEMPO GERAK AKSI — Kecepatan Gerakan Terukur, Bukan Perasaan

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

- **Scope:** mengukur tempo gerak video referensi yang boleh
  dipelajari pemilik, menyusun peta gerak bertimestamp, dan
  menerjemahkan pola temponya (bukan isi khasnya) ke shot list /
  manifest produksi orisinal.
- **Pemicu:** "tiru kecepatan gerakan video ini", "aksinya
  secepat referensi", "explore semua gerakan di video itu",
  "video saya terasa lambat".
- **Input wajib:** video referensi atau tautannya + catatan izin
  (milik sendiri / boleh dipelajari / hanya pola umum), tokoh
  utama produksi (foto/sheet dari `bible-master`), format klip
  (baku 10 detik), dan genre adegan.
- **Keluaran wajib:** peta gerak bertimestamp (Bagian 2), ringkasan
  pola tempo berangka, tabel tempo per klip 10 detik yang siap
  masuk shot list/manifest, dan daftar keterbatasan pengukuran.
- **Larangan mutlak:** menyalin tokoh, wajah, kostum khas, dialog,
  musik, logo, atau aset video referensi; mengklaim timestamp/
  dialog yang tidak benar-benar teramati; login atau melewati
  login wall/paywall untuk mengambil referensi tanpa izin pemilik
  akun; generate sebelum peta gerak dan pilot direncanakan.
- **Gerbang lolos:** setiap klaim tempo punya timestamp atau angka
  ukur; pola yang diterjemahkan lolos ambang Bagian 4; tokoh
  produksi tetap passport bible pemilik, bukan tokoh referensi.

> Prinsip inti: yang ditiru adalah *tempo dan mekanik gerak* —
> seberapa cepat, seberapa sering dampak, di mana jedanya — bukan
> siapa yang bergerak atau cerita khasnya. Kecepatan tanpa jeda
> terbaca datar; jeda singkat membuat ledakan berikutnya terasa
> lebih cepat.

## 1. Cara membedah referensi (bukti dulu, pola kemudian)

1. Tonton utuh tanpa login bila publik; bila tertutup login wall,
   berhenti di batas itu dan minta file dari pemilik. Catat durasi
   total, rasio, dan apakah video berputar (loop) — durasi loop
   diukur dari pengulangan frame, bukan ditebak.
2. Sampel berkala tetap dengan pause/play terkontrol: tiap
   3 detik hanya untuk peta kasar; aksi kunci, hold, dan dugaan
   slow-motion wajib sampel rapat (<=0,5 detik) atau frame
   matching, karena sampel 3 detik tidak bisa membuktikan durasi
   hold/ramp yang lebih pendek dari intervalnya. Timestamp
   absolut tanpa timecode dinyatakan ± toleransinya; interval
   antar-sampel yang terkontrol adalah angka yang sah.
3. Ukur gerak dengan alat bila file tersedia:
   `tools/motion_index.py VIDEO --segment 10` (beda-frame 12 fps;
   ambang serial yang sudah ada: tempur biasa >= 15, keroyokan
   >= 18). Angka motion tidak pernah mendekati nol pada video
   aksi penuh adalah temuan, bukan kesan.
4. Pisahkan observasi dari tafsiran. Dialog/musik yang tidak
   terbaca jelas ditulis "tidak terverifikasi", tidak dikarang.
   Sinkron potongan-ke-beat hanya diklaim bila terukur.

## 2. Peta gerak bertimestamp (format wajib)

Satu baris per aksi/shot, urut waktu:

| Kolom | Isi |
|---|---|
| Waktu | mulai–selesai (detik) + toleransi bila tanpa timecode |
| Aksi | gerakan persis: meluncur, bergulat, jatuh, melompat, menahan pose, dll |
| Kecepatan | lambat / normal / cepat / sangat cepat + blur gerak terlihat atau tidak |
| Ramp | slow-motion atau speed-ramp terverifikasi, dugaan, atau tidak ada |
| Kamera | diam/pan/tilt/dolly/zoom/orbit/tracking + kecepatannya + skala shot |
| Pose | pose awal -> pose akhir, arah gerak di frame |
| Dampak | tabrakan/jatuh/ledakan debu-puing, atau jeda (hold) |

Peta gerak selesai bila seluruh durasi tercakup tanpa celah yang
tidak dijelaskan; bagian yang tertutup UI/login wall ditandai
sebagai celah, bukan diisi tebakan.

## 3. Pola tempo yang terbukti (studi referensi 2026-12-20)

Dari bedah video aksi publik ±44 detik (9:16, tanpa dialog
terbaca, musik instrumental cepat), pola terukurnya:

- **Hook = aksi sudah berjalan.** Detik pertama bukan judul atau
  perkenalan: tokoh sudah terlempar/meluncur. Penonton masuk di
  tengah dampak.
- **Dampak tiap 3–6 detik.** Luncuran, tabrakan, jatuh, ledakan
  debu/puing bergantian; tiap dampak "dijual" dengan debu, puing,
  atau blur latar. Tidak ada rentang panjang tanpa kejadian.
- **Skala shot berubah minimal tiap ±3 detik.** Dekat -> sangat
  lebar -> atas (top-down) -> siluet melawan cahaya. Lompatan
  skala berfungsi sebagai transisi; potongan keras (hard cut),
  tanpa dissolve/wipe.
- **Kamera tidak pernah diam.** Tracking rendah, orbit, pan
  mengikuti, tilt ke atas, push pelan saat jeda. Bahkan beat
  paling tenang kameranya tetap bergerak pelan.
- **Dua hold singkat di antara ledakan.** Pose menahan/mengumpulkan
  tenaga dan jalan pelan membelakangi kamera, masing-masing di
  bawah ±3 detik. Hold adalah kontras yang membuat burst
  berikutnya terasa lebih cepat, bukan tempat istirahat panjang.
- **Kecepatan diubah lewat potongan dan hold, bukan ramp.**
  Slow-motion hanya dugaan pada satu beat siluet melayang;
  selebihnya tempo naik-turun karena cut ke skala lain dan jeda
  pose. Jangan menjanjikan speed-ramp generator tanpa pilot.
- **Blur gerak konstan** pada anggota badan dan latar depan
  menjual kecepatan; frame yang terlalu tajam pada aksi cepat
  terbaca lambat.
- **Struktur loop tanpa resolusi:** dampak pembuka -> pergulatan
  dekat -> jatuh/tabrak beruntun -> ledakan -> hold kumpul tenaga
  -> benturan puncak -> aftermath singkat -> tenang sebentar ->
  serbuan berhadapan yang menyambung kembali ke aksi awal.

Angka ambang pola ini terkunci di `contract/rules.yaml`
(`tempo_gerak`); prosa di skill lain merujuk ke sini dan ke sana,
tidak menyalin angka berbeda.

## 4. Template tempo per klip 10 detik (gerbang)

Terjemahan pola Bagian 3 ke satu klip produksi orisinal:

| Detik | Isi wajib |
|---|---|
| 0–2 | Mulai di tengah dampak: tokoh meluncur/terlempar/menyerang melintasi frame, kamera tracking rendah, debu/puing ikut |
| 2–5 | Pergulatan/pertukaran dekat, kamera orbit, anggota badan menyapu horizontal dengan blur |
| 5–7 | Hard cut lompat skala: aerial/top-down jatuh atau sangat lebar terlempar |
| 7–9 | Dampak dengan ledakan debu/puing atau tabrakan terbaca |
| 9–10 | Hold singkat: pose menahan tenaga atau membelakangi kamera, kamera tetap bergerak pelan |

Ambang lolos per klip aksi penuh:

- Minimal 2 dampak terbaca per klip 10 detik (interval dampak
  3–6 detik); klip tanpa dampak hanya sah sebagai hold yang
  ditandai di manifest.
- Perubahan skala/angle kamera minimal tiap ±3 detik.
- Kamera bergerak di semua segmen; shot terkunci diam = gagal
  untuk genre aksi penuh.
- Hold maksimal ±3 detik dan selalu diapit burst.
- Pose akhir klip adalah anchor pose awal klip berikut (rantai
  serial `AGENTS.md`); tempo tidak memutus kontinuitas.
- Pengecualian sah: klip dialog/rekasi yang ditandai di manifest
  tidak dipaksa 2 dampak; kameranya tetap bergerak sekecil push/
  orbit pelan supaya speaker-lock dan geometri face-to-face tidak
  rusak oleh gerakan kamera besar. Dialog tetap hanya pada jarak
  J3/J4 (`tempur-sinematik`), bukan di tengah kontak.
- Kategori kecepatan wajib konsisten: `lambat` = hold/jalan
  tenang, `normal` = gerak manusia biasa terbaca penuh, `cepat`
  = pertukaran/gestur dengan blur sebagian, `sangat_cepat` =
  melintasi frame/tabrak dengan blur kuat. Kategori tanpa bukti
  blur/jarak tempuh per detik adalah label kosong.

### Field manifest dan checker (wajib, bukan prosa)

Episode aksi baru menyalakan `project.tempo_gate=true`. Tiap
klip aksi (mode tempur/cepat/keroyokan/blockbuster/gang/duel/
hook/cliffhanger) wajib `clip.tempo.segments[]` dengan field
`start_sec`, `end_sec`, `action`, `speed`
(lambat|normal|cepat|sangat_cepat), `camera`, `scale`, `impact`,
`hold`, `pose_in`, `pose_out` (skema:
`contract/manifest.schema.json`). `tools/check_prompts.py`
menegakkan: segmen menutup durasi klip tanpa celah >0,5 detik,
segmen maks 3,5 detik, hold maks 3 detik, minimal 2 dampak per
klip 10 detik, kamera tidak diam. Manifest lama genre tempur
tanpa gate hanya peringatan migrasi. Checker merah = jangan
generate; tempo tidak dinegosiasikan di prompt.

## 5. Menerapkan ke tokoh pemilik

1. Tokoh produksi datang dari foto/sheet pemilik lewat
   `bible-master`: passport wajah, rambut, kacamata, dan kostum
   terkunci verbatim. Tempo referensi tidak mengubah identitas.
2. Sesuaikan aksi dengan tokoh dan kostumnya. Kostum formal
   (blazer, kacamata) yang dipakai bertarung harus diputuskan di
   bible: tetap dipakai sebagai ciri khas dengan risiko lepas/
   rusak yang direncanakan per klip, atau ganti kostum aksi lewat
   sheet versi baru. Keputusan itu milik pemilik, bukan generator.
3. Tulis tempo sebagai field manifest/shot list per klip (detik,
   aksi, kecepatan, kamera, pose awal-akhir), bukan kata sifat
   bebas seperti "cepat dan seru" di prompt. Prompt adalah hasil
   render manifest (`kompilator-narasi-prompt`).
4. Koreografi kontaknya sendiri mengikuti `tempur-sinematik`
   (jarak J0–J4, dialog hanya J3/J4); skill ini mengatur tempo
   dan ritmenya, bukan menggantikan hukum tempur.
5. Pilot klip risiko terbesar dulu (`gerbang-janji-produksi-video`)
   sebelum batch: klip dengan dampak + lompat skala + hold dalam
   10 detik adalah pilot yang jujur untuk tempo ini.

## 6. Dialog bergerak — adegan tidak berhenti untuk bicara

Bottleneck lama: dialog wajib pisah ke J3/J4 lalu dua tokoh diam
berhadapan, sehingga aksi berhenti tiap ada baris. Amendemen
2026-12-20 (keputusan pemilik): dialog dipindah ke dalam gerakan.

**Aturan 2 dari 3 bergerak.** Saat baris terucap, minimal dua
dari tiga ini bergerak: badan pembicara, badan lawan, kamera.
Dua tokoh diam berhadapan hanya untuk dialog = gagal di klip
aksi, kecuali hold yang ditandai dan <=3 detik.

Kategori baris (`kind` di manifest, ditegakkan checker saat
`tempo_gate=true`):

| kind | Jarak | Batas | Gerakan sah |
|---|---|---|---|
| `dialog` | J3/J4 | <=8 kata tempur, <=2,0 dtk | mengitari, kejar sejajar, menyerang, menghindar, terlempar, meluncur |
| `bark` | J0-J4 | <=3 kata, bukan turn dialog | grapple, menyerang, menghindar, jatuh; boleh menimpa kontak |
| `batin`/`komunikasi` | bebas | hemat, info panjang saja | aksi penuh jalan terus, kamera bergerak |

Pola baku, urut aman untuk generator:
1. **Mengitari:** tetap J3 tetapi berjalan melingkar saling
   mengawasi, kamera orbit. Pengganti langsung diam berhadapan.
2. **Terpotong dampak:** kalimat mulai sebelum serangan, terpotong
   tangkisan/tabrak, selesai sesudahnya; dua baris sebab-akibat,
   bukan satu baris panjang di jeda.
3. **Tanya-jawab lintas gerakan:** A bicara sambil menyerang, B
   menjawab sambil menghindar/terlempar. Potongan mengikuti yang
   bergerak, bukan two-shot diam.
4. **Bark kontak:** seruan 1-3 kata saat grapple/kontak; mulut
   tidak wajib lip-sync sempurna di tengah blur.
5. **Grapple berbisik:** badan terkunci tetapi berjuang (kaki
   bergeser, debu naik), kamera orbit dekat, ancaman pelan.
6. **Kejar sejajar:** berlari/terbang searah berdampingan sambil
   bicara, kamera tracking samping, wajah profil terbaca.
7. **Jawaban berupa aksi:** ejekan dijawab serangan, pertanyaan
   dijawab bukti visual. Separuh dialog hilang, tempo naik.

Field wajib tiap baris saat `tempo_gate=true`: `kind`, `motion`
(mengitari|menyerang|menghindar|grapple|kejar_sejajar|terlempar|
meluncur|jatuh|hold|aksi_penuh), `moving_elements` minimal 2
dari pembicara|lawan|kamera, `camera_motion`, dan `distance`.
Checker menolak motion diam, moving_elements <2, bark >3 kata,
dan dialog penuh di luar J3/J4. Uji 5 pintu dan speaker-lock
tetap berlaku: wajah pembicara terbaca di awal/akhir baris, blur
di anggota badan, bukan di wajah. Lip-sync saat bergerak adalah
risiko pilot klip pertama, bukan janji.

Contoh klip 10 detik: 0-2 lawan bicara sambil mengejar tokoh
yang meluncur; 2-5 grapple + bark kontak; 5-7 pisah ke J3 sambil
mengitari, jawaban dialog; 7-9 serangan balasan sebagai akibat;
9-10 hold napas. Tiga baris terucap, nol detik adegan berhenti.

## 7. QC tempo sesudah generate

- Ukur klip hasil dengan `tools/motion_index.py`; bandingkan
  per segmen dengan peta gerak rencana. Motion jauh di bawah
  rencana = klip terasa lambat walau promptnya "cepat".
- Periksa frame 1 fps: dampak terbaca, blur gerak ada, skala
  berubah sesuai jadwal, hold tidak molor, kamera tidak diam.
- Cacat tempo diperbaiki di fase pemiliknya (shot list/manifest),
  bukan ditambal speed-ramp edit tanpa keputusan pemilik; ramp
  edit mengubah durasi dialog dan gerbang audio.
- Laporan menyebut angka: interval dampak terukur, jumlah
  perubahan skala, durasi hold, motion index per segmen, dan
  versi skill dari `skills.lock.json`.

## 8. Batas kejujuran

- Timestamp dari video tanpa timecode adalah ± toleransi yang
  dinyatakan; jangan menulis presisi palsu.
- Satu video referensi membuktikan pola video itu, bukan hukum
  semua video aksi. Pola baru dari referensi lain masuk sebagai
  amendemen bertanggal dengan buktinya.
- Meniru tempo tidak memberi hak atas tokoh, kostum, dialog,
  musik, atau aset referensi. Ragu soal hak = berhenti dan tanya
  pemilik (`reverse-engineering` Bagian 1).
