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
- **Dampak tiap 3–6 detik di referensi.** Luncuran, tabrakan,
  jatuh, ledakan debu/puing bergantian; tiap dampak "dijual"
  dengan debu, puing, atau blur latar. [DIGANTI untuk klip
  tempur berdialog, v1.11.0: interval dampak 1,5–3 detik, min 4
  dampak/klip 10 detik — lihat Bagian 6 DIALOG KILAT. Referensi
  tanpa dialog tidak membuktikan tempo yang cukup saat dialog
  ditambahkan.]
- **Skala shot berubah minimal tiap ±3 detik.** Dekat -> sangat
  lebar -> atas (top-down) -> siluet melawan cahaya. Lompatan
  skala berfungsi sebagai transisi; potongan keras (hard cut),
  tanpa dissolve/wipe.
- **Kamera tidak pernah diam.** Tracking rendah, orbit, pan
  mengikuti, tilt ke atas, push pelan saat jeda. Bahkan beat
  paling tenang kameranya tetap bergerak pelan.
- **Dua hold singkat di antara ledakan.** Pose menahan/mengumpulkan
  tenaga dan jalan pelan membelakangi kamera, masing-masing di
  bawah ±3 detik di referensi. [DIGANTI untuk klip tempur,
  v1.11.0: hold maks 1,5 detik; s.d. 3 detik hanya beat
  keheningan cerita tertulis `silence_story_beat`.] Hold adalah
  kontras yang membuat burst berikutnya terasa lebih cepat,
  bukan tempat istirahat panjang.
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
| 2–5 | Pertukaran di udara: terbang/meluncur (glide/dive), benturan udara, kamera aerial/top-down atau tracking vertikal |
| 5–7 | Hard cut lompat skala: jatuh terkendali dari udara, bangkit sebelum menyentuh tanah, atau sangat lebar terlempar |
| 7–9 | Serangan dari atas/bawah, dampak dengan ledakan debu/puing atau tabrakan udara terbaca |
| 9–10 | Burst penutup atau hold maks 1,5 detik: pose menahan tenaga, kamera tetap bergerak cepat [DIGANTI: hold akhir dengan kamera bergerak pelan, v1.11.0] |

Ambang lolos per klip aksi penuh:

- Minimal 4 dampak terbaca per klip aksi 10 detik (interval
  dampak 1,5–3 detik) dan 6–9 kontak terbaca per klip tempur
  (`beats[].contact_at_sec`, selaras `tempur-sinematik`; kontak
  bukan sinonim pertukaran tuntas). [DIGANTI: minimal 2 dampak
  per klip, v1.11.0 — vonis pilot pemilik: 2 dampak membuat
  dialog menggantikan pertukaran dan laga terasa lambat.]
- TEMPUR UDARA (v1.12.0): klip tempur fantasi/pahlawan wajib
  min 2 segmen `altitude=udara`; mengitari di tanah maks 1
  segmen transisi singkat. Detail Bagian 6.
- Perubahan skala/angle kamera minimal tiap ±3 detik.
- Kamera bergerak di semua segmen; shot terkunci diam = gagal
  untuk genre aksi penuh.
- Hold maksimal 1,5 detik di klip tempur dan selalu diapit
  burst; hold s.d. 3 detik hanya beat keheningan cerita
  tertulis (`silence_story_beat: true` di segmen). [DIGANTI:
  hold maksimal ±3 detik, v1.11.0.]
- Pose akhir klip adalah anchor pose awal klip berikut (rantai
  serial `AGENTS.md`); tempo tidak memutus kontinuitas.
- Pengecualian sah: klip dialog/reaksi non-tempur yang ditandai
  di manifest tidak dipaksa 4 dampak/6–9 kontak. Pengecualian
  itu tidak berlaku untuk klip tempur yang berisi dialog:
  dialog di klip tempur tunduk DIALOG KILAT Bagian 6. Dialog
  penuh tetap jarak J3/J4 (`tempur-sinematik`); instan kontak
  tetap di luar jendela baris ±0,2 detik demi kejelasan ucap,
  dampak segmen membingkai baris sebelum/sesudahnya.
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
`hold`, `pose_in`, `pose_out`, `altitude`
(tanah|udara|jatuh) (skema:
`contract/manifest.schema.json`). `tools/check_prompts.py`
menegakkan: segmen menutup durasi klip tanpa celah >0,5 detik,
segmen maks 3,5 detik, hold maks 1,5 detik (keheningan cerita
tertulis maks 3), minimal 4 dampak per klip aksi 10 detik,
6–9 kontak per klip tempur, segmen dialog `sangat_cepat`
ber-impact dan ber-udara/jatuh dengan delivery `cepat` dan
kamera tidak pelan, min 2 segmen udara per klip tempur,
mengitari tanah maks 1 segmen, kamera tidak diam. Renderer wajib mencetak baris `TEMPO KILAT`
ke prompt — tempo yang hanya diaudit checker tidak sampai ke
generator dan pilot terbukti lambat karenanya. Manifest lama
genre tempur tanpa gate hanya peringatan migrasi. Checker
merah = jangan generate; tempo tidak dinegosiasikan di prompt.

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
aksi, kecuali hold yang ditandai dan <=1,5 detik (keheningan
cerita tertulis <=3 detik).

