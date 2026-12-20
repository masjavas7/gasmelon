---
name: "orkestrasi-worker-paralel"
description: "Skill orkestrasi agar agent Muse mengerahkan worker secara terorkestrasi supaya produksi cepat selesai: dekomposisi jadi jalur independen, spawn semua worker independen dalam satu batch, pilot klip tersulit lalu rantai serial klip cerita + paralel persiapan independen, brief worker mandiri anti-tabrakan, verifikasi hasil worker oleh koordinator, laporan tonggak tanpa ditagih. Pakai untuk produksi video/episode/iklan, riset multi-sumber, eksplorasi repo, atau tugas dengan minimal 2 jalur independen yang masing-masing lebih dari 2 menit. Jangan pakai untuk tugas kecil sekali langkah di bawah 2 menit, pertanyaan faktual tunggal, atau pekerjaan yang seluruh langkahnya berurutan ketat tanpa jalur independen."
---

# ORKESTRASI WORKER PARALEL — Produksi Cepat Tanpa Menunggu

Skill ini lahir dari keluhan pemilik yang terverifikasi: produksi
terasa sangat lambat karena pekerjaan dikerjakan serial satu-satu.
Perbaikannya: koordinator memecah tugas menjadi jalur-jalur
independen dan mengerahkan worker secara paralel dalam satu batch,
sambil gerbang serial yang wajib tetap dijaga. Bukti pola ini
bekerja: eksplorasi 6 repo oleh 5 worker baca-saja paralel, dan
musik + script build + QC yang jalan bersamaan selagi klip
di-generate. `[DIGANTI: contoh lama "6 generate klip paralel satu
episode" sebagai pola benar — untuk klip cerita berurutan itu
dilarang, lihat aturan rantai serial di Kontrak dan Bagian 3/4.]`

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

## Kontrak pemakaian (baca sebelum apa pun)

- **Scope:** tugas dengan ≥ 2 jalur independen yang masing-masing
  diperkirakan > 2 menit kerja agent (produksi video/episode/
  iklan/edukasi, riset/eksplorasi multi-sumber, perbaikan skill/
  dokumen multi-bagian), atau keluhan pemilik bahwa pekerjaan
  lambat/menunggu. Estimasi koordinator dicatat di peta
  dekomposisi; ragu apakah > 2 menit = kerjakan sendiri, jangan
  spawn. Di luar scope: tugas sekali langkah, pertanyaan faktual
  tunggal, rantai langkah berurutan ketat tanpa jalur independen.
- **Aturan rantai serial (mengikat semua bagian skill ini):** untuk
  serial cerita, generate klip SELALU rantai serial N→N+1 (klip N
  diterima → frame akhirnya jadi referensi klip N+1); paralel
  hanya persiapan independen (sheet tokoh, plate lokasi, still
  keyframe, prompt, musik, cover, script, QC klip yang sudah jadi).
  Batch generate paralel hanya untuk klip tanpa dependensi visual
  yang dibuktikan graf dependensi di manifest. Kecepatan
  dikorbankan demi kesinambungan sebab-akibat, arah layar, skala.
- **Input wajib:** tugas pemilik dan keluaran akhirnya; skill domain
  yang mengatur mutu; batas kuota yang berlaku.
- **Keluaran wajib:** peta dekomposisi tertulis (jalur serial +
  jalur paralel + ketergantungan + estimasi), worker ter-spawn
  dalam batch, laporan tonggak per fase, hasil akhir terverifikasi
  koordinator, laporan format Bagian 9.
- **Larangan mutlak:** mengerjakan sendiri secara serial pekerjaan
  yang bisa diparalelkan; spawn worker satu-satu lalu menunggu
  hasilnya sebelum spawn berikutnya yang sebenarnya independen;
  polling/menunggu dalam loop; mengklaim hasil worker tanpa
  memverifikasinya sendiri; dua worker menulis file yang sama;
  spawn worker untuk kerja di bawah 2 menit; menjanjikan selesai
  lebih cepat dari antrean server generator; memparalelkan rantai
  klip cerita; menghapus file dengan pola glob di folder bersama.
- **Gerbang lolos/gagal:** checklist Bagian 10. Satu butir merah =
  orkestrasi GAGAL; perbaiki dekomposisinya, bukan tambah worker
  membabi buta.
