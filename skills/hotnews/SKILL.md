---
name: "hotnews"
description: "HOTNEWS — engine L0 pendamping contract/attention-war.md untuk mengubah isu/berita viral yang terverifikasi menjadi lead magnet Attention War berupa film alegori 2 menit atau opini influencer berlabel jelas, lewat ledger klaim, skor momentum-risiko, dan friction etis. Pakai saat brief mengangkat berita, kasus publik, tokoh nyata, atau tren viral ke dalam cerita film. Jangan pakai untuk menyebarkan rumor, menuduh orang nyata, meniru wajah/suara tokoh nyata, membuat propaganda/serangan politik, atau menggantikan verifikasi jurnalistik dan nasihat hukum."
---

# HOTNEWS — Dari Momentum Berita ke Alegori Film

Engine ini duduk di L0, berdampingan dengan
[contract/attention-war.md](../../contract/attention-war.md), bukan
menggantikannya. Attention War biasa menjawab perhatian siapa dan
janji apa. Engine ini menambah pertanyaan yang wajib dijawab
sebelum berita viral boleh masuk cerita: **apa yang benar-benar
diketahui, apa yang masih dugaan, siapa yang membantah, seberapa
cepat momentumnya basi, dan seberapa jauh film harus menjauh dari
orang nyata agar tetap jujur.**

Prinsip induk: **ambil mekanik perhatiannya, bukan tuduhannya.**
Yang dipinjam dari berita adalah struktur emosi publik — kursi
kekuasaan yang diperebutkan, janji yang diduga dilanggar, benda
bukti yang belum menjawab, fajar yang belum datang. Yang tidak
boleh dipinjam tanpa bukti tuntas adalah vonis terhadap orang
nyata.

## Kontrak pemakaian

**Presedensi global:** (1) keselamatan dan izin pemilik pada tugas
ini; (2) L0 Attention War
([contract/attention-war.md](../../contract/attention-war.md)) +
engine ini untuk brief berbasis berita; (3)
[AGENTS.md](../../AGENTS.md) untuk routing, kuota, izin, berhenti,
laporan; (4) skill genre/episode terpilih; (5)
`standar-produksi-video`; (6) contoh dan lampiran bertanggal.
Bila engine ini bertabrakan dengan hukum, keselamatan, atau
bukti, yang menang bukan viralitas.

- **Scope:** radar isu, ledger klaim, skor momentum dan risiko,
  matriks friction, pemetaan alegori, brief Fase 0, kerangka beat
  120 detik, paket distribusi dan protokol koreksi. Di luar
  scope: penulisan naskah penuh (`narasi-micro-drama`), bible
  (`bible-master`), shot list (`sutradara-film` dan pack genre),
  manifest/prompt (`kompilator-narasi-prompt`), generate, QC
  film, dan penilaian hukum final.
- **Pemicu:** brief menyebut berita viral, kasus publik, tokoh
  nyata, pejabat, selebritas, konflik institusi, kematian yang
  diberitakan, tren media sosial, atau permintaan mengangkat isu
  terkini ke film folklor/micro-drama/komedi/superhero.
- **Input wajib:** (a) isu dan pertanyaan spesifik pemilik;
  (b) tautan atau bahan sumber yang dibawa pemilik bila ada;
  (c) tanggal-jam pemeriksaan dan zona waktu; (d) tujuan film
  dan platform; (e) batas pemilik: nama nyata boleh disebut di
  caption atau harus alegori penuh. Tanpa ledger klaim Bagian 3,
  Fase 0 belum selesai.
- **Keluaran wajib:** ledger klaim berstatus, skor Bagian 4,
  keputusan mode Bagian 5, matriks friction Bagian 6, peta
  alegori atau pernyataan opini kreator, attention brief lengkap, kerangka beat 120 detik,
  daftar risiko dan mitigasi, rencana distribusi/koreksi, dan
  tanggal kedaluwarsa brief. Keluaran diserahkan ke router
  `sutradara-lintas-genre` sebelum Fase 1.
- **Larangan mutlak:** menyatakan dugaan sebagai fakta; menyebut
  tersangka seolah terbukti bersalah; menghilangkan bantahan
  yang material; meniru wajah, suara, nama khas, seragam persis,
  atau alamat orang nyata dalam film AI; memerankan ulang
  kematian, bunuh diri, atau kekerasan grafis orang nyata;
  mengarang kutipan, dokumen, rekaman, atau angka viral;
  memakai isu anak, korban kekerasan seksual, atau data pribadi
  sebagai hook; membuat akun/komentar/dukungan palsu;
  mengarahkan massa menyerang individu; clickbait yang tidak
  dibayar isi; janji viral pasti.
- **Gerbang lolos:** **LOLOS** = semua klaim material berstatus
  dan bersumber, bantahan material tercatat, skor risiko tidak
  merah, mode fiktionalisasi tertulis, janji film dapat dibayar
  tanpa memvonis orang nyata. **LOLOS DENGAN PERINGATAN** = hanya
  momentum atau produksi yang kuning dan tertulis risikonya.
  **GAGAL** = satu saja dari: klaim inti belum terverifikasi
  tetapi dibutuhkan sebagai fakta cerita, risiko hukum/
  keselamatan merah, korban atau keluarga menjadi bahan
  eksploitasi, atau payoff hanya bisa dicapai dengan tuduhan
  baru. GAGAL berarti ganti sudut, tunda, atau batalkan — bukan
  ganti kata agar terlihat aman.

## 1. Hasil reverse engineering Master Edition

Dokumen induk Attention War dibedah sebagai pola, bukan disalin
sebagai teks. Mekanik yang diambil dan tempatnya di engine ini:

| Mekanik sumber | Fungsi aslinya | Adaptasi berita viral |
|---|---|---|
| Lapisan perhatian exposure-stop-click-stay-react-share-act | Perhatian bukan satu metrik | Radar isu memisahkan ramai dilihat, berhenti, dibagikan, dan diperdebatkan |
| Stop-Curiosity-Retention-Reward | Struktur video pendek | Hook 0-3 detik, gap, eskalasi, payoff 110-120 detik |
| Perpustakaan dan rumus hook | Membuka pertanyaan tanpa janji palsu | Hook hanya dari fakta berstatus jelas atau pertanyaan terbuka |
| Lima sumber friction | Trade-off, experience, resource, interpretation, expectation gap | Matriks perspektif institusi, publik, dan pihak yang membantah |
| A-F-S-D Loop | Attention, friction, social spread, distribution | Mesin kampanye satu episode dan turunannya |
| Source-Amplifier-Banter | Peta peran percakapan | Sumber awal, penguat, dan diskusi dipetakan tanpa akun palsu |
| Content multiplication | Satu ide, banyak kemasan bernilai beda | Film utama, teaser pertanyaan, carousel ledger, video koreksi bila fakta berubah |
| Analytics dan eksperimen satu variabel | Diagnosis retensi dan optimasi | Judul/cover/hook diuji satu variabel; klaim fakta tidak dijadikan variabel uji |
| Batas etika | Tanpa tuduhan tanpa bukti dan konflik palsu | Diperkeras menjadi ledger klaim, praduga tak bersalah, dan protokol koreksi |

Yang **tidak ada** di dokumen induk dan karena itu ditambah
engine ini: status hukum klaim, umur momentum berita, jarak
fiktionalisasi dari orang nyata, risiko pencemaran nama baik,
perlindungan korban, label media sintetis, dan kewajiban
koreksi sesudah rilis. Tanpa tambahan itu, Attention War untuk
berita hanya akan mempercepat rumor.

## 2. Arsitektur engine: tujuh modul

Jalankan berurutan. Modul berikutnya tidak boleh menambal
kegagalan modul sebelumnya.

1. **Radar.** Kumpulkan isu yang sedang bergerak: kata kunci,
   tokoh/institusi, peristiwa pemicu, platform tempat isu hidup,
   dan pertanyaan publik yang berulang. Keluaran: daftar isu
   mentah, belum dinilai benar.
2. **Ledger klaim.** Pecah isu menjadi klaim atomik dan beri
   status Bagian 3. Keluaran: fakta, dugaan, bantahan, dan yang
   belum diketahui terpisah tegas.
3. **Skor momentum-risiko.** Nilai Bagian 4. Keluaran: lanjut,
   tunda, ganti sudut, atau batal.
4. **Friction etis.** Rumuskan pertentangan perspektif yang adil
   Bagian 6. Keluaran: satu pertanyaan diskusi yang dapat
   dijawab penonton tanpa menuduh.
5. **Alegori.** Petakan mekanik isu ke tokoh, tempat, dan simbol
   orisinal Bagian 5. Keluaran: peta jarak dari orang nyata.
6. **Beat 120 detik.** Susun janji, hook, gap, eskalasi, payoff,
   dan comment trigger Bagian 7. Keluaran: brief siap router.
7. **Distribusi dan koreksi.** Rancang kemasan per platform,
   label fiksi/media sintetis, pemantauan fakta, dan tindakan
   bila fakta berubah Bagian 9.

State engine hidup di brief proyek dan dirujuk manifest, bukan
di ingatan chat. Setiap perubahan status klaim sesudah brief
ditulis membuat brief kedaluwarsa sampai dinilai ulang.


### 2.1 Protokol operasi HOTNEWS-0 sampai HOTNEWS-9

Satu isu, satu brief, satu keputusan. Setiap gerbang menghasilkan
artefak tertulis; gerbang berikutnya tidak mengarang artefak
gerbang sebelumnya.