**DIALOG KILAT (v1.11.0, vonis pilot pemilik 2026-12-20).**
Pilot klip dialog-bergerak diloloskan dengan catatan: referensi
adalah pertarungan cepat dan kilat, sedangkan setiap dialog
membuat aksi laga terasa lambat. Diagnosis: segmen dialog
`speed=cepat` tanpa impact dan hold akhir lambat membuat dialog
*menggantikan* pertukaran, bukan menumpang di atasnya; tempo
manifest juga tidak ter-render ke prompt. Aturan kilat, ditegakkan
checker saat `tempo_gate=true` pada klip tempur/aksi:

1. Dialog tidak boleh menurunkan tempo. Setiap segmen tempo yang
   tumpang tindih jendela baris `dialog`/`bark` wajib
   `speed=sangat_cepat`, dan minimal satu segmen tumpang tindih
   itu wajib `impact=true` — kontak/dampak di segmen yang sama
   dengan dialog. Segmen dialog tanpa impact = error.
2. Klip aksi min 4 dampak per 10 detik; klip tempur 6–9 kontak
   terbaca (`contact_at_sec`). Instan kontak tetap di luar
   jendela baris ±0,2 detik (kejelasan ucap, `tempur-sinematik`):
   dampak membingkai baris — serangan masuk, baris terucap sambil
   menghindar/mengitari secepat kilat, kontak berikutnya menutup
   kalimat. Yang dilarang adalah rentang dialog tanpa kejadian.
3. Hold maks 1,5 detik di klip tempur; s.d. 3 detik hanya beat
   keheningan cerita tertulis (`silence_story_beat: true`), dan
   keheningan itu sendiri adalah senjata cerita, bukan jeda
   istirahat.
4. Delivery baris dialog `cepat`; kamera selama dialog bergerak
   cepat (orbit/tracking cepat) — `camera_motion`/kamera segmen
   mengandung "pelan"/"slow" saat dialog = error.
5. Prompt hasil render wajib memuat baris `TEMPO KILAT` (jumlah
   dampak/kontak + peta segmen ber-impact); tempo yang tidak
   sampai ke generator dianggap tidak direncanakan.
[DIGANTI: segmen dialog cukup speed cepat tanpa impact, hold
maks 3 detik, kamera orbit sangat pelan saat dialog, min 2
dampak/klip — v1.10.0.]

**TEMPUR UDARA MANUSIA SUPER (v1.12.0, vonis klip 1 pemilik
2026-12-20).** Klip 1 tempo kilat diloloskan dengan catatan:
ini pertarungan manusia super, bukan cuma muter-muter seperti
anak kecil; seharusnya bertarung di atas sambil terbang dan
meluncur seperti referensi. Diagnosis: dialog kilat menaikkan
kecepatan, tetapi pola geraknya masih mengitari di tanah.
Aturan ruang vertikal untuk klip tempur fantasi/pahlawan,
ditegakkan checker saat `tempo_gate=true`:

1. Duel wajib memakai ruang vertikal: terbang, meluncur
   (glide/dive), benturan di udara, jatuh terkendali dan
   bangkit lagi, serangan dari atas/bawah. Tanah adalah tempat
   dampak dan pijakan sesaat, bukan arena utama.
2. Field segmen `altitude` wajib: `tanah|udara|jatuh`. Klip
   tempur wajib minimal 2 segmen `udara` per klip 10 detik
   (`aerial_segments_min`); segmen `jatuh` adalah transisi
   vertikal dan tidak menggantikan segmen udara.
3. Mengitari di tanah hanya transisi singkat: maks 1 segmen
   `altitude=tanah` yang aksinya mengitari/circling per klip
   (`circling_ground_max_segments`), dan tidak boleh jadi pola
   utama dialog. Pola dialog utama adalah meluncur/terbang
   mengitari di udara, kejar sejajar udara, atau benturan udara.
