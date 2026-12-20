---
name: "still-keyframe-storyboard"
description: "Skill khusus still/keyframe/storyboard gasmelon: membuat character still/sheet tokoh (wajah, kostum, proporsi, skala tubuh), scene still (lokasi, cahaya, skala lingkungan), storyboard panel per shot (urutan shot film, kesinambungan antar-panel), dan keyframe final per klip sebagai first frame image-to-video — dengan keputusan shot sebelum prompt (tujuan shot, ukuran shot, sudut dan tinggi kamera, lensa dan jarak, komposisi vertikal 9:16), skala terukur berjangkar perbandingan tubuh (petani utuh tidak lebih besar dari lengan bawah raksasa, kaki raksasa melintasi beberapa petak, gubuk setinggi mata kaki), audit skala foreground dekat kamera, QC still per aspek termasuk uji skala yang bisa dicek mata, iterasi satu variabel, dan serah-terima ke image-to-video. Pakai untuk membuat, merevisi, atau menilai character still, scene still, storyboard panel, atau keyframe klip apa pun sebelum generate video. Jangan pakai untuk menulis cerita/dialog (narasi-micro-drama), memutuskan shot list dari nol (sutradara-film), menetapkan canon/sheet wajib berisi apa (bible-master), kriteria manusia fotorealistik (realisme-sinematik), atau generate video langsung tanpa still lolos QC."
---

# STILL KEYFRAME STORYBOARD — Gambar Dulu yang Benar, Baru Video

Skill ini pemilik *craft* gambar diam gasmelon: bagaimana sebuah
still dibuat agar benar-benar mengimplementasikan film yang akan
dibuat. Empat artefaknya berurutan dan tidak dilompati:
**character still** (tokoh terkunci), **scene still** (lokasi
terkunci), **storyboard panel** (urutan shot terkunci), **keyframe
final per klip** (first frame image-to-video). Video tidak pernah
dipakai memperbaiki still yang salah; still yang salah diperbaiki
di tahap gambar yang murah, sebelum kredit video terbakar.

Pelajaran yang melahirkan skill ini (2026-12-20): keyframe
folklore v1 lolos realisme manusia, tetapi GAGAL skala menurut
pemilik — petani foreground terlalu besar (seharusnya sangat
kecil, tidak lebih besar dari lengan bawah raksasa) dan pematang
sawah terlalu besar skalanya sehingga raksasa tampak berdiri di
pematang. Keyframe v2 mengoreksi petani/petak menjadi kecil,
tetapi padi di depan kamera berukuran sangat besar sehingga skala
terasa tebal/rusak: foreground framing raksasa bertabrakan dengan
skala subjek raksasa, penonton membaca daun raksasa = dunia ikut
membesar. Kesimpulannya: keyframe saja bisa sudah salah, mulai
dari shot-nya dilihat dari mana (wide, drone, sudut kamera), cara
pengambilan, dan skala. Keputusan itu dibuat tertulis sebelum
prompt, bukan diharapkan muncul dari kata sifat "giant/tiny/epic".

Satu aturan hanya ditulis utuh di satu skill; di sini dirujuk,
tidak diduplikasi: canon dan isi sheet wajib di
[bible-master](../bible-master/SKILL.md), cerita/dialog di
[narasi-micro-drama](../narasi-micro-drama/SKILL.md), keputusan
shot list/blocking di [sutradara-film](../sutradara-film/SKILL.md),
routing genre di
[sutradara-lintas-genre](../sutradara-lintas-genre/SKILL.md),
kriteria manusia fotorealistik dan QC terlihat-AI di
[realisme-sinematik](../realisme-sinematik/SKILL.md), manifest/
checker/render di
[kompilator-narasi-prompt](../kompilator-narasi-prompt/SKILL.md),
gerbang izin generate di
[gerbang-janji-produksi-video](../gerbang-janji-produksi-video/SKILL.md),
standar umum di
[standar-produksi-video](../standar-produksi-video/SKILL.md),
strategi perhatian di
[attention-war](../../contract/attention-war.md), routing dan
angka resmi di [AGENTS.md](../../AGENTS.md) dan
[rules.yaml](../../contract/rules.yaml). Batasnya tegas:
bible-master menetapkan *apa* yang wajib ada, sutradara-film
memutuskan *shot apa*, skill ini mengeksekusi *gambarnya*,
realisme-sinematik menilai *manusianya*, kompilator menegakkan
*manifestnya*.