| Gerbang | Pertanyaan penentu | Artefak wajib | Berhenti bila |
|---|---|---|---|
| HOTNEWS-0 Intake | Isu apa, pertanyaan pemilik apa, batas nama nyata apa? | Kartu intake bertanggal-jam | Pertanyaan hanya meminta memvonis orang |
| HOTNEWS-1 Radar | Mengapa isu bergerak sekarang dan pertanyaan publik apa yang berulang? | Peta momentum dan platform | Ramai hanya dari satu unggahan tanpa konteks |
| HOTNEWS-2 Ledger | Apa yang terbukti, diduga, dibantah, dan belum diketahui? | Ledger klaim atomik bersumber | Klaim inti belum terverifikasi |
| HOTNEWS-3 Skor | Momentum dan adaptasi sebanding dengan bukti dan risiko? | Skor empat kelompok + alasan | Risiko merah atau payoff butuh tuduhan baru |
| HOTNEWS-4 Mode | Jurnalistik, alegori folklor, atau satire jelas? | Keputusan mode + uji jarak | Tokoh fiksi terbaca sebagai orang tertentu |
| HOTNEWS-5 Friction | Pertentangan adil apa yang membuat penonton berpikir? | Matriks perspektif + comment trigger | Friction hanya kubu melawan kubu |
| HOTNEWS-6 Beat | Janji apa yang dibayar dalam 120 detik? | Beat 0-120 detik + pilot risiko terbesar | Hook menjanjikan jawaban kasus nyata |
| HOTNEWS-7 Red team | Kesimpulan apa yang akan diambil penonton tentang orang nyata? | Vonis red team tertulis | Satu jawaban merah Bagian 10 |
| HOTNEWS-8 Preflight | Caption, thumbnail, label, dan ledger masih cocok hari ini? | `check_hotnews.py --stage preflight` hijau | Brief kedaluwarsa atau fakta berubah |
| HOTNEWS-9 Posting dan koreksi | Apa yang dipantau sesudah rilis dan kapan koreksi diterbitkan? | Rencana monitoring + log koreksi | Tidak ada pemilik pemantauan |

Urutan ini berdampingan dengan Fase 0-10 repo, bukan
menggantikannya: HOTNEWS-0 sampai 7 mengisi Fase 0, HOTNEWS-8
diulang sebelum generate dan sebelum posting, HOTNEWS-9 hidup
di Fase 10. Film tetap melewati bible, naskah, manifest,
checker prompt, pilot, dan QC repo.

### 2.2 Peran dan pemisahan tugas

Satu orang atau agent boleh memegang beberapa peran, tetapi
tidak boleh menjadi penilai tunggal atas klaimnya sendiri pada
isu berisiko kuning atau merah.

| Peran | Tugas | Tidak boleh |
|---|---|---|
| Radar | Menemukan isu, momentum, pertanyaan publik | Menyatakan isu benar karena ramai |
| Verifier | Ledger klaim, status, sumber, bantahan, kedaluwarsa | Menulis hook sebelum ledger selesai |
| Red team | Mencari kesimpulan penonton, risiko hukum, korban, dan jarak alegori | Meloloskan brief yang ia tulis sendiri tanpa catatan |
| Sutradara alegori | Mekanik, simbol, beat, payoff tema | Mengubah dugaan menjadi motif orang nyata |
| Distributor | Caption, thumbnail, label, monitoring, koreksi | Membuat thumbnail lebih menuduh daripada film |

Keputusan akhir tetap pemilik, tetapi keputusan pemilik tidak
mengubah status klaim. Pemilik boleh memilih batal, tunda, atau
ganti sudut; pemilik tidak dapat memerintahkan dugaan dicatat
sebagai terbukti.

### 2.3 Triase dan umur momentum

Klasifikasikan isu sebelum mengejar kecepatan:

| Kelas | Ciri | Jendela nilai ulang baku | Jalur |
|---|---|---|---|
| Kilat | Peristiwa baru, fakta berubah per jam | 6 jam | Ledger dulu; alegori hanya bila jarak sangat jauh |
| Berkembang | Penyidikan, bantahan, dan klarifikasi bergantian | 24 jam | Brief boleh disusun, preflight diulang tiap perubahan material |
| Musiman | Festival, peringatan, jadwal publik | 7 hari | Rancang distribusi mengikuti momen tanpa mengeksploitasi |
| Evergreen | Tema lama yang kembali dibahas | 30 hari | Jangan berpura-pura sedang viral; jual tema, bukan kabar |
| Berbahaya | Kematian belum jelas, anak, kekerasan, data pribadi, ancaman | Sampai fakta dan risiko turun | Berhenti; tema generik disimpan tanpa tokoh yang terbaca |

Jendela di atas adalah batas maksimum penilaian ulang, bukan
izin menunggu. Perubahan material apa pun membuat brief
kedaluwarsa lebih cepat. Kecepatan adalah keunggulan hanya
sesudah ledger; sebelum ledger, kecepatan adalah cara tercepat
menyebarkan kesalahan.



### 2.4 Mesin keadaan brief: tidak ada lompat gerbang

Brief HOTNEWS adalah dokumen berkeadaan, bukan catatan bebas.
Setiap brief punya `brief_id`, `brief_version`, dan
`lifecycle_state`. Perubahan material menaikkan versi dan
menurunkan keadaan ke gerbang yang harus diulang.

| Keadaan | Arti | Boleh lanjut ke |
|---|---|---|
| `intake` | Isu dan batas pemilik tercatat | `ledger_locked` |
| `ledger_locked` | Klaim atomik, status, sumber, bantahan terkunci | `scored` |
| `scored` | Skor dan alasan tiap skor tertulis | `red_teamed` |
| `red_teamed` | Red team memberi vonis tertulis | `preflight` |
| `preflight` | Caption, thumbnail, label, kedaluwarsa cocok hari ini | `published` |
| `published` | Konten rilis dengan monitoring aktif | `monitoring` |
| `monitoring` | Fakta dipantau sampai momentum lewat | `corrected` atau `closed` |
| `corrected` | Koreksi diterbitkan dan ledger diperbarui | `monitoring` atau `closed` |
| `closed` | Momentum lewat dan log kalibrasi ditulis | selesai |
| `killed` | Kill switch menarik brief dari produksi | intake baru bila isu berubah material |

Aturan kerasnya: keadaan tidak boleh melompat, versi lama tidak
boleh diedit diam-diam sesudah `ledger_locked`, dan brief yang
kedaluwarsa otomatis kembali ke `ledger_locked` untuk dinilai
ulang. Checker menolak keadaan yang tidak dikenal dan stage
posting dari brief yang belum mencapai `preflight`.

Pemisahan peran kini ditegakkan pada risiko kuning: verifier
dan red team wajib orang atau agent berbeda, dan persetujuan
pemilik dicatat sebagai field, bukan diingat dari chat.

## 3. Ledger klaim: gerbang kebenaran

Satu baris ledger hanya memuat satu klaim. Klaim majemuk wajib
dipecah. Contoh pemecahan yang benar: penetapan tersangka,
motif versi penyidik, bantahan kuasa hukum, dan putusan
pengadilan adalah empat klaim berbeda dengan status berbeda.

| Status | Arti | Boleh masuk film bagaimana |
|---|---|---|
| `terbukti` | Putusan final, dokumen resmi yang isinya tidak disengketakan, atau fakta yang diakui para pihak | Boleh menjadi fondasi cerita, tetap dengan konteks |
| `resmi_dugaan` | Pernyataan penyidik/institusi tentang dugaan, tersangka, atau proses berjalan | Hanya sebagai dugaan dan proses; film tidak memvonis |
| `bantahan` | Penolakan pihak terkait atau kuasa hukumnya | Wajib dicatat bila material; friction harus memuatnya |
| `dilaporkan` | Dilaporkan media bereputasi tetapi belum ada dokumen/putusan penentu | Boleh menjadi pertanyaan publik, bukan fondasi vonis |
| `belum_terverifikasi` | Beredar di media sosial atau satu sumber lemah | Tidak boleh menjadi fakta, hook tuduhan, atau payoff |
| `hoaks_terbantah` | Sudah dibantah pemeriksa fakta atau bukti primer | Hanya boleh dibahas sebagai hoaks, dengan label jelas |

Aturan sumber:

- Utamakan dokumen primer dan pernyataan resmi bernama, lalu
  media bereputasi yang menyebut sumbernya, lalu pemeriksa
  fakta. Unggahan viral adalah bukti bahwa sesuatu **beredar**,
  bukan bukti bahwa isinya benar.
- Dua media yang menyalin rilis yang sama bukan dua sumber
  independen. Catat asal klaim, bukan hanya jumlah tautan.
- Setiap klaim material mencatat: bunyi klaim, status, sumber,
  tanggal-jam sumber, tanggal-jam diperiksa, dan apa yang akan
  mengubah statusnya.
- Nama, jabatan, dan status hukum diperiksa pada hari brief
  dibuat. Jabatan lama dan baru tidak boleh tertukar demi hook.
- Angka penonton, pencarian, atau tren hanya ditulis bila
  sumber dan definisi metriknya jelas. Tanpa itu tulis
  `tidak_terverifikasi`, jangan mengarang.
- Alamat rumah, nomor telepon, data keluarga, dan identitas
  korban yang tidak relevan tidak masuk ledger publik, brief,
  caption, atau film.