- **Kuota, pilot, approval hash, berhenti 403:** definisi kanonis
  tunggal di `gerbang-janji-produksi-video` (satuan kuota 1
  panggilan penghasil file = 1 kuota apa pun durasinya, maks 6 per
  instruksi pemilik termasuk pilot/retake; pilot LOLOS = file
  terverifikasi + QC hijau + pemilik menyatakan diterima; approval
  hash dan idempotency key; 403 = berhenti semua generate pada
  giliran itu, jalur non-generate lanjut). Skill ini merujuk definisi
  itu, tidak membuat varian. Worker paralel tidak menambah kuota;
  token agent BUKAN kuota generator video.

## 1. Definisi operasional (makna tunggal)

- **Koordinator:** agent utama yang menerima tugas pemilik. Tugasnya
  memecah, mendelegasikan, memverifikasi, dan melaporkan — bukan
  mengerjakan sendiri semua langkah.
- **Worker:** subagent yang menerima satu brief mandiri dan
  mengembalikan satu keluaran terukur (file, angka, atau laporan).
- **Jalur independen:** inputnya lengkap sekarang DAN tidak ada
  jalur berjalan yang menunggu hasilnya untuk langkah berikutnya.
  Jalur yang hasilnya dibutuhkan nanti oleh langkah yang sedang
  jalan bukan independen untuk batch ini.
- **Batch:** seluruh worker independen di-spawn dalam satu giliran
  yang sama, sebelum koordinator menunggu hasil apa pun. Maks
  worker bersamaan = jumlah jalur independen di peta, tanpa batas
  buatan; bila sistem menolak spawn, antrekan jalur prioritas dan
  laporkan.
- **Gerbang serial:** titik yang wajib dilewati berurutan karena
  langkah berikutnya bergantung pada keputusan/hasilnya (bible
  terkunci, pilot LOLOS, rakit final). Gerbang tidak boleh
  diparalelkan dan tidak boleh dilompati demi kecepatan.
  **Terkunci** = pemilik menyetujui versi itu dan hash-nya dicatat.
- **Cepat selesai:** waktu dinding (wall-clock) dari perintah
  pemilik sampai keluaran terverifikasi, bukan jumlah langkah.
  Ukurannya: tidak ada jalur independen yang menunggu tanpa alasan
  tertulis.

## 2. Prinsip inti

1. **Koordinator tidak mengerjakan sendiri yang bisa diparalelkan.**
2. **Dekomposisi dulu, eksekusi kemudian.** Tulis peta jalur
   (Bagian 3) sebelum spawn pertama.
3. **Spawn semua yang independen dalam SATU batch.** Spawn satu,
   tunggu, spawn berikutnya adalah serial berkedok delegasi.
4. **Serial hanya di gerbang dan di rantai klip cerita.** Di luar
   ketergantungan nyata, semua jalan bersamaan.
5. **Siapkan aset selagi menunggu server.** Selama generate
   antre, musik, cover, paket posting, script build, dan QC klip
   yang sudah jadi harus sudah bergerak.
6. **Verifikasi, jangan percaya laporan.** Bukti minimal per
   keluaran: file ada, angka QC dibuka, 1 bukti visual per
   keluaran visual.
7. **Kegagalan worker = retake terarah.** Diagnosis, perbaiki
   brief/staging, ulangi jalur itu saja.

## 3. Peta paralelisasi produksi video

| Fase | Serial atau paralel | Ketergantungan |
|---|---|---|
| Brief pemilik → konsep dipilih | Serial (keputusan pemilik) | — |
| Riset fakta/referensi | Paralel per sumber/topik | konsep |
| Bible + naskah terkunci | Serial (satu penulis, satu kebenaran) | riset |
| Character sheet + production design | Paralel dengan prompt pack draf | bible |
| Prompt pack final | Serial sesudah bible + sheet | bible, sheet |
| Musik/skor + ambience | Paralel, mulai sejak bible | nada/genre bible |
| Script build/edit + subtitle template | Paralel, mulai sejak bible | format final |
| Cover/thumbnail + paket posting draf | Paralel, mulai sejak hook terkunci | hook/judul |
| Manifest + checker prompt | Serial, gerbang generate | bible, naskah, sheet |
| Pilot klip risiko terbesar | Serial, SATU klip dulu | manifest LOLOS checker |
| QC pilot (transkrip + frame) | Serial, gerbang berikutnya | pilot |
| **Klip cerita berurutan (serial)** | **Serial rantai N→N+1, frame akhir jadi referensi berikut** | **klip N diterima pemilik/koordinator** |
| Klip tanpa dependensi visual (dibuktikan graf) | Paralel, satu worker per klip | pilot LOLOS, graf dependensi |
| QC klip mentah per klip | Paralel mengikuti klip yang jadi | tiap klip |
| Rakit final (edit, mix, subtitle) | Serial | semua klip LOLOS QC |
| QC final otomatis + frame | Serial, gerbang kirim | final |
| Laporan + kirim ke pemilik | Serial | QC final |