## Kontrak pemakaian

**Presedensi global (AGENTS.md, identik di semua skill):** (1)
keselamatan dan izin pemilik pada tugas ini; (2) L0 Attention War
(`contract/attention-war.md`): perhatian siapa, hook, friction,
distribusi, analytics — produksi melayani strategi perhatian,
bukan sebaliknya; (3) `AGENTS.md` untuk routing, kuota, izin,
berhenti, laporan; (4) skill genre/episode spesifik, dengan
master bible/state episode sebagai sumber fakta canon; (5)
`standar-produksi-video` sebagai standar umum; (6) lampiran,
contoh, dan pelajaran bertanggal. Amendemen menandai
`[DIGANTI: ...]` atau menghapus aturan lama, bukan menumpuk.
Canon tokoh: state episode/master bible menang; tokoh mati tidak
dihidupkan kembali tanpa keputusan eksplisit pemilik tercatat di
bible.

- **Kewajiban baca sebelum generate:** agent yang akan
  menggenerate still/keyframe wajib membaca aturan repo yang
  berlaku sebelum generate apa pun: `AGENTS.md`, skill ini utuh,
  skill genre terpilih, `realisme-sinematik` untuk mode
  fotorealistik, dan bagian manifest/checker di
  `kompilator-narasi-prompt`. Generate dari ingatan atau prompt
  contoh lama tanpa membaca aturan berlaku adalah pelanggaran
  alur, walau hasilnya kebetulan bagus.
- **Scope:** keputusan shot still, character still/sheet, scene
  still, storyboard panel, keyframe final, skala terukur dan
  audit foreground, QC still, iterasi satu variabel, dan paket
  serah-terima image-to-video. Di luar scope: isi canon wajib
  (bible-master), penulisan cerita (narasi-micro-drama),
  keputusan shot list (sutradara-film), kriteria fotorealistik
  (realisme-sinematik), anatomi manifest (kompilator), dan
  generate video itu sendiri (gerbang + generator).
- **Pemicu:** permintaan membuat/merevisi/menilai character
  still, character sheet, scene still/plate, storyboard panel,
  atau keyframe/first frame; fase 1 (still tokoh/lokasi) dan
  fase 3 (panel + keyframe dari shot list) setiap produksi;
  keyframe ditolak pemilik karena shot/skala/komposisi.
- **Input wajib:** master bible + sheet canon (`bible-master`),
  shot list/blocking (`sutradara-film`) untuk panel/keyframe,
  brief genre + mode realisme/stilisasi tertulis, dan keputusan
  shot Bagian 1 terjawab per still. Tanpa keputusan shot
  tertulis, tidak ada still yang boleh digenerate.
- **Satuan generate & kuota (satu cara hitung):** still gambar
  tidak menghitung kuota video; klip video **10 detik**, kuota
  maks **6 klip video sukses per instruksi pemilik yang
  mengizinkan generate**. Batas percobaan still per artefak
  ditetapkan tertulis sebelum generate pertama (baku: maks 4
  gambar per gerbang, iterasi satu variabel per putaran);
  melewati batas = berhenti dan eskalasi ke pemilik, bukan
  generate terus sampai kebetulan bagus.
- **Berhenti 403/kuota:** generator menolak (403/kuota/wilayah)
  = berhenti, jangan mengulang permintaan yang sama pada
  giliran yang sama, laporkan error persisnya dan pilihan nyata
  ke pemilik.