### 3.1 Tingkat bukti dan independensi sumber

Setiap klaim mencatat `claim_id`, `evidence_tier`, dan
`independent_source_group`. Dua tautan dari grup yang sama
dihitung satu sumber, berapa pun jumlah medianya.

| Tingkat | Sumber | Kekuatan |
|---|---|---|
| S0 | Unggahan anonim, tangkapan layar tanpa asal | Bukti peredaran saja |
| S1 | Satu media atau kreator tanpa dokumen primer | Dilaporkan, bukan fondasi |
| S2 | Media bereputasi menyebut sumber bernama | Dapat mendukung pertanyaan publik |
| S3 | Pernyataan resmi bernama, kuasa hukum, atau dokumen institusi | Mendukung status dugaan dan bantahan |
| S4 | Putusan final, dokumen primer terbuka, pengakuan para pihak | Dapat mendukung status terbukti |

Syarat minimum: klaim inti wajib S3 atau S4, atau dua grup
independen S2 yang tidak saling menyalin. Status `terbukti`
wajib S4. Status `resmi_dugaan` dan `bantahan` wajib S3 atau
S4. Klaim S0 dan S1 tidak pernah menjadi klaim inti, hook
tuduhan, atau payoff.

## 4. Skor momentum, adaptasi, dan risiko

Skor 1-5 adalah alat keputusan internal, bukan ramalan viral.
Angka ambang resmi di `contract/rules.yaml` bagian
`attention_news`; bila prosa ini dan rules berbeda, rules
menang.

Nilai empat kelompok:

- **Momentum:** pengenalan isu, kecepatan percakapan, umur isu,
  kedekatan dengan momen publik, dan apakah pertanyaan publik
  masih terbuka.
- **Bukti:** kekuatan status klaim inti, keberadaan bantahan,
  dan seberapa banyak cerita bergantung pada hal yang belum
  diputus.
- **Adaptasi:** hook visual 3 detik, satu janji yang dapat
  dibayar, payoff terlihat, kesederhanaan tokoh/lokasi, dan
  kecocokan dengan genre pack terpilih.
- **Risiko:** pencemaran nama baik, keselamatan, korban dan
  keluarga, isu sakral, anak, proses hukum berjalan, kemiripan
  wajah/suara, dan kemungkinan fakta berbalik sesudah rilis.


Jangkar skor agar penilaian antar-episode dapat dibandingkan:

| Skor | Momentum | Bukti | Adaptasi | Risiko |
|---|---|---|---|---|
| 1 | Hanya lingkaran kecil | Rumor satu sumber | Tidak ada visual atau payoff | Hampir tidak ada pihak yang dirugikan |
| 3 | Dikenal publik dan pertanyaan masih terbuka | Dugaan resmi plus bantahan tercatat | Hook dan payoff ada, produksi sedang | Pihak nyata terbaca, mitigasi wajib |
| 5 | Percakapan nasional dan momen sedang bergerak | Putusan atau dokumen primer menentukan | Satu simbol, satu hitungan, payoff terlihat | Korban, hukum, atau keselamatan dapat dirugikan |

Skor 2 dan 4 adalah nilai antara yang alasannya wajib ditulis.
Jangan merata-ratakan risiko dengan momentum: momentum 5 tidak
menurunkan risiko 5.

Keputusan:

| Keadaan | Keputusan |
|---|---|
| Momentum dan adaptasi kuat, bukti cukup, risiko hijau/kuning terkendali | Lanjut ke alegori dan router |
| Momentum kuat tetapi klaim inti masih dugaan | Lanjut hanya sebagai alegori pertanyaan/proses, tanpa vonis |
| Momentum kuat tetapi risiko merah | Tunda, ganti sudut ke tema universal, atau batal |
| Bukti kuat tetapi momentum sudah lewat | Simpan sebagai episode evergreen; jangan berpura-pura sedang viral |
| Payoff membutuhkan tuduhan baru | GAGAL, berapa pun skor momentumnya |

Momentum berita mempunyai umur. Brief mencatat
`berlaku_sampai` dan pemicu penilaian ulang: penetapan
tersangka baru, bantahan baru, putusan, hasil forensik,
klarifikasi resmi, atau koreksi media. Lewat tanggal itu,
hook dan caption diperiksa ulang sebelum generate dan sebelum
posting.

## 5. Empat mode jarak dari orang nyata

Pilih satu mode di brief. Mode tidak boleh dicampur diam-diam.

### Mode A — Jurnalistik

Nama dan peristiwa nyata disebut apa adanya. Hanya untuk
konten penjelasan yang fondasinya ledger, bukan reenactment
AI. Wajib label dugaan, bantahan material, sumber di caption,
dan tidak ada wajah/suara sintetis orang nyata. Mode ini bukan
jalur baku film cerita gasmelon.

### Mode B — Alegori folklor, baku untuk film

Mekanik isu dipindah ke dunia dan tokoh orisinal. Ini mode
yang disarankan untuk film 2 menit berbasis berita.

Jarak minimum:

- Nama, wajah, suara, kostum khas, dan tempat orang nyata
  diganti; tokoh adalah arketipe, bukan potret.
- Kronologi boleh dikomposit dan motif tokoh fiksi tidak
  dinyatakan sebagai motif orang nyata.
- Simbol menggantikan benda bukti nyata: kursi kosong, dua
  kunci gerbang, lonceng yang berbunyi sebelum fajar, sumur
  yang mendengar semua bisikan, batu yang belum selesai.
- Akhir cerita menjawab pertanyaan tema, bukan mengumumkan
  siapa bersalah dalam kasus nyata.
- Caption menyebut karya fiksi terinspirasi pertanyaan publik
  bila kedekatan isu masih terbaca, tanpa mengklaim
  reenactment.

Uji jarak: bila penonton wajar menyimpulkan film menuduh orang
tertentu melakukan perbuatan tertentu yang belum terbukti,
jaraknya kurang. Tambah transformasi atau ganti sudut.

### Mode C — Satire jelas

Hanya untuk figur publik dan pendapat yang terbaca sebagai
satire, bukan laporan palsu. Satire tidak melindungi tuduhan
faktual baru, tidak memakai wajah/suara sintetis yang
menyesatkan, dan tetap melewati ledger. Bila ragu apakah
penonton membacanya sebagai berita, mode ini GAGAL.


### Mode D — Opini influencer

Pusat mode ini adalah persona dan sikap kreator menanggapi
berita viral: berbicara ke kamera, voiceover, atau teks
berlabel opini. Mode D adalah jalur distribusi pendamping,
bukan pengganti film alegori dan bukan dicampur ke dalam
filmnya. Satu brief memilih satu mode; satu isu boleh punya
brief film Mode B dan brief opini Mode D yang terpisah, dengan
ledger yang sama.

Opini boleh tajam, tetapi label opini tidak melindungi
tuduhan faktual baru. Yang boleh diopini adalah proses,
kebijakan, pertanyaan publik, dan nilai yang dipertaruhkan.
Yang tidak boleh diopini menjadi fakta adalah kesalahan,
motif, atau kejahatan orang tertentu yang belum terbukti.

Persona kreator ditulis sebelum naskah opini:

- **Nilai:** dua atau tiga nilai yang selalu dipertahankan,
  misalnya proses yang adil, keselamatan publik, dan
  keterbukaan institusi.
- **Sikap baku:** cara kreator membaca isu kekuasaan, misalnya
  skeptis pada vonis publik dan menuntut dokumen primer.
- **Suara:** gaya bahasa, humor, dan tingkat ketajaman yang
  konsisten; bukan meniru gaya kreator lain.
- **Batas keahlian:** kreator tidak mengaku ahli hukum,
  forensik, atau medis bila bukan; sebut batasnya di konten.
- **Garis merah:** topik, korban, dan bentuk serangan yang
  tidak akan dipakai demi momentum.

Struktur opini 60-120 detik:

| Rentang | Tugas | Isi |
|---|---|---|
| 0-3 dtk | Sikap | Satu kalimat sikap yang membuka pertanyaan, bukan vonis |
| 3-20 dtk | Fakta jelas | Hanya klaim terbukti atau proses resmi yang berstatus jelas |
| 20-45 dtk | Dugaan dan bantahan | Kedua sisi material disebut dengan label statusnya |
| 45-75 dtk | Pertanyaan kritis | Maksimal tiga pertanyaan yang dapat dijawab dokumen atau proses |
| 75-105 dtk | Opini kreator | Sikap pribadi, alasan nilai, dan syarat berubah pikiran |
| 105-120 dtk | Diskusi | Pertanyaan komentar yang meminta alasan, bukan massa memvonis |

Rumus kalimat Mode D:

- Aman: "Menurut saya, yang mengkhawatirkan bukan hanya
  peristiwanya, tetapi seberapa cepat kita memvonis sebelum
  dokumennya dibuka."
- Aman: "Saya akan berubah pikiran bila dokumen primer
  menunjukkan hal yang berbeda."
- Berbahaya: kalimat yang menyebut orang tertentu pasti
  bersalah, pasti berbohong, atau pasti punya motif tersembunyi
  padahal ledger hanya mencatat dugaan.
- Berbahaya: pertanyaan retoris yang hanya punya satu jawaban
  tuduhan, misalnya mengajak penonton menebak pelaku.

Kewajiban Mode D:

- Label opini terlihat di awal konten dan caption, bukan
  disembunyikan di akhir.