Aturan membaca tabel: baris "paralel" yang ketergantungannya sudah
terpenuhi WAJIB sudah berjalan; bila belum, koordinator menjelaskan
di laporan tonggak kenapa. Prompt pack draf boleh paralel, tetapi
draf tidak boleh dipakai generate — hanya prompt hasil render
manifest final yang LOLOS checker. Contoh batch yang benar sesudah
bible terkunci: worker character sheet, musik, script build, cover
+ paket posting, prompt pack draf — lima jalur, satu batch.
Sesudah pilot LOLOS, klip cerita jalan rantai serial satu per satu
sementara QC klip jadi dan persiapan lain tetap paralel; hanya
klip yang grafnya membuktikan tanpa dependensi visual yang boleh
di-generate paralel (dalam kuota kanonis).

Untuk tugas non-video polanya sama: eksplorasi repo = satu worker
baca-saja per repo dalam satu batch; riset = satu worker per
sumber; perbaikan dokumen multi-bagian = satu worker per bagian
dengan file output terpisah, koordinator menggabungkan.

## 4. Aturan generate video

1. **Pilot klip risiko terbesar dulu, sendirian** (cara memilih +
   definisi LOLOS: `gerbang-janji-produksi-video`), sesudah
   manifest LOLOS checker. **Gagal sistemik** = kegagalan sama
   berulang di ≥ 2 klip, atau identitas/dialog dasar salah →
   perbaiki bible/manifest/staging, jangan lanjut mengulang
   kegagalan yang sama. Gagal biasa (satu klip, sebab lokal) =
   retake terarah klip itu.
2. **Graf dependensi menentukan paralel.** Koordinator menulis graf
   klip di manifest. Klip cerita berurutan: rantai serial, klip
   N+1 hanya sesudah klip N diterima dan state nyatanya masuk
   manifest. Pada rantai serial, retake klip N menghentikan rantai
   sesudah N. Klip independen terbukti graf boleh paralel sesudah
   pilot LOLOS. Persiapan selalu paralel.
3. **QC klip mentah tidak menunggu semua klip.** Begitu satu klip
   selesai, transkrip + cek frame jalan paralel dengan persiapan
   lain; pada rantai serial QC klip N adalah gerbang sebelum
   generate N+1, bukan pekerjaan latar.
4. **403/kuota habis:** aturan berhenti kanonis di
   `gerbang-janji-produksi-video` — berhenti semua generate pada
   pesan itu, selesaikan jalur non-generate, jangan substitusi
   slideshow tanpa pilihan pemilik.
5. **Worker tidak mempercepat antrean server.** Jangan janjikan jam
   selesai yang belum terverifikasi.
6. **Idempotency dan lineage.** Catat di manifest sebelum submit:
   `idempotency_key` (definisi kanonis di gerbang-janji), status,
   waktu submit. Timeout tanpa hasil jelas = `outcome_unknown`:
   periksa status tool 1×, laporkan pemilik, jangan submit ulang
   (key sama atau beda) pada pesan yang sama sebelum status lama
   dipastikan. Error validasi/izin/kuota tidak di-retry otomatis;
   retry jaringan terbatas memakai key yang sama bila tool
   mendukungnya. Take lama tidak ditimpa; take baru punya ID dan
   lineage sendiri.
7. **Approval terikat hash** (definisi kanonis di gerbang-janji).
   Dry-run sebelum batch menyebut jumlah klip, plafon retry per
   klip (maks 2× per scene sebelum eskalasi), total panggilan
   maks, kuota instruksi ini.

## 5. Brief worker yang benar

Worker tidak mewarisi transkrip koordinator. Template brief yang
disalin persis (isi tiap baris, jangan ada yang kosong):