- **Keluaran wajib:** keputusan shot tertulis per still;
  character still + scene still terkunci (file + sha256);
  storyboard panel berurutan dengan anotasi; keyframe final per
  klip berstatus lolos QC (file + hash + `approved_by` +
  `approved_at` + `keyframe_qc`); vonis QC Bagian 9 per aspek
  dengan bukti ukur; paket serah-terima Bagian 10; laporan
  format AGENTS.md.
- **Larangan mutlak:** generate still tanpa keputusan shot
  tertulis; kata sifat skala tanpa rasio ("giant", "tiny",
  "epic wide") sebagai satu-satunya pengatur skala; pembanding
  skala yang bukan aset terkunci; foreground framing besar
  untuk subjek berskala raksasa tanpa audit Bagian 6;
  meneruskan drift panel/klip sebelumnya menjadi master baru;
  mengulang prompt yang sama persis sesudah gagal; menyatakan
  keyframe lolos sebelum QC skala diukur dan pemilik menilai;
  text-to-video klip tokoh fotorealistik (realisme-sinematik
  Bagian 3) — skill ini tidak memberi izin itu.
- **Gerbang lolos/gagal QC:** QC Bagian 9 plus ambang AGENTS.md.
  **GAGAL** = ≥1 cacat FATAL (skala pembanding melanggar batas
  tubuh, foreground merusak skala, identitas/kostum drift dari
  reference, geografi lokasi berubah, shot tidak terbaca
  tujuannya): berhenti di gerbang itu, perbaiki satu variabel,
  jangan lanjut ke gerbang berikutnya. **LOLOS** = 0 fatal dan
  pemilik menyetujui still/panel/keyframe. **LOLOS DENGAN
  PERINGATAN** = 0 fatal + cacat mayor tertulis satu per satu
  dan diterima pemilik. Vonis akhir hanya pemilik; agent QC
  teknis lebih dulu dengan bukti ukur.

## 1. Keputusan shot sebelum prompt (teks, 0 kredit)

Setiap still dimulai dari keputusan shot tertulis. Prompt adalah
terjemahan keputusan ini, bukan tempat keputusan dibuat. Enam
pertanyaan wajib terjawab per still/panel/keyframe:

1. **Tujuan shot:** apa yang harus dibaca penonton dalam 1 detik
   — skala, wajah/emosi, aksi, geografi, atau hubungan dua
   tokoh? Satu still satu tujuan utama. Panel yang sekaligus
   close-up wajah raksasa dan establishing sawah akan gagal
   dua-duanya.
2. **Ukuran shot:** extreme wide (geografi + skala), wide
   (tokoh utuh + lingkungan), medium (interaksi), close-up
   (emosi), insert (detail tangan/benda). Ukuran dipilih dari
   tujuan, bukan dari kebiasaan.
3. **Sudut dan tinggi kamera:** mata manusia di tanah/lumpur,
   rendah mendongak, sejajar mata tokoh, tinggi/drone, POV
   tokoh. Nyatakan siapa yang "memegang kamera" dan di mana ia
   berdiri; kamera tanpa posisi menghasilkan skala tanpa
   jangkar.
4. **Lensa dan jarak:** wide mempertegas kedalaman dan
   membesarkan objek dekat kamera; normal terbaca wajar;
   telephoto memampatkan foreground-background. Jarak kamera
   ke subjek dan ke pembanding skala dinyatakan, karena
   perspektif — bukan kata sifat — yang menentukan ukuran
   relatif di gambar.
5. **Komposisi vertikal 9:16:** subjek di zona aman, kepala
   tidak terpotong tanpa maksud, ruang arah pandang/gerak,
   foreground/midground/background masing-masing berisi apa.
   Semua panel satu episode memakai rasio sama.
6. **Skala terukur:** rasio dan batas tubuh Bagian 6 tertulis
   sebelum generate, termasuk siapa pembandingnya dan di bidang
   kedalaman mana ia berdiri.

### Tabel keputusan shot (baku, sesuaikan tertulis)