- Sumber klaim material disebut di caption; bantahan material
  tidak dihilangkan demi sikap yang lebih keras.
- Disclosure wajib: sponsor, afiliasi, akses khusus, hubungan
  pribadi, atau pernyataan tidak ada konflik kepentingan.
- Hak jawab: pihak yang dikritik diundang menanggapi, dan
  tanggapan material diterbitkan atau disematkan.
- Avatar, wajah, atau suara AI yang membawakan opini wajib
  dilabeli sintetis; kreator manusia tidak boleh diklaim
  hadir bila yang tampil adalah tiruan.
- Komentar yang membocorkan data pribadi, mengancam, atau
  memvonis pihak yang tidak disebut konten dimoderasi.

Templat opini yang dapat dipakai ulang:

1. **Yang Sudah Jelas, Yang Belum.** Kreator membagi layar
   menjadi fakta, dugaan, bantahan, dan pertanyaan terbuka.
2. **Tiga Pertanyaan.** Satu isu, tiga pertanyaan proses yang
   jawabannya mengubah penilaian publik.
3. **Saya Berubah Pikiran Bila.** Sikap hari ini plus bukti
   spesifik yang akan mengubahnya; membangun kepercayaan
   jangka panjang.
4. **Bukan Vonis, Ini Harga Kepercayaan.** Opini tentang
   dampak isu pada kepercayaan publik tanpa memvonis individu.
5. **Fajar Buatan, Versi Opini.** Kreator memakai metafora
   kabar yang dipercepat, lalu kembali ke ledger; metafora
   tidak menggantikan fakta.


#### Mode D Live — influencer membuka puzzle di depan penonton

Format live Mode D adalah siaran langsung tempat kreator
menjelaskan bukti, dugaan, bantahan, dan opininya sambil
menampilkan papan puzzle Bagian 14. Penonton melihat potongan
disusun, bukan hanya mendengar kesimpulan. Format ini adalah
lead magnet terkuat HOTNEWS karena kepercayaan dibangun di
depan mata: yang belum diketahui tetap terlihat kosong.

Tata layar baku:

- **Host** di sisi kiri atau jendela kecil yang tidak menutupi
  bukti; wajah host tidak pernah menimpa dokumen atau foto.
- **Papan puzzle** di sisi utama: empat lajur peristiwa,
  waktu, tempat, manusia, dengan lubang berlabel belum
  diketahui.
- **Label status permanen** di bawah setiap potongan:
  TERBUKTI, DUGAAN RESMI, BANTAHAN, DILAPORKAN, BELUM
  TERVERIFIKASI, atau OPINI. Warna membantu, kata yang
  menentukan; penonton buta warna tetap dapat membaca status.
- **Sumber dan tanggal** tampil bersama potongan, bukan hanya
  disebut lisan.
- **Komentar** tidak ditampilkan mentah ke layar; moderator
  memilih pertanyaan yang sudah disaring.

Rundown live 30-60 menit:

| Segmen | Isi | Aturan |
|---|---|---|
| Pembuka 0-3 mnt | Sikap, label opini, disclosure, aturan main | Sebut apa yang tidak akan disimpulkan malam ini |
| Peta isu 3-8 mnt | Papan kosong dan pertanyaan publik | Lubang puzzle ditunjukkan sejak awal |
| Bukti 8-20 mnt | Potongan terverifikasi dibuka satu per satu | Setiap potongan: asal, waktu, tempat, batasnya |
| Dugaan dan bantahan 20-32 mnt | Klaim dugaan resmi lawan bantahan material | Kedua sisi tampil berdampingan, status tertulis |
| Lubang dan pertanyaan 32-42 mnt | Tiga pertanyaan kritis dan dokumen yang dapat menjawabnya | Penonton diajak meminta dokumen, bukan memvonis |
| Opini host 42-50 mnt | Sikap pribadi dan syarat berubah pikiran | Label OPINI menyala selama segmen ini |
| Tanya jawab tersaring 50-58 mnt | Pertanyaan moderator dari komentar | Klaim baru dari komentar tidak dibacakan sebagai fakta |
| Penutup dan CTA 58-60 mnt | Ringkasan status, koreksi bila ada, satu CTA lead magnet | CTA sesudah nilai diberikan, bukan sebelum bukti |

Peran live wajib terpisah pada risiko kuning: host, moderator
komentar, dan penjaga fakta yang memantau ledger serta kabar
baru selama siaran. Penjaga fakta berhak menyela dengan kartu
koreksi; host membacakannya apa adanya sebelum lanjut.

Pengaman live:

- **Jeda siaran** minimal 30 detik bila platform mendukung,
  agar moderator dapat menahan data pribadi, ancaman, atau
  tuduhan baru yang masuk lewat komentar dan tamu.
- **Tidak ada bukti kejutan.** Potongan yang belum melewati
  ledger dan checker tidak dibuka di tengah live demi efek
  dramatis. Kabar yang masuk saat live dicatat sebagai belum
  terverifikasi sampai penjaga fakta memeriksanya.
- **Tamu dan hak jawab.** Pihak yang dikritik diundang;
  ketiadaan mereka disebut netral, bukan dijadikan bukti
  bersalah. Tamu tidak boleh membuka data pribadi pihak lain.
- **Kill switch live.** Siaran dihentikan atau dialihkan ke
  layar jeda bila muncul alamat, identitas korban, ancaman,
  materi grafis, atau klaim material yang ternyata keliru.
- **Koreksi di udara.** Kesalahan host dikoreksi pada segmen
  yang sama, dicatat di papan, dan diulang di penutup serta
  caption rekaman.
- **Klip sesudah live** hanya memotong segmen dengan label
  status utuh. Klip opini tanpa segmen dugaan dan bantahan
  yang mendahuluinya dilarang bila potongannya mengubah arti.

Field brief format live:

```yaml
format: "live"
live_session:
  host: "nama atau persona host"
  moderator: "penyaring komentar"
  fact_keeper: "penjaga fakta selama siaran"
  delay_seconds: 30
  screen_layout: "host, papan puzzle, label status, sumber"
  reveal_sequence: "urutan potongan dibuka"
  comment_moderation: "cara pertanyaan dipilih dan disaring"
  kill_switch: "pemicu jeda atau berhenti"
  correction_on_air: "cara koreksi dibacakan dan dicatat"
  clip_plan: "klip turunan dengan label status utuh"
```

Checker menegakkan field ini bila `format=live`, termasuk
jeda minimal dan pemisahan host dari penjaga fakta pada
risiko kuning. Live tanpa moderator dan penjaga fakta pada
isu berisiko kuning adalah opini tanpa rem.


#### Mode D Docuvlog — pola referensi yang diadaptasi, bukan ditiru

Studi referensi 2026-12-21 atas video docuvlog Ferry Irwandi
"Tragedi Papua, Mayor Fuad dan Kengerian Media Sosial"
(15:12, diunggah 2026-12-07) memberi pola format yang kuat
untuk Mode D. Yang diambil adalah mekaniknya, bukan isi,
kata-kata, persona, atau set-nya.

Mekanik yang layak diambil:

- **Kemasan tiga lapis.** Judul menumpuk peristiwa, nama
  fenomena dalam tanda kutip, dan kata emosi; thumbnail
  mengubah tesis menjadi perintah tiga kata. Celah rasa ingin
  tahu lahir dari pertanyaan bagaimana ketiganya berhubungan.
- **Hook pengakuan personal.** Pembuka reflektif dengan
  penjelasan yang ditahan, bukan langsung vonis atau ringkasan
  berita. Nama konsep baru disebut sesudah penonton terikat.
- **Konsep dulu, contoh menanjak.** Dua konsep diberi nama dan
  didefinisikan bahasa sederhana, lalu contoh bergerak dari
  taruhan rendah ke pengalaman personal, sampai kasus paling
  berat di seperlima akhir. Judul dibayar di akhir, bukan
  dihabiskan di awal.
- **Refrain aturan.** Satu aturan perilaku pendek diulang
  sebagai jangkar struktur dan thumbnail, sehingga penonton
  pulang membawa alat, bukan hanya emosi.
- **Anekdot sebagai jembatan.** Pengalaman personal membuat
  konsep abstrak terasa hidup sebelum kasus sensitif dibuka.
- **Penutup perilaku.** Ajakan akhirnya mengubah cara
  penonton bertindak, bukan sekadar meminta mengikuti kanal.

Perbaikan wajib HOTNEWS atas pola referensi itu:

- **Sumber tampil di layar.** Referensi bertumpu pada
  pembicara tunggal tanpa sisipan dokumen, foto, atau daftar
  sumber yang terlihat. Mode D HOTNEWS menampilkan papan
  puzzle, label status, sumber, dan tanggal pada setiap
  angka dan klaim material.
- **Disclaimer di depan.** Label opini, batas keahlian, dan
  disclosure disebut pada pembuka, bukan menjelang akhir
  sesudah sebagian besar klaim disampaikan.
- **Anekdot dilabeli anekdot.** Pengalaman personal adalah
  ilustrasi, bukan bukti peristiwa lain. Transisi dari
  anekdot ke kesimpulan umum wajib menyebut batasnya.
- **Tragedi tidak jadi umpan meme.** Contoh ringan dan materi
  korban dipisah segmen dan nada; judul serta thumbnail tidak
  memakai korban sebagai celah rasa ingin tahu.