4. Segmen dialog kilat tetap `sangat_cepat` ber-impact dan
   sekarang juga wajib gerak vertikal/udara: minimal satu
   segmen tumpang tindih baris wajib `altitude=udara|jatuh`
   (`dialogue_segment_requires_air`). Tokoh pendukung non-
   petarung tidak ikut terbang; yang wajib udara adalah duelnya.
5. Kamera mengikuti ruang vertikal: aerial/top-down, tracking
   vertikal, tilt mengikuti jatuh/bangkit; orbit tanah datar
   sepanjang klip = gagal pola.
6. Prompt hasil render wajib memuat hukum tempur udara di baris
   TEMPO KILAT beserta penanda altitude per segmen; hukum yang
   tidak sampai ke generator dianggap tidak direncanakan.
[DIGANTI: mengitari di tanah sebagai pola utama dialog bergerak
dan template pertukaran dekat di tanah — v1.10.0/v1.11.0.]

Kategori baris (`kind` di manifest, ditegakkan checker saat
`tempo_gate=true`):

| kind | Jarak | Batas | Gerakan sah |
|---|---|---|---|
| `dialog` | J3/J4 | <=8 kata tempur, <=2,0 dtk | mengitari, kejar sejajar, menyerang, menghindar, terlempar, meluncur |
| `bark` | J0-J4 | <=3 kata, bukan turn dialog | grapple, menyerang, menghindar, jatuh; boleh menimpa kontak |
| `batin`/`komunikasi` | bebas | hemat, info panjang saja | aksi penuh jalan terus, kamera bergerak |

Pola baku, urut aman untuk generator:
1. **Meluncur mengitari di udara:** tetap J3 tetapi terbang/
   meluncur melingkar saling mengawasi di atas tanah, kamera
   aerial/tracking vertikal. [DIGANTI: mengitari berjalan di
   tanah sebagai pola utama dialog, v1.12.0 — vonis pemilik:
   pertarungan manusia super bertarung di atas sambil terbang
   dan meluncur, bukan muter-muter di tanah. Mengitari tanah
   hanya transisi maks 1 segmen per klip.]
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

Contoh klip 10 detik dialog kilat udara: 0-2 benturan udara
pembuka, lawan bicara sambil meluncur mengejar, kontak
membingkai baris; 2-5 grapple udara + bark kontak, jatuh
terkendali, dua dampak; 5-7 pisah ke J3 sambil terbang
mengitari sangat_cepat, jawaban dialog dengan benturan udara
di segmen yang sama; 7-9 serangan dari atas, dua kontak,
bangkit dari jatuh; 9-10 burst penutup atau hold <=1,5 detik.
Tiga baris terucap, >=4 dampak, 6-9 kontak, >=2 segmen udara,
nol detik adegan berhenti dan nol segmen dialog tanpa kejadian.

## 7. QC tempo sesudah generate

- Ukur klip hasil dengan `tools/motion_index.py`; bandingkan
  per segmen dengan peta gerak rencana. Motion jauh di bawah
  rencana = klip terasa lambat walau promptnya "cepat".
- Periksa frame 1 fps: dampak terbaca, blur gerak ada, skala
  berubah sesuai jadwal, hold tidak molor, kamera tidak diam.
- QC tempur udara: frame sampel membuktikan terbang/meluncur/
  benturan udara/jatuh-bangkit terbaca; klip yang isinya hanya
  mengitari di tanah = cacat ruang vertikal walau motion index
  tinggi, dicatat sebagai vonis pemilik.
- QC dialog kilat: pada detik dialog terucap, kontak/dampak
  tetap terjadi di segmen yang sama dan gerak tidak melambat
  dibanding segmen tanpa dialog; dialog yang memperlambat laga
  = cacat tempo walau barisnya persis, dicatat sebagai vonis
  pemilik untuk amendemen berikutnya, bukan diterima diam-diam.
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

## Dialog tidak menurunkan tempo tempur (v1.17.0)

Vonis pemilik 2026-12-20: dialog jangan mencegah aksi
tempurnya. Selain dialog kilat Bagian 6, checker menegakkan
`combat_dialogue_continuous` + `action_continues` per beat
berdialog + min 4 kontak/klip tempur berdialog saat gate
VFX realism menyala. Tempo terukur jalan terus; baris
menumpang micro-jeda napas di antara kontak, bukan
menggantikan pertukaran.