| Tujuan | Ukuran | Sudut/kamera | Lensa/jarak | Risiko skala |
|---|---|---|---|---|
| Bukti skala raksasa | extreme wide | mata petani di lumpur, mendongak sedikit | normal, jauh; pembanding sebidang kaki/lengan raksasa | foreground dekat membesarkan pembanding |
| Geografi lokasi | extreme wide | tinggi/drone terkendali | wide, jauh di atas | raksasa kehilangan dominasi; baseline kaki hilang |
| Interaksi dua tokoh | wide–medium | sejajar bidang tanah bersama | normal | tokoh kecil lebih dekat kamera terbaca besar |
| Emosi manusia | medium–close | sejajar mata tokoh | normal–tele pendek | skala lingkungan tidak terbukti; jangan klaim |
| Detail sebab-akibat | insert | dekat objek, sudut saksi | normal | benda insert tanpa pembanding = ukuran bebas |
| Ancaman dari atas | wide | rendah di tanah, subjek menutupi langit | wide hati-hati | kaki/baseline terpotong, skala mengambang |

Drone/high angle sah untuk geografi, bukan jalan pintas
"sinematik": ia mengecilkan dominasi subjek raksasa dan
menyembunyikan baseline. Low angle memperkuat raksasa tetapi
dapat menyembunyikan ukuran pematang/tanah. Pilihan dinyatakan
beserta trade-off-nya di keputusan shot.

## 2. Character still: tokoh terkunci sebelum scene

Character still adalah paket referensi, bukan satu gambar
cantik. Isi canon wajib milik `bible-master`; bagian ini cara
membuatnya:

1. **Canonical full-body** satu baseline: tokoh utuh, latar
   polos/netral, cahaya netral agar tidak mengontaminasi scene,
   proporsi tubuh terbaca (kepala terhadap tubuh, panjang
   lengan, ukuran telapak/kaki).
2. **Face close-up** pembawa identitas: wajah, ciri stabil,
   umur terbaca. Untuk mode fotorealistik kriteria manusianya
   milik `realisme-sinematik`.
3. **Kostum/siluet:** full-body kostum terkunci, back view bila
   tokoh sering membelakangi kamera, props khas terisolasi.
4. **Turnaround satu baseline:** depan/samping/tiga-perempat/
   belakang tinggi sama; kepala, bahu, pinggul, lutut, telapak
   sejajar masuk akal antar-view. View yang diam-diam lebih
   besar = gagal.
5. **Expression sheet** hanya artefak tahap gambar; tidak
   dipakai sebagai referensi video (wajah grid mengontaminasi).
6. **Skala tubuh tertulis:** tinggi tokoh dalam satuan dunia
   cerita, rasio terhadap manusia normal, panjang lengan bawah,
   ukuran telapak/kaki. Tokoh raksasa dinyatakan angkanya,
   bukan hanya "giant". Pembanding skala (petani, figuran)
   adalah aset tokoh sendiri dengan still + hash terkunci,
   bukan figuran karangan di prompt keyframe.

Identity block pendek + wardrobe lock diulang verbatim antar-
still; yang berubah hanya pose, aksi, tempat, kamera, cahaya.
Bila referensi gambar terlampir, jangan deskripsikan ulang wajah
panjang lebar dalam prosa — dua sumber identitas membuat model
mengompromikan keduanya. Sheet komposit adalah artefak desain;
referensi final yang diserahkan ke generator adalah view
individual resolusi penuh agar detail tidak hancur. Varian
kostum/keadaan (basah, kotor, berubah usia) adalah paket
referensi baru bernama eksplisit, bukan drift diam-diam.

## 3. Scene still: lokasi terkunci sebagai set + light contract

Scene still dibuat tanpa tokoh lebih dulu, agar geografi dan
skala lingkungan terbukti sebelum tokoh masuk:

1. **Establishing wide** lokasi utuh: geografi, horizon,
   penanda tetap (gubuk, kelapa, pintu, jalan), arah elemen
   berulang (pematang, rel, gang).