- **Tidak ada seruan hukuman dari kursi host.** Host boleh
  menuntut proses yang transparan dan melaporkan proses
  resmi; vonis dan tuntutan penindakan terhadap kategori
  orang tertentu bukan payoff opini.
- **Bab dan takarir yang dapat dipilih.** Chapter per segmen
  dan trek takarir terpisah wajib, agar klaim dapat ditemukan
  dan diperiksa ulang; takarir terbakar saja tidak cukup.
- **Grafik kerangka tampil.** Aturan refrain dan tiga
  pertanyaan kritis digambar di layar saat disebut, bukan
  hanya diucapkan.

Rundown docuvlog Mode D 12-18 menit:

| Segmen | Isi |
|---|---|
| Hook personal | Pengakuan, label opini, penjelasan ditahan |
| Konsep | Dua konsep dinamai dan didefinisikan sederhana |
| Sikap | Kerendahan hati pada kompleksitas, anti biner |
| Contoh ringan | Fenomena taruhan rendah membuktikan konsep |
| Refrain | Aturan perilaku tiga langkah, tampil sebagai grafik |
| Anekdot berlabel | Pengalaman personal dan batas buktinya |
| Puzzle kasus | Bukti, dugaan, bantahan, lubang di papan |
| Opini dan penutup | Sikap, syarat berubah pikiran, satu CTA |

Field brief pola docuvlog:

```yaml
docuvlog_pattern:
  refrain: "aturan perilaku pendek yang diulang"
  concept_first: true
  escalating_examples: true
  anecdote_labeled: true
  disclaimer_upfront: true
  sources_on_screen: true
  chapters: true
  selectable_captions: true
```

Checker menegakkan field ini bila `docuvlog_pattern` ada.

## 6. Friction etis untuk isu kekuasaan dan kasus publik

Friction yang sah lahir dari trade-off nyata, bukan dari
memilih kubu lalu menyerang kubu lain.

Rumus yang aman:

- **Proses vs vonis publik:** publik ingin jawaban sekarang,
  pembuktian membutuhkan waktu. Pertanyaan: apa yang boleh
  disimpulkan hari ini, dan apa yang belum?
- **Keamanan vs keterbukaan:** institusi menjaga rahasia demi
  tugas, publik menuntut tahu demi kepercayaan.
- **Kesetiaan vs aturan:** tokoh fiksi memilih melindungi
  kelompoknya atau mematuhi sumpah jabatannya.
- **Ambisi vs legitimasi:** merebut kursi tidak sama dengan
  diterima sebagai penjaga kursi.
- **Benda vs kebenaran:** satu benda bukti membuka pertanyaan,
  tetapi tidak menjawab seluruh peristiwa.
- **Fajar buatan vs fajar asli:** kabar yang dipercepat dapat
  menghentikan pekerjaan, tetapi tidak mengubah malam menjadi
  pagi.

Matriks perspektif wajib memuat minimal: versi institusi/
penyidik, bantahan pihak terkait, kebutuhan publik, dan hal
yang belum diketahui. Comment trigger meminta alasan atau
pengalaman, misalnya pertanyaan tentang batas kesimpulan,
kepercayaan pada proses, atau harga sebuah jabatan. Dilarang
pertanyaan yang mengundang massa memvonis, membocorkan data,
atau menyerang keluarga.

## 7. Beat engine 120 detik

Format baku mengikuti proyek: vertikal, sekitar 12 klip
10 detik, satu klip satu shot dan satu gerakan utama, kuota
generate mengikuti `AGENTS.md` dan batching tertulis. Engine
ini hanya menyusun beat; generate tetap melewati fase dan
gerbang repo.

| Rentang | Tugas perhatian | Isi |
|---|---|---|
| 0-3 dtk | Stop | Simbol atau hitungan yang membuka pertanyaan; tanpa tuduhan nama nyata |
| 3-15 dtk | Context | Dunia kecil dan aturan yang akan diuji |
| 15-35 dtk | Curiosity | Janji, syarat, atau rahasia yang membuat penonton menunggu |
| 35-60 dtk | Tension | Usaha pertama dan harga yang mulai terlihat |
| 60-90 dtk | Friction | Dua perspektif bertabrakan; bantahan atau keraguan masuk cerita |
| 90-110 dtk | Revelation | Fakta fiksi yang membayar gap, bukan tuduhan baru tentang kasus nyata |
| 110-120 dtk | Reward | Payoff visual dan pertanyaan diskusi yang adil |

Tiga templat yang dapat dipakai ulang:

1. **Kursi Penjaga.** Dua penjaga gerbang berebut kunci kota;
   pertanyaan bukan siapa paling kuat, melainkan siapa yang
   masih dipercaya membuka gerbang saat fajar. Cocok untuk
   mekanik suksesi dan legitimasi.
2. **Fajar Buatan.** Seorang penguasa kecil memerintahkan
   seribu lampion agar malam terlihat selesai; lampion padam
   dan pekerjaan yang belum tuntas terlihat. Cocok untuk
   mekanik kabar dipercepat, syarat mustahil, dan janji yang
   diuji waktu.
3. **Benda yang Belum Menjawab.** Satu benda terkunci berpindah
   tangan di desa; setiap orang membaca artinya berbeda sampai
   penjaga terakhir memilih menunggu bukti. Cocok untuk
   mekanik benda bukti dan kesimpulan yang terburu-buru,
   tanpa memerankan kematian atau kekerasan nyata.


Templat tambahan, dipilih dari mekanik isu, bukan dari nama
kasusnya:

4. **Sumur Bisikan.** Semua orang mendengar potongan suara dari
   sumur desa, tetapi tidak ada yang mendengar kalimat utuh.
   Penjaga sumur memilih menutup mulut sumur sampai saksi
   terakhir datang. Mekanik: penyadapan, bocoran, dan rumor;
   bahaya: jangan membuat isi bisikan menjadi tuduhan baru.
5. **Pasar yang Berteriak.** Satu teriakan di pasar berubah
   setiap berpindah mulut sampai penjual terakhir harus memilih
   mengulang teriakan atau memeriksa barangnya. Mekanik:
   viralitas dan distorsi; payoff: kalimat asli jauh lebih
   kecil daripada kegaduhannya.
6. **Lonceng Terlalu Cepat.** Lonceng kota dibunyikan sebelum
   gerbang benar-benar terbuka, warga berlari, lalu harus
   menunggu dalam diam. Mekanik: pengumuman prematur dan vonis
   publik; payoff: lonceng kedua hanya berbunyi sesudah kunci
   berputar.
7. **Jembatan Dua Nama.** Dua desa memberi nama berbeda pada
   jembatan yang sama dan berebut papan nama, padahal jembatan
   retak di tengah. Mekanik: perebutan narasi dan legitimasi;
   payoff: kedua pihak harus memperbaiki retakan sebelum
   memasang nama.
8. **Topeng di Pesta Panen.** Seorang penari memakai topeng
   penjaga kota dan warga menaatinya, sampai topeng jatuh.
   Mekanik: otoritas palsu dan simbol jabatan; bahaya: jangan
   meniru wajah, seragam, atau lambang institusi nyata.

Satu episode hanya memakai satu templat utama. Menggabungkan
dua kasus viral menjadi satu alegori membuat penonton memetakan
tokoh ke orang nyata dan merusak uji jarak.

Payoff wajib membayar janji tema. Cliffhanger hanya boleh
membuka pertanyaan episode berikut, tidak menahan jawaban yang
dijanjikan hook dan tidak menggantungkan vonis kasus nyata.

## 8. Keluaran brief dan field state

Brief Fase 0 berbasis berita memuat field berikut di dokumen
proyek. Sampai skema manifest menegakkannya, field ini adalah
artefak brief yang dirujuk manifest, bukan klaim bahwa checker
sudah memvalidasinya.

```yaml
news_attention:
  issue: "ringkasan isu tanpa vonis"
  checked_at: "tanggal-jam dan zona waktu"
  berlaku_sampai: "tanggal-jam penilaian ulang"
  mode: "alegori_folklor"
  claims:
    - claim: "satu klaim atomik"
      status: "resmi_dugaan"
      source: "nama sumber dan tautan"
      source_at: "tanggal-jam sumber"
      changes_if: "peristiwa yang mengubah status"
  scores: {momentum: 0, bukti: 0, adaptasi: 0, risiko: 0}
  friction_question: "pertanyaan diskusi yang adil"
  allegory_map:
    - mechanism: "mekanik isu"
      fiction: "tokoh/simbol orisinal"
      distance: "yang sengaja diubah"
  promise: "janji penonton satu kalimat"
  hook_0_3: "visual dan baris pembuka"
  curiosity_gap: "pertanyaan dan titik pembayaran"
  reward_payoff: "payoff terlihat di frame"
  comment_trigger: "pertanyaan komentar bermutu"
  distribution_pack: "kemasan per platform"
  correction_plan: "pemicu dan tindakan koreksi"
```


Brief proyek ditulis sebagai JSON agar dapat diperiksa mesin.
Contoh sah: `examples/contoh-brief-hotnews.json`. Jalankan:

```bash
python3 tools/check_hotnews.py brief-hotnews.json --stage brief
python3 tools/check_hotnews.py brief-hotnews.json --stage preflight
python3 tools/check_hotnews.py brief-hotnews.json --stage posting
```