```text
Tugas: <satu kalimat> | Keluaran: <file/angka/laporan persis>
Baca: <path persis file keputusan terkunci + skill domain>
Larangan: <yang tidak boleh diubah/dikerjakan; worker lain: nama+jalurnya>
Output: <path unik folder/file sendiri>
Gerbang mutu: <ambang angka dari skill domain, mis. QC/cek yang harus LOLOS>
Lapor: hasil + bukti terukur (angka/path) + kekurangan jujur + saran berikutnya
```

Brief kabur menghasilkan kerja ulang. Tiap worker menulis subfolder
uniknya sendiri walau tujuan akhirnya sama; di folder unik sendiri
boleh menghapus file sendiri tanpa glob; folder bersama hanya
koordinator yang menggabungkan/membersihkan sesudah semua worker
selesai, dan penghapusan pola glob di folder bersama dilarang.

## 6. Tugas koordinator selama worker jalan

1. **Laporkan tonggak tanpa ditagih:** tiap fase selesai, tiap
   worker selesai, dan bila fase berjalan > 30 menit tanpa hasil
   (format Bagian 9, sama dengan `AGENTS.md` Bagian 7).
2. **Jangan polling.** Hasil worker datang sendiri; waktu menunggu
   dipakai untuk keputusan, penggabungan, laporan.
3. **Verifikasi tiap hasil** dengan bukti minimal Bagian 2 butir 6.
   Klaim worker tak terverifikasi tidak diteruskan sebagai fakta.
4. **Gabungkan di gerbang serial:** rakit, commit, kirim hanya
   koordinator sesudah prasyarat LOLOS.
5. **Catat keputusan di bible/dokumen proyek** agar sesi berikutnya
   tidak mengulang riset yang sama.

## 7. Anti-lambat (pola yang wajib dihindari)

- Serialisasi riset + build + QC yang jalurnya berbeda.
- QC telat sesudah musik/subtitle terpasang (retake mengulang
  semua tahap).
- Generate ulang karena brief kabur / bible belum terkunci.
- Menunggu sempurna di satu jalur sementara jalur lain kosong.
- Menulis ulang template: script build, prompt 10 label [0]–[9] (definisi di
  `standar-produksi-video` Bagian 12), format laporan, paket
  posting dipakai ulang.
- Spawn berlebihan: kerja < 2 menit atau hasil langsung dibutuhkan
  langkah berikutnya.
- Satu worker raksasa untuk tugas multi-bagian.
- Memparalelkan rantai klip cerita demi cepat (memutus
  sebab-akibat/arah layar/skala).

## 8. Batas jujur kecepatan

- Kuota generator (kanonis di gerbang-janji) dan token agent adalah
  dua batas terpisah; worker paralel tidak menembus keduanya.
  Batas berkala server yang tidak dinyatakan generator tidak
  dikarang angkanya; laporkan teks error/batas persisnya.
- Antrean server, unduhan besar, render CPU adalah waktu dinding
  yang tidak bisa diparalelkan; laporkan sebagai hambatan nyata.
- Kecepatan tidak mengorbankan gerbang mutu: pilot, rantai serial,
  QC klip mentah, QC final tetap wajib.

## 9. Format laporan koordinator

Sama dengan `AGENTS.md` Bagian 7, berurutan: (1) tahap/fase
sekarang + gerbang berikutnya, (2) selesai terverifikasi + angka
QC, (3) hambatan nyata persisnya (termasuk teks error generator),
(4) kekurangan jujur, (5) berikutnya + keputusan pemilik sebagai
pilihan jelas. Tambahkan jalur paralel yang sedang berjalan di
butir (1). Tanpa janji jam selesai belum terverifikasi, tanpa klaim
setara referensi sebelum pemilik menilai.

## 10. Checklist definisi cepat-selesai

- [ ] Peta dekomposisi + estimasi tertulis sebelum spawn pertama.
- [ ] Semua jalur independen ter-spawn dalam satu batch.
- [ ] Tidak ada jalur paralel menunggu tanpa alasan tertulis.
- [ ] Manifest LOLOS checker; pilot LOLOS (termasuk vonis pemilik)
      sebelum klip berikutnya; graf dependensi tertulis; rantai
      klip cerita serial, bukan paralel.
- [ ] Idempotency key, status `outcome_unknown`, approval hash
      tercatat di manifest (definisi gerbang-janji).
- [ ] Musik, cover, paket posting, script build jalan selagi
      generate berlangsung.