2. **Detail area aksi:** bidang tanah tempat tokoh akan berdiri/
   bergerak, dengan ukuran elemen lingkungan terhadap manusia
   normal dinyatakan (tinggi pematang terhadap mata kaki/betis
   petani, lebar pematang terhadap telapak kaki).
3. **Varian cahaya/mood** bila episode memakai lebih dari satu
   jam/cuaca: satu still per keadaan, bukan diimprovisasi per
   klip.
4. **Set lock:** posisi elemen tetap disalin sama antar-still;
   elemen yang berpindah sendiri adalah cacat kontinuitas.
5. **Light contract:** arah dan tinggi key light, temperatur
   warna, arah/panjang bayangan, jam yang dinamai. Semua still
   satu scene menerima cahaya yang sama; bayangan yang
   bertentangan membocorkan tempelan.

Uji scene still tanpa tokoh: lokasi harus sudah terbaca ukurannya
— pematang terbaca pematang (bukan jalan/panggung), pintu
terbaca pintu manusia, petak terbaca petak. Bila lingkungan
sendiri skalanya ragu, tokoh raksasa di dalamnya pasti ragu.

## 4. Storyboard panel: rantai keadaan, bukan kumpulan gambar

Panel dieksekusi dari shot list `sutradara-film`; skill ini
membuat gambarnya dan menjaga rantainya:

1. **Satu panel satu shot**, bernomor urut film, rasio sama
   (9:16), anotasi wajib: shot size, sudut/kamera, movement
   yang disiapkan, durasi, aksi, dialog/SFX bila ada, refs
   yang dipakai, tujuan shot Bagian 1.
2. **Staging call, bukan prompt bebas:** lampirkan character
   still + scene still terkunci; teks panel hanya berisi aksi,
   framing, dan cahaya yang berubah. Identitas dan geografi
   tidak ditulis ulang dari nol per panel.
3. **Entry/exit state:** keadaan awal dan akhir panel (posisi,
   arah hadap, keadaan properti/lingkungan) tertulis; panel
   berikutnya mulai dari exit state itu. Motivasi cut
   dinyatakan: kenapa shot berganti di titik ini.
4. **Kontinuitas antar-panel:** sumbu 180°, arah layar,
   eyeline, match-on-action, sisi kiri/kanan tokoh, cahaya
   scene yang sama. Ritme ukuran shot dijaga: establishing
   saat lokasi berubah, jangan tiga shot seukuran berturut-
   turut tanpa maksud, close-up untuk puncak emosi.
5. **Frame penentu saja:** tidak semua panel wajib digenerate
   penuh; panel risiko terbesar (skala, identitas, aksi sulit)
   digenerate dan di-QC lebih dulu. Grid panel padat (mis.
   3×3) hanya artefak perencanaan; detail vertikal 9:16 dan
   skala tidak dinilai dari grid kecil.
6. **Master asset firewall:** panel/keyframe selalu diturunkan
   dari master asset bersih (character still + scene still +
   panel disetujui terdekat), tidak pernah dari frame hasil
   video yang drift. Panel 3 drift diperbaiki dari master,
   bukan diteruskan ke panel 4.

## 5. Keyframe final: first frame yang membekukan momen

Keyframe final adalah frame pertama persis klipnya, bukan
poster:

1. Turunan panel terpilih + character still + scene still;
   invariant tokoh/lokasi dinyatakan, yang berubah hanya pose/
   momen yang dibekukan.
2. Momen dibekukan **sebelum** aksi utama, sehingga prompt
   video tinggal menggerakkannya (satu gerakan utama disiapkan
   di keyframe: kaki terangkat sebelum menapak, tangan sebelum
   menahan, tatapan sebelum reaksi).
3. Keputusan shot Bagian 1 + skala Bagian 6 lolos QC Bagian 9
   dan disetujui pemilik; file + sha256 + `approved_by` +
   `approved_at` + `keyframe_qc` tercatat di manifest
   (`first_frame`). Keyframe contoh/placeholder ditandai jujur
   bukan persetujuan pemilik.