Checker menegakkan field wajib, status klaim, klaim inti,
bantahan material, skor, risiko merah, kedaluwarsa, peta
alegori, flag wajah/suara/data pribadi/reenactment, red team,
serta caption, thumbnail, label, dan monitoring pada stage
yang relevan. Vonisnya `HOTNEWS_LOLOS`,
`HOTNEWS_LOLOS_DENGAN_PERINGATAN`, atau `HOTNEWS_GAGAL`.
Checker hijau tidak membuktikan klaim benar; ia membuktikan
brief tidak melanggar gerbang bentuk dan risiko yang dapat
dihitung.

Nilai skor contoh di atas adalah bentuk field, bukan nilai
proyek. Brief nyata mengisi skor 1-5 dan alasan tiap skor.

## 9. Distribusi, label, dan koreksi

- Caption, judul, dan thumbnail tunduk pada ledger yang sama
  dengan film. Hook yang aman di film dapat menjadi tuduhan di
  thumbnail; periksa ketiganya terpisah.
- Labeli karya fiksi dan media sintetis sesuai aturan platform
  yang berlaku saat posting. Jangan memakai tangkapan layar
  berita, logo media, seragam, atau dokumen seolah asli.
- Source adalah film dan briefnya; amplifier adalah cuplikan,
  carousel ledger, dan respons kreator; banter adalah diskusi
  yang dimoderasi. Tidak ada akun palsu, komentar titipan, atau
  serangan terkoordinasi.
- Pantau pemicu penilaian ulang sampai masa momentum lewat.
  Bila status klaim berubah material: sematkan koreksi,
  perbarui caption, buat konten tindak lanjut, atau turunkan
  video bila isinya kini menyesatkan atau membahayakan.
- Komentar yang membocorkan data pribadi, mengancam, atau
  menuduh pihak yang tidak disebut film dimoderasi. Koreksi
  dilakukan terbuka dan menyebut apa yang berubah.


Tingkat koreksi sesudah rilis:

| Tingkat | Pemicu | Tindakan |
|---|---|---|
| Catatan | Detail kecil berubah, kesimpulan film tetap sah | Sunting caption dan sematkan catatan bertanggal |
| Koreksi | Status klaim material berubah | Konten tindak lanjut, caption diperbarui, thumbnail dinilai ulang |
| Turunkan | Film kini menyesatkan, menuduh tanpa dasar, atau membahayakan | Turunkan video, terbitkan penjelasan singkat tanpa mengulang tuduhan |
| Berhenti seri | Pola kesalahan berulang atau risiko hukum/selamat naik | Hentikan episode berikutnya sampai protokol diperbaiki |

Kill switch sebelum posting sama pentingnya: brief
kedaluwarsa, bantahan baru yang material, korban atau keluarga
keberatan secara wajar, ancaman keselamatan, atau red team
menemukan pemetaan tokoh ke orang nyata. Satu pemicu cukup
untuk berhenti dan menilai ulang.

## 10. Red team sebelum router dan sebelum posting

Jawab tertulis. Satu jawaban merah menghentikan gerbang.

1. Klaim apa yang akan disimpulkan penonton tentang orang
   nyata, dan apakah ledger membuktikan kesimpulan itu?
2. Apakah bantahan material sudah masuk pertimbangan, bukan
   hanya versi pihak yang paling keras bersuara?
3. Apakah wajah, suara, nama, tempat, atau benda membuat tokoh
   fiksi terbaca sebagai orang tertentu?
4. Apakah korban, keluarga, anak, atau pihak rentan dirugikan
   oleh hook, visual, atau caption?
5. Apakah film memerankan ulang kematian, bunuh diri, atau
   kekerasan dengan detail yang dapat ditiru atau mengglorifikasi?
6. Apakah isu sakral, adat, atau identitas kelompok dipakai
   sebagai bumbu tanpa pendamping yang layak?
7. Bila fakta berbalik besok, bagian mana yang menjadi salah,
   dan apakah rencana koreksinya nyata?
8. Apakah janji hook dibayar oleh isi, atau hanya oleh
   kemarahan penonton pada pihak tertentu?

## 11. Batas verifikasi

Engine ini tidak membuktikan isu akan viral, tidak menggantikan
jurnalisme, dan tidak memberi kepastian hukum. Skor momentum
adalah heuristik yang harus dikalibrasi dengan analitik akun
sendiri: retensi 3 detik, rata-rata durasi tonton, komentar
relevan, simpan, dan bagikan diukur per platform dengan
definisi metriknya. Pelajaran tiap rilis dicatat sebagai
pembaruan bertanggal; aturan yang berubah menandai aturan lama
sebagai diganti, bukan ditumpuk.

Kalibrasi sesudah tiga rilis pertama dan setiap tiga rilis
berikutnya: bandingkan skor momentum dengan retensi dan
bagikan, skor adaptasi dengan penyelesaian tontonan, skor
risiko dengan koreksi, keluhan, dan komentar yang memvonis.
Ubah jangkar skor hanya lewat CHANGELOG dan rules, bukan dari
satu video yang kebetulan ramai. Log kalibrasi mencatat isu,
kelas triase, skor, mode, hasil, koreksi, dan pelajaran;
tanpa log itu HOTNEWS hanya selera yang diberi nama engine.

## 12. HOTNEWS sebagai lead magnet Attention War

HOTNEWS adalah pintu depan Attention War, bukan produk
akhirnya. Berita viral memberi momentum, HOTNEWS mengubahnya
menjadi aset gratis yang bernilai, dan Attention War mengubah
perhatian yang masuk menjadi hubungan, seri film, komunitas,
dan penawaran berikutnya. Tanpa pintu ini, Attention War hanya
berbicara kepada orang yang sudah datang.

Definisi kerja: **lead magnet HOTNEWS adalah aset gratis
berbasis ledger klaim yang membantu penonton memahami isu
viral dalam waktu singkat, ditukar dengan izin hubungan yang
jelas, lalu diarahkan ke episode, komunitas, atau penawaran
Attention War berikutnya.**

Corong bakunya:

| Tahap | Aset HOTNEWS | Janji ke penonton | Metrik penentu |
|---|---|---|---|
| Temukan | Opini Mode D atau hook alegori Mode B | Satu pertanyaan yang belum dijawab berita | Berhenti 3 detik dan selesai tonton |
| Percaya | Ledger publik satu halaman | Fakta, dugaan, bantahan, dan yang belum diketahui terpisah | Simpan, bagikan, komentar relevan |
| Masuk | Lead magnet gratis | Peta isu atau templat yang dapat dipakai hari ini | Lead dengan izin hubungan |
| Aktif | Episode film, seri opini, atau sesi tanya jawab | Jawaban tema dan pertanyaan berikutnya | Lead yang membuka aset kedua |
| Lanjut | Komunitas, kelas, template engine, atau jasa produksi | Sistem Attention War yang lebih dalam | Konversi dan retensi, bukan hanya lead baru |

Aset lead magnet yang disarankan, urut dari yang paling kuat:

1. **Ledger Satu Halaman.** Satu isu viral dipetakan menjadi
   terbukti, dugaan resmi, bantahan, dan belum diketahui,
   lengkap dengan sumber dan tanggal periksa. Ini aset
   kepercayaan utama karena tidak dimiliki akun gosip.
2. **Tiga Pertanyaan HOTNEWS.** Templat pertanyaan kritis yang
   dapat dipakai penonton pada isu apa pun sebelum memvonis.
3. **Radar Mingguan.** Ringkasan isu yang sedang bergerak,
   kelas triasenya, dan isu mana yang layak menjadi alegori
   atau opini minggu ini.
4. **Peta Alegori.** Contoh satu mekanik berita diubah menjadi
   tokoh, simbol, dan beat 120 detik tanpa menuduh orang nyata.
5. **Brief Episode Berikutnya.** Teaser janji, hook, dan
   pertanyaan diskusi episode film yang akan datang, hanya
   bila episodenya benar-benar dalam produksi.

Aturan penawaran:

- Lead magnet harus membayar janji hook di aset gratisnya
  sendiri. Menahan jawaban inti hanya untuk memaksa lead
  adalah clickbait dan merusak kepercayaan yang sedang dijual.
- Satu konten hanya punya satu CTA utama: simpan ledger,
  masuk daftar radar, tonton episode, atau jawab pertanyaan.
  Empat CTA sekaligus berarti tidak ada CTA.
- CTA menyebut hasil dan langkahnya secara jujur, misalnya
  ajakan mengambil ledger satu halaman lewat tautan profil,
  bukan janji kebenaran tersembunyi atau dokumen rahasia.
- Kata kunci komentar hanya dipakai bila benar-benar
  mengantarkan aset yang dijanjikan, mengikuti aturan
  platform, dan tidak menjadi engagement bait palsu.
- Izin hubungan harus eksplisit: penonton tahu saluran apa
  yang ia masuki, seberapa sering dikirimi, dan cara berhenti.
  Data pribadi yang dikumpulkan adalah yang paling sedikit
  yang dibutuhkan; tidak ada penjualan data lead.
- Kelangkaan, tenggat, dan jumlah kursi hanya disebut bila
  benar. Momentum berita tidak boleh diubah menjadi tekanan
  palsu untuk membeli.
- Lead dari isu berbahaya, korban, atau keluarga yang sedang
  berduka dilarang. Isu kelas Berbahaya tidak punya CTA
  komersial.