- [ ] QC klip mentah per klip; pada rantai, QC klip N sebelum N+1.
- [ ] Brief tiap worker memakai template Bagian 5, output unik.
- [ ] Hasil worker diverifikasi koordinator dengan bukti.
- [ ] Laporan tonggak terkirim tanpa pemilik menagih.
- [ ] Kegagalan ditangani retake terarah, bukan ulang semua.
- [ ] Tidak ada janji waktu yang belum terverifikasi.

## Catatan sejarah (bukan aturan; aturan di badan utama di atas)

- 2026-12-18 (Ep.3): worker paralel menghapus file worker lain
  lewat cleanup glob di folder bersama → aturan folder unik +
  larangan glob kini di Bagian 5.
- 2026-12-18 (Ep.4): generate 12 klip cerita paralel terasa tidak
  urut karena tidak ada klip melihat frame sebelumnya → aturan
  rantai serial kini di Kontrak, Bagian 3, dan Bagian 4,
  menggantikan pola batch paralel klip cerita yang lama.

## PELAJARAN EP.7 — LANE RILIS BAKU & LOG KEPUTUSAN HIDUP (2026-12-18, P1)

Bukti Ep.7: lane generate/QC berjalan rapi, tetapi ekor rilis
(subtitle final, watermark, paket posting final, laporan
produksi, update master bible, persiapan commit) dikerjakan
ad-hoc di akhir dan log orkestrasi menjadi basi di tengah jalan.

### Lane rilis baku

- Setiap produksi episode/film mempunyai **lane rilis** sebagai
  lane baku sejajar lane QC, mulai berjalan **paralel sejak batch
  generate terakhir** (bukan sesudah film final jadi). Isi lane
  rilis: subtitle final dari transkrip aktual, watermark sesuai
  spesifikasi terkunci, paket posting final (judul/deskripsi/
  caption/thumbnail), laporan produksi tunggal, update master
  bible/promise ledger, dan persiapan commit/arsip (daftar file,
  hash, ukuran).
- Lane rilis memiliki file outputnya sendiri (kepemilikan file
  eksklusif seperti lane lain) dan tidak mengubah klip/manifest
  yang sedang di-generate; masukan yang belum final ditandai
  draf dan diperbarui saat angka QC final masuk.
- Film dinyatakan selesai hanya bila lane rilis tuntas atau
  pengecualiannya (mis. tanpa subtitle) adalah keputusan pemilik
  eksplisit tercatat — bukan karena file film sudah ter-render.

### Log keputusan hidup

- Koordinator memelihara **log keputusan hidup** satu file per
  produksi: setiap keputusan pemilik (approval pilot/batch,
  penerimaan klip, vonis telinga, pengecualian aturan, pilihan
  versi distribusi) dicatat pada hari yang sama dengan tanggal,
  isi keputusan, dan dampaknya ke lane lain.
- Log diperbarui setiap keputusan, bukan ditulis sekali di awal;
  dokumen orkestrasi yang menyebut langkah yang sudah lewat
  sebagai "berikutnya" dianggap basi dan wajib diperbarui sebelum
  laporan tonggak berikutnya.
- Vonis yang masih menggantung (mis. antrean vonis telinga)
  tercantum eksplisit di log sampai diputus pemilik; laporan
  final tidak boleh mengklaim tuntas selama vonis menggantung
  belum disebut.

### Pemisahan 4 Peran Pra-Produksi Film (Anti-Context-Overload)
Untuk proyek film layar lebar atau serial drama, pisahkan penyusunan artefak pra-produksi ke 4 peran berbeda (sekuensial/paralel sesuai ketergantungan) agar satu agent tidak menanggung semua beban sekaligus:
1. **Showrunner / Penulis (`narasi-micro-drama`):** menyusun logline 1-2-1, rantai `causal_link`, dialog 5 pintu, dan unsur SCENE.
2. **Sutradara / DoP (`sutradara-film`):** menyusun `DIRECTORS-BOOK.md`, `depth_layers`, `screen_direction`, lensa, dan `color_mood`.
3. **Sound Designer (`gerbang-audio-narasi` + `tools/foley_cues.py`):** melengkapi `beats[].sound` 4 lapis dan memverifikasi bebas *dead-air*.
4. **Gatekeeper (`tools/check_prompts.py` + Cold Viewer independen):** menilai kejelasan cerita & kelulusan manifest tanpa ikut menulis naskah.