4. Satu keyframe satu klip; klip gerak kontinu yang perlu
   kendali memakai keyframe awal + akhir, hard cut cukup awal.

## 6. Skala terukur dan audit foreground

Skala adalah rasio yang ditulis sebelum generate dan diukur
sesudahnya. Kata "giant/tiny/huge" tanpa rasio bukan pengaturan
skala.

### Jangkar wajib subjek berskala tidak biasa

Tulis di brief + `project.scale_anchor` manifest, dengan
perbandingan tubuh eksplisit dan batas maksimum. Contoh baku
raksasa folklore (standar pemilik 2026-12-20):

- tinggi petani utuh **≤ panjang lengan bawah raksasa**, dan
  petani hanya setinggi mata kaki raksasa;
- satu telapak kaki raksasa **lebih lebar dari beberapa petak
  sawah** dan melintasi beberapa pematang sekaligus; pematang
  adalah garis tipis di bawah jari kakinya, bukan pijakan;
- tinggi pematang hanya sampai mata kaki/betis petani; lebar
  pematang lebih sempit dari panjang telapak kaki raksasa;
- gubuk hanya setinggi mata kaki raksasa; kepala raksasa
  setinggi/melewati pucuk kelapa;
- petani, pematang, dan kaki/lengan bawah raksasa berbagi
  baseline/bidang tanah yang terbaca, pada bidang kedalaman
  yang sama atau berdekatan — bukan petani jauh lebih dekat ke
  kamera.

Checker menegakkan bentuknya: `scale_anchor` subjek raksasa
wajib memuat perbandingan tubuh berbatas (pola "≤ … lengan/
tangan/mata kaki/betis/telapak … raksasa" atau rasio angka
terhadap manusia/petani); frasa bebas "petani foreground
pembanding" ditolak. Angka rasio terhadap gubuk/kelapa boleh
menyertai, tidak menggantikan batas tubuh.

### Audit foreground dekat kamera

Elemen foreground dekat kamera (daun padi out-of-focus, ranting,
pagar, bahu orang) adalah alat framing yang berbahaya untuk
skala: ia membesar karena dekat, dan penonton membacanya
sebagai ukuran dunia.

- **Subjek berskala raksasa: foreground framing besar
  DILARANG** kecuali disengaja dan terukur tertulis. Daun padi
  raksasa di depan kamera bertabrakan dengan raksasa manusia:
  dunia ikut membesar, skala subjek runtuh (kegagalan keyframe
  v2, 2026-12-20: petani/petak sudah kecil, padi foreground
  sangat besar, skala terasa tebal/rusak).
- Setiap elemen foreground diaudit skalanya terhadap subjek:
  seberapa besar ia di gambar dibanding tubuh pembanding dan
  subjek, seberapa dekat ia ke kamera, dan apakah ukurannya
  masuk akal untuk bendanya. Foreground yang lebih besar dari
  pembanding manusia tanpa alasan jarak yang terbaca = gagal.
- Foreground yang sah untuk skala raksasa: elemen kecil yang
  membuktikan kedalaman tanpa membesar (tepi petak, riak air,
  bayangan), atau foreground manusia pembanding yang ukurannya
  tetap di bawah batas tubuh Bagian 6 walau dekat kamera —
  dan itu pun lebih aman dipindah sebidang dengan kaki/lengan
  subjek.
- Lensa wide + foreground dekat adalah resep pembanding
  membesar. Bila pembanding harus di foreground, jauhkan dari
  kamera, pakai lensa normal, dan ukur hasilnya (Bagian 9).

### Contoh salah–benar (kejadian nyata 2026-12-20)

- **Salah v1:** petani foreground setinggi pinggang raksasa,
  pematang selebar jalan, raksasa tampak berdiri di pematang.
  Sebab: `scale_anchor` hanya "8x gubuk, petani foreground
  pembanding" tanpa batas tubuh; petani bukan aset terkunci;
  perspektif foreground membesarkannya.