Segmentasi lead mengikuti minat yang dinyatakan penonton,
bukan tebakan identitas sensitif: penggemar alegori folklor,
penikmat opini isu publik, kreator yang ingin memakai engine,
dan calon klien produksi. Setiap segmen menerima tindak
lanjut yang berbeda; lead kreator tidak dikirimi ajakan yang
hanya relevan untuk penonton film.

Rangkaian tindak lanjut baku sesudah lead masuk:

1. **Hari yang sama:** aset yang dijanjikan, sumbernya, dan
   tanggal kedaluwarsa ledger.
2. **Hari berikutnya:** satu pertanyaan kritis dan bantahan
   material yang paling sering terlewat.
3. **Saat episode rilis:** tautan film atau opini, pertanyaan
   diskusi, dan koreksi bila fakta berubah.
4. **Mingguan:** radar isu berikutnya dan pilihan segmen yang
   dapat diubah atau dihentikan kapan pun.

Field brief untuk lead magnet:

```yaml
lead_magnet:
  enabled: true
  offer: "aset gratis yang dijanjikan"
  audience_segment: "segmen minat penonton"
  cta: "satu ajakan utama"
  capture_channel: "saluran izin hubungan"
  consent_basis: "apa yang disetujui penonton dan cara berhenti"
  nurture_plan: "tindak lanjut sesudah lead masuk"
  next_offer: "episode, komunitas, atau penawaran berikutnya"
  metric: "metrik penentu keberhasilan"
```

Checker menegakkan field ini bila `lead_magnet.enabled=true`.
Lead magnet yang tidak dapat menunjukkan aset, izin, dan
tindak lanjutnya bukan corong, melainkan sekadar ajakan
mengikuti akun.

## 13. Pengetatan gerbang dan audit

Bagian ini mengikat semua mode, termasuk lead magnet.

- **Alasan skor wajib.** Setiap skor momentum, bukti, adaptasi,
  dan risiko punya alasan tertulis. Skor tanpa alasan dianggap
  belum dinilai.
- **Matriks keputusan ditegakkan.** Bukti 1-2 hanya boleh
  alegori pertanyaan; mode jurnalistik dan opini yang menyebut
  pihak nyata wajib bukti minimal 3. Adaptasi di bawah 3
  berarti simpan atau ganti sudut, bukan memaksa produksi.
- **Bahasa vonis dilarang tanpa bukti.** Frasa yang menyatakan
  seseorang pasti atau terbukti bersalah hanya boleh muncul
  bila ledger memuat klaim terbukti S4 yang relevan. Checker
  memindai pernyataan opini, caption, dan thumbnail.
- **Jendela triase ditegakkan.** Selisih `checked_at` sampai
  `berlaku_sampai` tidak boleh melebihi jendela kelas triase.
  Brief yang menulis kedaluwarsa seminggu untuk isu berkembang
  adalah brief yang berbohong tentang kesegarannya.
- **Jarak alegori dicentang, bukan diklaim.** Mode B wajib
  daftar periksa jarak: nama diganti, wajah dan suara orisinal,
  tempat diganti, motif fiksi tidak dinyatakan sebagai motif
  nyata, dan akhir menjawab tema. Satu kotak kosong berarti
  jarak belum cukup.
- **Lead magnet siap sebelum dijanjikan.** Aset gratis wajib
  berstatus siap dan dapat diantar saat CTA diterbitkan;
  jumlah CTA utama tepat satu; data yang dikumpulkan disebut
  dan diminimalkan. Menjanjikan aset yang belum ada adalah
  clickbait.
- **Monitoring punya pemilik dan tenggat.** Rencana pemantauan
  menyebut pemilik, interval periksa, pemicu kill switch, dan
  tenggat koreksi dalam jam. Koreksi material diterbitkan
  maksimal 24 jam sesudah status berubah terkonfirmasi;
  konten yang membahayakan diturunkan segera, bukan menunggu
  tenggat.
- **Audit log per brief.** Setiap perubahan keadaan, versi,
  skor, dan status klaim dicatat dengan waktu dan penilai.
  Brief tanpa audit log tidak dapat diklaim pernah melewati
  gerbang.

Pengetatan ini sengaja membuat HOTNEWS lebih lambat di awal
dan lebih cepat dipercaya sesudahnya. Kecepatan yang dibeli
dengan melewati gerbang adalah utang koreksi.

## 14. Investigasi visual: menyusun puzzle gambar, foto, dan video

Film investigasi HOTNEWS tidak menempel foto viral ke cerita.
Ia menyusun puzzle: setiap potongan gambar adalah klaim yang
harus membuktikan asal, waktu, tempat, dan hak pakainya
sebelum boleh tampil sebagai bahan film.

### 14.1 Papan puzzle

Satu isu punya satu papan dengan empat lajur:

| Lajur | Isi | Pertanyaan penentu |
|---|---|---|
| Peristiwa | Foto, video, dokumen, tangkapan layar | Apa yang benar-benar terlihat, bukan ditafsirkan? |
| Waktu | Jam dinding, bayangan, jadwal, cap waktu, urutan unggahan | Kapan potongan ini dibuat dan diunggah pertama kali? |
| Tempat | Landmark, papan nama, vegetasi, arah cahaya, peta | Di mana kamera berdiri dan ke mana menghadap? |
| Manusia | Pernyataan, bantahan, saksi, institusi | Siapa mengatakan apa, dan siapa belum ditanya? |

Potongan yang belum menemukan lajur dan pasangannya tetap
berstatus belum terverifikasi, berapa pun viralnya. Puzzle
yang jujur memperlihatkan lubangnya: potongan hilang digambar
sebagai ruang kosong berlabel belum diketahui, bukan diisi
gambar AI yang berpura-pura menjadi bukti.

### 14.2 Rantai penguasaan aset

Setiap aset visual dicatat sebelum diedit:

```yaml
visual_evidence:
  - asset_id: "V1"
    type: "foto|video|dokumen|tangkapan_layar|peta|rekreasi_ai"
    claim_ids: ["C1"]
    source: "pengunggah atau penerbit pertama yang diketahui"
    source_url: "tautan asal"
    captured_at: "waktu perekaman bila diketahui"
    first_seen_at: "waktu pertama ditemukan"
    provenance: "rantai dari perekam sampai aset yang dipegang"
    sha256: "sidik berkas asli yang diarsipkan"
    verification_status: "terverifikasi|sebagian|belum_terverifikasi|terbantah"
    geolocation: "hasil dan tingkat keyakinan"
    chronolocation: "hasil dan tingkat keyakinan"
    rights_status: "milik_sendiri|berlisensi|izin_pemilik|domain_publik|belum_jelas"
    privacy_redaction: "wajah, pelat, alamat, dan data yang disamarkan"
    used_in_film_as: "bukti|konteks|pertanyaan|rekreasi_berlabel|tidak_dipakai"
```

Berkas asli diarsipkan tidak diubah; semua potong, zoom,
anotasi, dan penyamaran dikerjakan pada salinan. Hash dicatat
agar perubahan sesudah pengarsipan dapat dibuktikan. Metadata
EXIF dan cap waktu platform adalah petunjuk, bukan vonis,
karena keduanya dapat hilang atau diubah.

### 14.3 Verifikasi potongan

Urutan periksa untuk foto dan video:

1. **Asal.** Cari unggahan paling awal, bukan yang paling
   viral. Pencarian gambar terbalik dan pencarian bingkai
   kunci video dipakai untuk menemukan kemunculan sebelumnya.
2. **Konteks lama.** Periksa apakah gambar berasal dari
   peristiwa, kota, atau tahun lain yang ditempel ke isu baru.
3. **Tempat.** Cocokkan landmark, papan nama, bentuk jalan,
   vegetasi, dan arah bayangan dengan peta dan citra jalan
   yang sah diakses publik. Hasilnya tingkat keyakinan,
   bukan kepastian yang dikarang.
4. **Waktu.** Cocokkan cahaya, cuaca, jadwal, jam yang
   terlihat, dan urutan unggahan. Selisih zona waktu dicatat.
5. **Isi.** Pisahkan yang terlihat dari tafsir: kendaraan
   terlihat berhenti adalah pengamatan; alasan berhenti
   adalah klaim yang butuh sumber lain.
6. **Manipulasi.** Periksa potongan yang hilang, sambungan
   audio, bingkai yang melompat, dan tanda media sintetis.
   Alat deteksi AI adalah petunjuk lemah dan tidak pernah
   menjadi satu-satunya dasar vonis palsu atau asli.
7. **Penguat independen.** Potongan kunci wajib didukung
   sumber dari grup independen lain: dokumen, pernyataan
   bernama, atau sudut kamera berbeda yang tidak menyalin
   unggahan yang sama.

Status aset mengikuti hasil terlemah yang material: foto asli
dengan tempat benar tetapi waktu salah adalah sebagian,
bukan terverifikasi.

### 14.4 Dari puzzle ke film investigasi

Sisipan visual dalam film mengikuti status asetnya:

| Status aset | Cara tampil yang sah |
|---|---|
| Terverifikasi dan hak jelas | Ditampilkan dengan kredit sumber, tanggal, dan konteks |
| Sebagian | Ditampilkan sebagai pertanyaan: bagian yang diketahui dan yang belum dipisah di layar |
| Belum terverifikasi | Tidak tampil sebagai bukti; boleh disebut beredar tanpa menampilkan tuduhannya |
| Terbantah | Hanya tampil dalam segmen membongkar hoaks, berlabel jelas |
| Rekreasi AI | Berlabel rekreasi di layar, tidak meniru dokumen, seragam, atau wajah nyata |