- **Salah v2:** petani dan petak sudah kecil, tetapi daun padi
  out-of-focus di depan kamera sangat besar dan tebal. Sebab:
  foreground framing warisan prompt lama tidak diaudit terhadap
  skala subjek baru.
- **Benar:** petani utuh ≤ lengan bawah raksasa dan setinggi
  mata kakinya, sebidang tanah dengan kaki raksasa; petak
  kecil-kecil seperti papan catur, kaki melintasi beberapa
  petak; pematang garis tipis; gubuk setinggi mata kaki; tanpa
  foreground daun raksasa; hubungan "manusia sangat kecil vs
  manusia raksasa realistis" terbaca di thumbnail ponsel tanpa
  zoom.

## 7. Cahaya, imperfection, dan negative still

- Satu sumber cahaya dinamai per scene still dan diwarisi
  panel/keyframe (light contract Bagian 3): arah, tinggi,
  temperatur, bayangan. Cahaya yang berubah sendiri antar-
  panel adalah cacat kontinuitas.
- Imperfection terkendali dipilih dari daftar tetap proyek
  (`imperfection_set`) dan diulang: kulit/kain lived-in, latar
  kerja tidak rapi, langit boleh overexposed, subjek
  berperilaku bukan berpose. Imperfection foreground tidak
  boleh melanggar audit Bagian 6.
- Mode fotorealistik memakai negative anti-CGI verbatim
  `realisme-sinematik` Bagian 5; mode stilisasi memakai
  negative style bible genre-nya. Negative tidak menggantikan
  keputusan shot dan rasio skala.
- Teks/logo pada pakaian, papan, atau latar dilarang kecuali
  canon menetapkannya dan ejaannya di-QC per karakter.

## 8. Prompt still: urutan baku

Prompt still disusun dari keputusan, dengan urutan tetap agar
framing tidak kalah oleh gaya:

1. Ukuran shot + sudut/tinggi kamera + posisi kamera.
2. Subjek + aksi/pose yang dibekukan + blocking kiri/tengah/
   kanan, dekat/jauh, arah hadap.
3. Pembanding skala + rasio/batas tubuh Bagian 6 + bidang
   kedalaman pembanding.
4. Setting dari scene still terkunci + elemen tetap.
5. Lensa/jarak + komposisi 9:16 + foreground yang diaudit.
6. Cahaya light contract + imperfection terpilih.
7. Style/mode (fotorealistik/stilisasi) + negative.

Referensi terlampir diberi label peran (character still tokoh
X, scene still lokasi Y, panel sebelumnya) dan fungsi tiap
referensi dinyatakan; urutan referensi jelas. Prompt video
tidak ditulis di sini — still membawa rupa, teks video membawa
gerak (Bagian 10).

## 9. QC still: uji yang bisa dicek mata dan diukur

QC teknis agent lebih dulu dengan bukti ukur; vonis akhir
pemilik. Aspek minimum per artefak:

1. **Tujuan shot terbaca** dalam 1 detik di thumbnail 9:16.
2. **Identitas/kostum** sama dengan character still terkunci;
   ciri stabil hadir, tidak ada ciri baru.
3. **Geografi** sama dengan scene still; elemen tetap tidak
   berpindah; cahaya/bayangan satu sumber.
4. **Skala terukur:** ukur tinggi pembanding dalam piksel,
   bandingkan dengan panjang lengan bawah subjek — pembanding
   lebih tinggi dari batas Bagian 6 = **GAGAL**. Ukur tinggi
   elemen lingkungan (pematang/pintu) terhadap pembanding;
   terbaca tanggul/jalan besar = **GAGAL**. Telapak subjek:
   elemen tanah muat sebagai pijakan di bawahnya padahal
   seharusnya garis tipis = **GAGAL**.
5. **Audit foreground:** elemen terdekat kamera diukur terhadap
   pembanding dan subjek; foreground membesar tanpa alasan
   jarak terbaca, atau daun/benda raksasa untuk subjek raksasa
   = **GAGAL**.
6. **Baseline dan bidang kedalaman:** kaki pembanding dan
   subjek masuk akal terhadap tanah yang sama; pembanding
   tidak melayang lebih dekat ke kamera; fokus/bayangan
   konsisten antar-bidang.
7. **Anatomi dan benda:** jari, tangan, kaki, proporsi,
   sambungan kostum/properti, teks gibberish.
8. **Kontinuitas panel:** entry/exit state, arah layar,
   eyeline, sisi tokoh, cahaya — panel dibaca berurutan tanpa
   lompatan keadaan.
9. Mode fotorealistik: rubrik terlihat-AI 8 aspek
   `realisme-sinematik` Bagian 8, aspek skala memakai uji
   ukur di atas, bukan kesan.

Kapan still ditolak dan dibuat ulang: satu cacat FATAL saja
cukup menolak; still ditolak tidak diteruskan ke gerbang
berikutnya dan tidak "diperbaiki di video". Iterasi mengubah
**satu variabel** per putaran (jarak kamera, bidang kedalaman
pembanding, lensa, sudut, foreground, cahaya) dan mencatat
variabel yang diubah; mengulang prompt sama persis dilarang.
Bila dua putaran gagal pada aspek sama, ubah keputusan shot-nya
(bukan menambah kata sifat) dan eskalasi ke pemilik dengan
bukti ukur kedua kegagalan.

## 10. Serah-terima ke image-to-video

Paket minimum per klip, diserahkan ke gerbang generate:

- keyframe final 9:16 lolos QC + persetujuan pemilik tercatat
  (`first_frame` manifest: file, hash, `approved_by/at`,
  `keyframe_qc`);
- keputusan shot: ukuran, sudut, lensa/jarak, blocking
  awal–akhir, satu gerakan kamera, satu gerakan utama tokoh
  yang disiapkan keyframe;
- gerak lingkungan dan reaksi terlambat yang diharapkan;
- light contract + imperfection yang diulang;
- rasio skala dan batas tubuh yang tidak boleh berubah selama
  klip, termasuk larangan foreground membesar masuk frame;
- QC frame pertama/tengah/akhir terhadap keyframe: identitas,
  kostum, geografi, skala, foreground.

Prompt video hanya mendeskripsikan gerak, bukan mengulang rupa
still. Bila skala/identitas/geografi sudah salah di still,
image-to-video tidak boleh dimulai — kembali ke gerbang still
pemilik cacatnya.

## 11. Fase dan urutan kerja

| Fase | Artefak | Gerbang keluar |
|---|---|---|
| 1 | character still + scene still terkunci | QC identitas, proporsi, geografi, skala lingkungan |
| 3 | storyboard panel berurutan dari shot list | QC kontinuitas antar-panel + frame penentu |
| 3 | keyframe final per klip | QC Bagian 9 + persetujuan mata pemilik |
| 4 | manifest + prompt render (kompilator) | checker hijau, `scale_anchor` berbatas tubuh |
| 5–6 | pilot + generate image-to-video (gerbang) | vonis pemilik atas klip risiko terbesar |

Fase tidak dilompati: panel tanpa still terkunci dan keyframe
tanpa panel/keputusan shot adalah pelanggaran alur, walau
gambarnya kebetulan bagus.

## 12. Batas verifikasi

Skill ini tidak menjamin generator menaati rasio skala; prompt
dan referensi hanya menaikkan peluang. Bukti satu-satunya
adalah still yang lolos uji ukur Bagian 9 dan mata pemilik,
lalu klip image-to-video yang lolos mata pemilik. Angka rasio
pada contoh folklore adalah standar pemilik untuk kasus itu,
bukan hukum semua genre: genre lain menetapkan jangkarnya
tertulis dengan cara yang sama — terukur, berbatas tubuh,
diaudit foreground-nya, dan bisa gagal secara eksplisit.