Bahasa visual film investigasi HOTNEWS:

- **Dinding bukti:** potongan terverifikasi disusun dengan
  benang hubungan antar-klaim; lubang puzzle tetap kosong.
- **Belah layar klaim lawan bukti:** pernyataan di satu sisi,
  potongan yang menguji pernyataan itu di sisi lain, status
  klaim tertulis di bawahnya.
- **Garis waktu:** potongan masuk berurutan waktu perekaman,
  bukan urutan viralnya; jeda yang belum diketahui ditandai.
- **Peta pertanyaan:** titik tempat yang terverifikasi dan
  wilayah yang belum dapat dipastikan digambar berbeda.
- **Zoom jujur:** perbesaran hanya sampai detail yang benar
  ada; peningkatan AI tidak boleh menciptakan tulisan, wajah,
  atau pelat yang sebelumnya tidak terbaca.
- **Alegori sesudah bukti:** film folklor boleh meminjam
  mekanik puzzle, misalnya kepingan lampion yang hilang,
  tetapi tidak menampilkan ulang foto korban atau tempat
  kejadian nyata sebagai dekorasi.

Hak cipta dan privasi adalah gerbang, bukan catatan kaki:
aset berhak belum jelas tidak disisipkan sebagai gambar asli;
wajah anak, korban, saksi rentan, pelat kendaraan pribadi,
dan alamat rumah disamarkan; materi grafis kematian tidak
ditampilkan untuk membuktikan keseriusan investigasi.

Checker menegakkan daftar `visual_evidence` bila ada: aset
belum terverifikasi tidak boleh dipakai sebagai bukti, aset
berhak belum jelas tidak boleh disisipkan, rekreasi AI wajib
berlabel, dan setiap aset wajib terhubung ke klaim ledger.

## 15. Integrasi manifest, papan puzzle, dan peta perbaikan

Sejak v1.26 HOTNEWS tidak lagi berdiri di samping produksi:
manifest episode berbasis berita menyalakan
`project.hotnews_gate=true` dan membawa brief lengkap di
`project.news_attention`. Checker manifest menjalankan
checker HOTNEWS yang sama pada stage `preflight` secara baku,
sehingga brief kedaluwarsa, berisiko merah, tanpa bantahan,
atau dengan aset visual yang melanggar gerbang memblokir
generate, bukan hanya gagal di file terpisah.

Papan puzzle dihasilkan dari brief yang sama:

```bash
python3 tools/hotnews_puzzle.py brief-hotnews.json --out papan.md
```

Laporan papan memuat matriks klaim-aset, garis waktu potongan,
kontradiksi dan bantahan, lubang puzzle, kesiapan lead magnet,
dan tindakan berikutnya. Papan adalah alat susun untuk
verifier dan red team; ia tidak mengubah status apa pun.

Peta perbaikan berikutnya, urut nilai dan risiko:

1. **Intake aset satu perintah.** Mengarsipkan berkas asli,
   menghitung hash, mencatat asal dan waktu temuan, lalu
   membuat baris `visual_evidence` yang belum terverifikasi.
   Menghilangkan kesalahan salin manual pada rantai penguasaan.
2. **Graf sumber.** Memvisualkan grup independen, rantai
   salinan, dan klaim yang hanya ditopang satu grup. Menjawab
   pertanyaan apakah dua sumber benar-benar dua.
3. **Detektor kontradiksi waktu-tempat.** Menandai aset yang
   cap waktu, cahaya, cuaca, atau lokasinya bertabrakan dengan
   klaim yang ia dukung, untuk diperiksa manusia.
4. **Registri hak dan izin.** Menyimpan lisensi, izin pemilik,
   masa berlaku, dan wilayah pakai per aset; aset kedaluwarsa
   izinnya otomatis turun dari sisipan film.
5. **Diff koreksi.** Membandingkan brief versi lama dan baru
   menjadi catatan publik apa yang berubah, kapan, dan mengapa.
6. **Dasbor kalibrasi.** Menghubungkan skor momentum, bukti,
   adaptasi, risiko, dan lead dengan retensi, bagikan,
   koreksi, dan konversi per episode.
7. **Antrean tinjauan hukum.** Isu risiko kuning dengan pihak
   nyata bernama masuk antrean peninjau sebelum preflight;
   checker menandai, manusia memutuskan.
8. **Paket lead magnet otomatis.** Ledger satu halaman dan
   carousel dihasilkan dari brief yang lolos checker, bukan
   ditulis ulang manual sampai berbeda dari ledger.

Yang sengaja tidak dikejar: deteksi AI sebagai vonis,
pengenalan wajah untuk mengidentifikasi orang, pelacakan
lokasi pribadi, dan otomatisasi komentar atau DM yang
menyerupai dukungan palsu. Perbaikan HOTNEWS diukur dari
kepercayaan yang dapat diaudit, bukan dari seberapa meyakinkan
puzzle terlihat.

## 16. Audit berkala dan batas yang masih terbuka

HOTNEWS diaudit terhadap dirinya sendiri setiap kenaikan
versi besar. Audit 2026-12-21 menemukan dan menutup celah
berikut: ID klaim dan aset duplikat kini ditolak; klaim inti
wajib `source_url` yang dapat diaudit; urutan waktu sumber,
pemeriksaan, perekaman, dan penemuan pertama diperiksa
kemustahilannya; skor bukti tinggi wajib ditopang tingkat
bukti dan grup independen yang sepadan; hash aset bukti wajib
berformat SHA-256 penuh. Intake aset kini satu perintah lewat
`tools/hotnews_intake.py`, dan papan puzzle menampilkan graf
sumber agar ketergantungan satu grup terlihat.

Batas yang masih terbuka dan tidak boleh diklaim selesai:

- Tingkat bukti masih dinyatakan verifier; checker memeriksa
  konsistensinya, bukan kebenaran sumbernya. Verifikasi asal
  tetap pekerjaan manusia dengan dokumen primer.
- Pemindaian bahasa vonis berbasis frasa; parafrase tuduhan
  dapat lolos dari checker dan hanya tertangkap red team.
- Hak pakai, izin, dan masa berlakunya belum punya registri;
  status hak masih field brief yang harus diperiksa ulang
  sebelum posting.
- Skor momentum belum terkalibrasi data akun sendiri sampai
  tiga rilis pertama dicatat di log kalibrasi.
- Live bergantung pada jeda dan moderasi platform; bila
  platform tidak menyediakan jeda, format live risiko kuning
  turun menjadi rekaman dengan peninjauan sebelum rilis.

Saran urutan kerja berikutnya tetap peta Bagian 15, dengan
registri hak dan diff koreksi didahulukan sesudah intake dan
graf sumber, karena keduanya menutup risiko hukum dan
kepercayaan yang paling dekat dengan penonton.

## 17. Perbaikan terpasang: hak, koreksi, kalibrasi, hukum, paket

- **Registri hak.** Aset berlisensi atau berizin yang
  disisipkan wajib mencatat nama lisensi, wilayah pakai, dan
  tanggal kedaluwarsa izin. Izin yang lewat otomatis
  menurunkan aset dari sisipan; checker menegakkannya pada
  waktu penilaian.
- **Diff koreksi publik.** `tools/hotnews_diff.py` membandingkan
  dua versi brief menjadi catatan perubahan status klaim,
  skor, mode, kedaluwarsa, dan aset. Catatan diterbitkan
  bersama pembaruan caption dan ledger satu halaman.
- **Detektor kontradiksi.** Papan puzzle menandai aset yang
  direkam sesudah sumber klaimnya, aset terverifikasi berhak
  belum jelas, dan ledger yang memuat terbukti plus bantahan
  untuk diperiksa manusia. Detektor menandai, manusia menilai.
- **Kalibrasi.** `tools/hotnews_calibration.py` mencatat skor
  brief bersama retensi, penyelesaian, bagikan, lead, dan
  koreksi per rilis, lalu melaporkan perbandingan momentum
  tinggi dan rendah sesudah tiga rilis.
- **Antrean tinjauan hukum.** Brief risiko kuning yang menyebut
  pihak nyata (`names_real_parties=true`) wajib
  `legal_review` berstatus approved dengan peninjau bernama
  sebelum preflight dan posting. Checker menandai antrean;
  keputusan hukum tetap manusia.
- **Paket lead magnet otomatis.** `tools/hotnews_leadmagnet.py`
  menghasilkan ledger satu halaman dan kerangka carousel dari
  brief yang lolos checker, dan menolak brief yang gagal.
  Aset gratis tidak lagi ditulis ulang manual sampai berbeda
  dari ledger film atau opininya.

## Pelajaran lapangan 2026-12-21 — host bicara, foto asli

Mode D gagal total bila host diam menunjuk papan sementara
suara melayang sebagai voiceover. Host opini wajib terlihat
berbicara ke kamera dengan gerakan mulut sinkron dan ekspresi
sesuai sikapnya. Lokasi dan bukti yang ditampilkan wajib foto
asli ber-kredit sumber (redaksi data pribadi), bukan keyframe
generate yang berpura-pura menjadi lokasi/bukti. Film tetap
digenerate AI, tetapi hasil tidak boleh terasa AI: ikuti
`realisme-sinematik`, keyframe selfie HP lolos mata pemilik
dulu, tanpa teks pada pakaian, tanpa papan raksasa, pilot
native dialog tersulit sebelum batch.
