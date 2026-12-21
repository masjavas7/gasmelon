---
name: "narasi-micro-drama"
description: "Mesin narasi micro-drama Indonesia sebelum prompt dibuat: kontrak seri dan core expectation, promise ledger, episode contract, kartu beat per klip 10 detik dengan value turn, matriks knowledge-belief, dramaturgi want/need arc subtext setup-payoff, voice bible dan line book register Indonesia, hook lab tiga formula dan rotasi end hook, estimasi durasi dialog, checker narasi (manual bertanda tangan + butir script), sumber kanonik aturan dialog/tempur, cold-viewer gate, visual storytelling dan diam yang sah, lokalisasi, loop retensi. Pakai untuk membuat, merevisi, atau menilai cerita, naskah, dialog, struktur episode/seri micro-drama dan drama pendek. Jangan pakai untuk menerjemahkan naskah jadi prompt pack/manifest (pakai kompilator-narasi-prompt), staging dan produksi episode (pakai micro-drama-sinematik), adegan berkelahi (pakai tempur-sinematik), atau menyalin cerita/dialog karya orang."
---

# NARASI MICRO-DRAMA — Mesin Cerita Sebelum Prompt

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

**Ruang lingkup:** skill ini adalah LAPISAN NARASI untuk dua format: serial PAHLAWAN (12 klip × 10 dtk, produksi `skills/serial-pahlawan/SKILL.md`) dan micro-drama umum non-Sang Pahlawan (baku 6 klip × 10 dtk vertikal, produksi `skills/micro-drama-sinematik/SKILL.md`). Format/rasio/durasi mengikuti skill produksi yang memanggil + brief tertulis pemilik, bukan skill ini. Skill ini adalah **sumber kanonik tunggal aturan dialog + tempur bercerita** (bagian DIALOG NYAMBUNG + TEMPUR BERCERITA di akhir); skill lain hanya merujuk ringkas.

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


Skill ini adalah lapisan narasi operasional di atas skill produksi genre dan sebelum
`skills/kompilator-narasi-prompt/SKILL.md`. Masalah yang ditutupnya: cerita yang hanya berupa formula
hook–tuduhan–rahasia–cliffhanger, dialog yang menjelaskan plot, janji yang lupa dibayar, tokoh
yang tiba-tiba tahu rahasia, dan dialog yang baru ketahuan tidak muat setelah prompt dibuat.
Aturan intinya lima: janji seri jelas, setiap janji tercatat dan dibayar, setiap klip mengubah
sesuatu, setiap tokoh hanya tahu dan berbicara sesuai state serta suaranya, dialog muat 10 detik
dan akhir episode memaksa lanjut.

Urutan kerja baku:

```text
konsep → kontrak seri → promise ledger → episode contract
→ kartu beat/klip → voice bible/line book → estimasi dialog
→ checker narasi → cold-viewer gate → bible visual
→ kompilator-narasi-prompt → generate → QC → ledger retensi
```

Prompt tidak boleh menanggung beban memperbaiki cerita yang belum selesai. Bila artefak narasi
belum lolos gerbang Bagian 11, jangan menulis prompt pack.

## Kontrak pemakaian

- **Pemicu:** membuat/merevisi/menilai cerita, konsep, bible dramatik, naskah, dialog, struktur
  episode, atau seri micro-drama/drama pendek; diagnosis episode yang terasa datar, berulang,
  atau cliffhanger-nya tidak bekerja.
- **Input wajib:** brief pemilik (tema/konsep atau izin menawarkan konsep), format dari skill
  produksi pemanggil (Sang Pahlawan 12×10; micro-drama umum 6×10), jumlah episode bila seri,
  genre/janji rasa, batas konten pemilik, dan untuk serial: master bible + state episode
  (canon state episode menang atas deskripsi umum skill mana pun; tokoh mati tidak dihidupkan
  tanpa peristiwa bible yang disetujui pemilik). Satuan generate baku klip **10 detik**;
  take/format lain hanya bila pemilik memilih eksplisit di brief.
- **Keluaran wajib:** kontrak seri, promise ledger, episode contract per episode, kartu beat per
  klip (termasuk field 5 pintu + tabel info per klip, Bagian 6), matriks knowledge–belief,
  voice bible + line book, hasil estimasi dialog, hook lab terpilih beserta alasan, laporan
  checker narasi, hasil cold-viewer gate, naskah dialog terkunci kata-per-kata yang siap
  diserahkan ke kompilator.
- **Larangan mutlak:** narator suara di Sang Pahlawan (0 baris) dan narator menjelaskan yang
  terlihat di genre mana pun (micro-drama umum non-Sang Pahlawan: maks 1 baris jembatan waktu;
  kartu teks misi/overlay bukan narator); eksposisi berkedok dialog ("Kau tahu
  kan, sejak ayah meninggal tiga tahun lalu..."); tokoh memakai pengetahuan yang belum ia
  peroleh; payoff sebelum setup; cliffhanger yang tidak terhubung ke reversal terakhir; menyalin
  cerita, tokoh, atau dialog karya orang; mengklaim hook/viral terbukti sebelum ada data retensi
  akun sendiri.
- **Gerbang lolos/gagal:** checker Bagian 10 dan cold-viewer Bagian 11 (definisi cold viewer
  di glosarium; simulasi penulis sendiri tidak sah). Satu kegagalan fatal checker atau cold
  viewer yang tidak bisa menyebut tujuan, pilihan, dan pertanyaan lanjut = naskah belum boleh
  masuk kompilator; perbaiki narasi, bukan tambal dengan prompt lebih detail.

## 1. Kontrak seri dan core expectation

Setiap seri wajib punya kontrak satu halaman sebelum episode 1 ditulis:

- **Logline:** siapa menginginkan apa, melawan apa, dengan harga apa. Satu kalimat, tanpa nama
  tempat yang tidak penting.
- **Core expectation:** satu kalimat janji yang membuat penonton kembali — jawaban, pembalasan,
  pengakuan, penyelamatan, atau pembuktian apa yang mereka tunggu. Bila tidak bisa ditulis satu
  kalimat, seri belum punya mesin; episode akan jadi rangkaian kejadian sedih/mengejutkan yang
  tidak menumpuk.
- **Pleasure point utama:** kepuasan berulang yang dijanjikan tiap loop (mis. orang yang
  diremehkan terbukti benar, rahasia terungkap selapis, keadilan kecil dibayar tunai).
- **Loop arc 3–7 episode:** satu rangkaian yang memberi kepuasan besar di ujungnya. Loop berbeda
  dari cliffhanger: cliffhanger membuka episode berikut, loop membuat penonton merasa rangkaian
  itu utuh. Keduanya wajib, tidak boleh dicampur.
- **Tema/controlling idea:** kalimat nilai yang diuji cerita (mis. "kejujuran orang kecil lebih
  mahal dari uang orang kaya"). Setiap episode menguji tema dari sisi berbeda, bukan
  mengulanginya sebagai ceramah.
- **Aturan dunia dan batas:** apa yang tidak boleh dilanggar (tokoh tidak bisa tiba-tiba kaya,
  rahasia tidak terungkap tanpa saksi, kekerasan tidak jadi payoff), register bahasa, batas
  konten pemilik.
- **Mesin seri (series engine):** sumber konflik yang bisa menghasilkan episode baru tanpa
  mengulang rahasia yang sama — relasi, pekerjaan, hutang, tempat, atau kewajiban yang terus
  memproduksi pilihan sulit.

Konsep dipilih bukan karena terdengar menarik, melainkan lolos tiga uji: hook-nya bisa
ditunjukkan dalam 2 detik pertama, konfliknya bisa dimainkan tanpa penjelasan, payoff-nya bisa
diproduksi dengan tokoh/lokasi yang ada. Tawarkan konsep dengan skor tiga uji itu bila pemilik
belum memilih.

## 2. Dramaturgi tokoh: want, need, arc, subtext

Ensemble adalah bagian kontrak seri, bukan hiasan produksi
(2026-12-19, arahan pemilik): selain maks 3 tokoh utama lapis A,
tiap episode wajib merancang 2-4 pendukung bernama lapis B dan
3-8 figuran hidup lapis C. Tiap pendukung lapis B ditulis fungsi
ceritanya (saksi, penolong, penghalang, pembawa info, cermin
moral), satu keputusan/reaksi yang mengubah adegan, maks 2 baris
dialog, dan lulus uji hapus. Penghinaan, taruhan, dan payoff
wajib disaksikan pendukung; minimal 2 beat reaksi pendukung per
episode masuk kartu beat. Batas generate diatur per klip (maks 2
wajah aktif berbicara, maks 4 wajah terbaca) di skill produksi,
bukan dengan mengosongkan dunia cerita. Detail staging, matriks
elemen, dan QC ensemble: `skills/micro-drama-sinematik/SKILL.md`
bagian ENSEMBLE HIDUP.

Tiap tokoh utama dan antagonis punya kartu dramatik, terpisah dari bible visual:

- **Want:** tujuan sadar yang dikejar tokoh (mendapat uang, diakui, membalas). **Need:**
  kebutuhan batin yang harus dipelajari agar berubah (percaya orang, berhenti membuktikan diri,
  berani menolak). Cerita bergerak karena want dan need bertabrakan; arc adalah jarak want–need
  yang menyempit atau tokoh gagal dan membayar harganya.
- **Luka dan cacat:** peristiwa lama yang membentuk strategi bertahan tokoh sekarang; cacat
  adalah strategi itu yang kini merugikannya. Luka tidak diceritakan lewat flashback eksposisi
  kecuali sebagai aksi/properti yang terlihat.
- **Pilihan aktif dan harga:** protagonis harus memilih, bukan hanya ditimpa kejadian. Setiap
  pilihan besar punya harga yang terlihat (kehilangan uang, muka, relasi, kesempatan).
- **Force of antagonism:** lawan bukan sekadar "tokoh lain marah". Tulis apa yang dipertahankan
  antagonis, mengapa ia merasa benar, dan mengapa ia tidak bisa mundur tanpa kehilangan sesuatu.
- **Relasi sebagai state:** hubungan antar-tokoh berubah per episode (percaya → ragu → berutang
  budi) dan perubahan itu dicatat di promise ledger, bukan diingat-ingat.
- **Subtext:** dialog adalah aksi, bukan laporan perasaan. Tiap baris penting punya tiga lapis:
  yang dikatakan (said), yang dimaksud tetapi tidak dikatakan (unsaid), yang tidak sanggup
  dikatakan tokoh (unsayable). Bila said = unsaid, baris itu eksposisi; tulis ulang sebagai
  tuduhan, penolakan, tawaran, ancaman halus, atau diam yang bermakna.
- **Callback jangkar:** kata, objek, atau kalimat khas dirancang plant → friction → callback
  dengan makna berubah. Properti yang hanya diulang demi kontinuitas visual kalah kuat dari
  properti yang maknanya berbalik.

## 3. Promise ledger dan setup–payoff

Setiap janji cerita dicatat sebagai baris ledger: rahasia, ancaman, objek bermakna, hutang,
janji tokoh, luka, kebohongan, pertanyaan terbuka. Field wajib per baris:

| Field | Isi |
|---|---|
| ID | P01, P02, ... stabil seumur seri |
| Janji | apa yang penonton tunggu dibayar |
| Ditanam | episode/klip saat setup muncul |
| Siapa tahu / curiga | rujuk matriks knowledge–belief |
| Batas bayar | episode terakhir boleh menggantung |
| Bentuk payoff | pengungkapan, pembalikan, pembayaran, penolakan |
| Status | terbuka / diperdalam / dibayar sebagian / dibayar penuh / dibatalkan dengan konsekuensi |

Aturan ledger:

- Pertanyaan yang dibuka di layar wajib masuk ledger pada episode yang sama; pertanyaan tanpa
  baris ledger adalah utang tak tercatat dan akan terlupa.
- Janji yang melewati batas bayar tanpa diperdalam adalah kegagalan checker. Memperdalam berarti
  menambah informasi, harga, atau kedekatan payoff — bukan mengulang misteri yang sama.
- Payoff tidak boleh muncul sebelum setup-nya; twist yang terasa ditempel hampir selalu setup
  yang tidak dicatat.
- Cliffhanger episode adalah janji baru atau janji lama yang diperdalam; ia wajib terhubung ke
  reversal terakhir episode, bukan kejadian acak di detik terakhir.
- Membatalkan janji boleh, asal dengan konsekuensi yang terlihat dan dicatat; membatalkan
  diam-diam adalah pengkhianatan penonton.

## 4. Matriks knowledge–belief

Tiga hal dipisah tegas untuk tiap rahasia penting:

1. **Kebenaran cerita** — fakta sebenarnya di dunia fiksi.
2. **Pengetahuan tokoh** — apa yang benar-benar ia ketahui.
3. **Keyakinan tokoh** — apa yang ia yakini/curigai, termasuk keyakinan yang salah.

Kosakata keyakinan tertutup per tokoh per rahasia: `tidak tahu`, `ragu`, `curiga`, `condong
percaya`, `yakin`, `terbukti salah`, `tahu pasti`. Matriks diperbarui per episode; perubahan
status hanya sah bila ada beat penyebabnya (melihat, mendengar, diberi tahu, menyimpulkan dari
bukti yang terlihat penonton).

Kegagalan klasik yang dicegah matriks ini: tokoh menuduh tanpa dasar yang pernah ia terima,
rahasia yang sudah terungkap diperlakukan belum tahu, CEO menyamar yang dikenali tanpa bukti,
salah paham yang bertahan padahal kedua pihak sudah memegang fakta yang sama. Dialog yang
memakai pengetahuan di luar status tokoh adalah kegagalan fatal checker.

## 5. Episode contract

Untuk tiap episode (micro-drama umum 6 klip × 10 dtk = 60 dtk; serial Sang Pahlawan 12 klip ×
10 dtk = 120 dtk film), tulis kontrak sebelum kartu beat:

- **Hook visual** (ancaman/konflik sudah terjadi pada frame pertama, pertanyaan terbaca ≤2 dtk)
  dan **hook verbal** (boleh menyusul detik 2–4, wajib lulus 5 pintu), keduanya dari hook lab
  Bagian 8. Angka resmi hook 2 dtk, bukan 3.
- **Konflik utama episode:** satu pertarungan want melawan hambatan; subkonflik hanya bila
  menekan konflik utama.
- **Eskalasi:** komplikasi progresif — tiap langkah menaikkan harga atau mempersempit pilihan,
  bukan mengulang tekanan yang sama lebih keras.
- **Reveal/reversal:** informasi atau pembalikan nilai yang mengubah arti beat sebelumnya.
- **Krisis sebagai dilema:** pilihan antara dua hal yang sama-sama berharga; klimaks adalah
  tindakan yang tidak bisa ditarik kembali, bukan sekadar teriakan paling keras.
- **End hook:** jenisnya dari rotasi Bagian 8, terhubung ke reversal terakhir.
- **Kewajiban waris:** janji yang diwariskan ke episode berikut dan janji lama yang
  dibayar/diperdalam episode ini, dirujuk dengan ID ledger.
- **Value turn episode:** nilai awal → nilai akhir (aman → terancam, diremehkan → diakui,
  berkuasa → berutang). Episode yang berakhir pada nilai yang sama dengan awalnya adalah episode
  pengisi.

## 6. Kartu beat per klip 10 detik

Satu klip = satu kartu. Field wajib:

- **State masuk / state keluar:** posisi, relasi, emosi, properti, pengetahuan sebelum dan
  sesudah klip (detail state fisik menjadi milik kompilator; di sini state dramatiknya).
- **Tujuan tokoh** di klip ini dan **hambatan** yang menghadang.
- **Aksi/dialog utama:** satu peristiwa utama; dialog terkunci kata-per-kata dengan pembicara
  berlabel.
- **Field wajib per klip (mesin + manusia):** `tempur_ya_tidak`, `info_baru`,
  `dialog[{teks, pembicara, sasaran, pemicu, perubahan, akibat, estimasi_dtk}]`, dan kalimat
  rantai "Karena [klip lalu], maka [klip ini], tetapi [hambatan baru]." Field kosong pada
  klip berdialog = baris belum terkunci.
- **Value turn klip:** minimal satu perubahan — kuasa, pengetahuan, relasi, status, keamanan,
  kepemilikan objek, pilihan yang tersedia, atau nilai emosi berbalik arah.
- **Estimasi durasi dialog** (Bagian 9) dan sisa ruang untuk entrance, reaksi, napas, pose
  akhir.
- **Risiko generate:** staging sulit, tiga wajah, properti berpindah, kontak fisik — ditandai
  sebelum kuota dipakai, dengan alternatif aman bila ada.
- **Vonis klip:** wajib / bisa digabung / bisa dibuang. Klip yang hanya mengantar tokoh
  berjalan, menjelaskan latar, atau mengulang emosi sebelumnya ditandai risiko retensi dan
  risiko biaya; gabung atau buang sebelum prompt ditulis.

Beat ditulis sebagai perubahan, bukan "adegan berikutnya". Urutan beat diuji kausalitasnya: tiap
beat terjadi *karena* beat sebelumnya atau *tetapi* melawan harapan beat sebelumnya; beat yang
hanya "lalu kemudian" adalah beat lemah.

## 7. Voice bible, line book, dan register Indonesia

Suara tokoh adalah identitas, bukan hiasan. Voice bible per tokoh:

- **Register dan sapaan:** Bu, Pak, Mbak, Mas, Dek, Nak, Bos, nama langsung — dan bagaimana
  sapaan berubah saat relasi berubah (sapaan yang mengeras/melunak adalah value turn yang
  terdengar).
- **Partikel lisan khas:** kok, sih, dong, ya, kan, lho, deh — dipakai konsisten per tokoh,
  bukan ditabur ke semua mulut.
- **Dunia bahasa tokoh:** kampung, kota, kantor, pasar, keluarga; usia, kelas sosial,
  pendidikan, relasi kuasa yang terdengar dari pilihan kata.
- **Panjang dan ritme kalimat khas:** tokoh yang bicara pendek terpotong melawan tokoh yang
  berputar sopan.
- **Strategi tokoh:** cara ia menghindar, berbohong, marah, meminta maaf, menawar, mengancam
  tanpa mengancam.
- **Kalimat jangkar dan kata terlarang:** frasa yang hanya milik tokoh ini; kata yang tidak
  pernah ia ucapkan.
- **Contoh benar dan contoh dilarang:** dua-tiga baris untuk masing-masing, agar worker lain
  tidak menebak.
- **Deskripsi suara untuk generator:** usia suara terbaca, tempo, aksen, ciri stabil — ditulis
  verbatim dan diserahkan ke kompilator sebagai voice passport.

**Line book:** semua baris dialog satu tokoh dalam episode dikumpulkan berurutan untuk diaudit
sekaligus. Bila baris-baris itu bisa ditukar antar-tokoh tanpa terasa salah, suara tokoh belum
terpisah; tulis ulang sampai pertukaran terasa janggal.

Lokalisasi yang wajib dijaga: bahasa sehari-hari melawan formal sesuai relasi, dialek/aksen
daerah dan code-switching yang disengaja bukan kebetulan, gelar dan status sosial dalam sapaan,
ejaan dialog yang mudah diucapkan generator (nama, angka, singkatan ditulis sebagaimana dibaca),
idiom dan humor lokal yang tidak diterjemahkan harfiah, dan subtitle yang setia pada audio
terucap untuk penonton beda daerah.

## 8. Hook lab dan rotasi end hook

Hook tidak ditulis satu versi. Untuk episode penting buat tiga opsi dari formula berbeda, lalu
pilih dengan alasan tertulis:

1. **Gambar mengejutkan + dialog bertentangan** — yang terlihat dan yang terdengar tidak cocok,
   penonton menunggu penjelasannya.
2. **Tuduhan/keputusan yang sudah terjadi** — episode dibuka di tengah akibat, bukan sebelum
   sebab.
3. **Objek bermakna + pertanyaan wajib jawab** — properti jangkar di frame pertama dengan
   pertanyaan yang hanya bisa dijawab dengan menonton.

Hook bekerja tiga lapis selaras: yang terlihat (frame pertama, terbaca ≤2 dtk), yang terdengar
(dialog hook detik 2–4, lulus 5 pintu; bukan dialog penjelasan pembuka), teks overlay/cover. Janji cover
harus dibayar detik pertama; hook yang hanya keras tanpa pertanyaan spesifik adalah noise.

Akhir episode dirotasi agar tidak monoton, pilih satu:

- **Cliffhanger peristiwa:** kejadian terpotong di titik akibat.
- **Gut punch emosional:** kebenaran perasaan yang mengubah arti episode.
- **Keputusan tak terbalikkan:** tokoh melakukan hal yang tidak bisa ditarik kembali.
- **Pertanyaan tertinggal:** misteri baru yang spesifik dan masuk promise ledger.

Rotasi dicatat per episode; tiga episode berturut-turut dengan jenis end hook yang sama adalah
kegagalan checker ringan yang harus dibenarkan tertulis atau diubah.

## 9. Estimasi durasi dialog

Dialog dianggarkan sejak naskah, bukan ditemukan terlalu panjang setelah prompt dibuat. Jalankan
estimator sebelum kartu beat dikunci:

```bash
python3 tools/estimate_speech.py  # path dari root repo --text "Kopinya belum saya bayar." --mode dialog
```

Estimator (`tools/estimate_speech.py` dari root repo) menghitung beban ucap berbasis suku kata,
jeda, jumlah pembicara, dan aksi bersamaan. Sampai kalibrasi pilot tercatat, anggaran aman
mengikat: baris pendek serial/tempur maks 14 suku kata, baris micro-drama non-tempur maks 18
suku kata, total ucap ≤6,5 dtk per klip 10 dtk (glosarium). Kalibrasi: transkrip pilot
(faster-whisper) dibandingkan estimasi per baris, selisihnya dicatat di manifest sebagai
kalibrasi episode berikut; tanpa catatan itu anggaran aman tetap berlaku. Aturan pakainya:

- Setiap baris dialog di kartu beat punya estimasi detik; total beban ucap + entrance + reaksi +
  pose akhir tidak boleh melebihi jendela 10 detik klip.
- Klip micro-drama non-tempur: tepat 2 baris 6–9 kata, kecuali klip reaksi tanpa dialog yang
  ditandai eksplisit di kartu beat. Klip serial/tempur: 1–2 baris pendek 2–8 kata di jeda
  napas antar-pertukaran, di luar kontak (koreografi milik `skills/tempur-sinematik/SKILL.md`).
- Bila estimasi meluber: pendekkan baris atau pindah beat, jangan mempercepat delivery dan
  jangan memadatkan reaksi.
- Kata Bahasa Indonesia bervariasi panjangnya; hitung suku kata, bukan hanya kata. Nama tokoh
  dan angka ditulis sebagaimana dibaca agar estimasi jujur.

## 10. Checker narasi (manual bertanda tangan + butir script)

Checker memeriksa hal mekanis, bukan menggantikan penilaian kreatif. Bentuknya daftar periksa
manual yang ditandatangani agent pemeriksa dengan rujukan klip/baris; kata "deterministik"
hanya untuk butir yang benar-benar diperiksa script yang disebut namanya (mis.
`tools/check_prompts.py`, `tools/estimate_speech.py`, dari root repo). Mengklaim checker lolos
dari penilaian umum tanpa daftar per butir dilarang. Dijalankan pada artefak narasi sebelum
kompilator; kegagalan fatal menghentikan alur:

- payoff muncul sebelum setup-nya ditanam;
- janji melewati batas bayar tanpa diperdalam;
- pertanyaan dibuka di layar tetapi tidak masuk promise ledger;
- tokoh memakai pengetahuan di luar status knowledge–belief-nya;
- episode tidak punya end hook, atau end hook tidak terhubung ke reversal terakhir;
- klip tidak punya value turn, atau vonisnya "bisa dibuang" tetapi tetap masuk daftar generate;
- dialog melebihi anggaran estimasi klipnya;
- pembicara tidak terdaftar di voice bible, atau barisnya lolos uji tukar line book;
- properti berubah state/pemegang tanpa beat penyebab;
- sapaan/register bertentangan dengan relasi saat itu tanpa beat perubahan relasi;
- tiga episode berturut-turut memakai jenis end hook yang sama tanpa pembenaran tertulis;
- baris dialog gagal salah satu dari 5 pintu (pemicu/sasaran/perubahan/akibat kosong di kartu
  beat), atau memakai frasa terlarang pemilik ("Antre. Satu-satu." dan variannya);
- rasio tempur bercerita episode 12 klip dilanggar (<8 klip tempur, <10 klip dialog, total
  baris di luar 12–16, >1 filler berturut-turut, klip tempur tanpa info baru);
- tabel info per klip kosong pada info baru atau akibat.

Hasil checker berupa daftar lolos/gagal per butir dengan rujukan ID ledger/klip/baris, bukan
vonis umum "sudah bagus".

## 11. Cold-viewer gate dan visual storytelling

Sebelum naskah dikunci, satu putaran cold viewer: agent/worker yang TIDAK menulis naskah,
hanya menerima kartu beat + dialog (tanpa bible), lalu wajib bisa menjawab. Simulasi oleh
penulis sendiri TIDAK sah sebagai gerbang. Lolos = menjawab benar pertanyaan di bawah ini,
dan untuk episode serial/tempur juga 4 pertanyaan uji penonton awam sesudah klip 3/6/9/12
(siapa mau apa, kenapa bertarung, apa taruhannya, apa yang berubah):

- Siapa menginginkan apa, dan apa yang menghalanginya?
- Apa yang berubah di tiap klip, dan apa nilai akhir episode?
- Apa yang belum diketahui penonton, dan pertanyaan apa yang benar-benar ingin mereka jawab?
- Mengapa harus lanjut ke episode berikutnya?
- Dialog mana yang terdengar seperti eksposisi atau narator?

Keluaran gate adalah daftar kebingungan, titik bosan, dan pertanyaan penonton — bukan pujian.
Kebingungan tentang tujuan atau perubahan adalah kegagalan fatal; kebingungan tentang rahasia
yang memang dijanjikan adalah bahan bakar, asal tercatat di ledger.

**Visual storytelling dan diam yang sah.** Makna boleh dibawa aksi, properti, reaksi, dan diam:
melihat dompet lalu tidak menyentuhnya, memilih tidak menjawab, sapaan yang berubah. Beat diam
sah bila ia mengubah pengetahuan, relasi, atau keputusan dan punya jangkar fisik terlihat
(napas, tangan berhenti, objek diletakkan kembali). Diam tanpa perubahan adalah ruang kosong;
dialog yang mengisi semua detik karena takut sunyi adalah eksposisi. Aturan anti-sunyi produksi
tidak melarang jeda dramatik yang dirancang; ia melarang kekosongan yang tidak disengaja.

## 12. Loop retensi dan pembelajaran

"Hook kuat" dan "cliffhanger jelas" adalah vonis internal sampai ada data. Setiap episode terbit
dicatat di ledger retensi: retensi detik awal, average watch time, completion rate, komentar
tebakan, share/save/follow, dibandingkan dengan median akun sendiri — bukan skor viral generik
dan bukan klaim repo packaging. Diagnosis drop-off menunjuk timestamp dan beat yang lemah, lalu
menjadi masukan kontrak seri dan hook lab episode berikutnya: formula hook mana yang benar-benar
menahan, jenis end hook mana yang menghasilkan komentar tebakan, dialog mana yang diulang
penonton. Bible format seri diperbarui dari data itu; tanpa loop ini sistem hanya belajar dari
kegagalan generator, bukan dari penonton.

## 13. Routing dan serah terima

- Cerita, struktur, dialog, seri → skill ini (sumber kanonik dialog/tempur).
- Naskah terkunci → manifest, storyboard, shot list, prompt pack, repair prompt →
  `skills/kompilator-narasi-prompt/SKILL.md`.
- Staging, bible visual, produksi, QC episode → `skills/micro-drama-sinematik/SKILL.md` untuk
  micro-drama umum, `skills/serial-pahlawan/SKILL.md` untuk Sang Pahlawan (standar umum untuk jalur lain).
- Adegan berkelahi di dalam cerita → kartu beat tetap di sini (siapa unggul, harga kemenangan,
  value turn), koreografi dan prompt kontak → `skills/tempur-sinematik/SKILL.md`.
- Audio narasi/TTS dan gerbang level → `skills/gerbang-audio-narasi/SKILL.md`; voice bible di sini adalah sumber
  identitas suaranya.

Serah terima ke kompilator berupa paket utuh: kontrak seri, ledger, episode contract, kartu beat
dengan dialog terkunci dan estimasi, matriks knowledge–belief, voice bible/line book, hook
terpilih. Kompilator tidak boleh mengubah dialog, urutan beat, atau status pengetahuan;
perubahan narasi kembali ke skill ini dan menaikkan versi artefak.

## 14. Sumber pola dan kehati-hatian lisensi

Pola mekanik skill ini ditulis ulang dengan kata sendiri dari riset repo publik 2026-12-17;
tidak ada teks, template, atau kode repo asing yang disalin, dan tidak ada script asing yang
dijalankan:

- `bangtutorial/bang-film` (MIT terlihat) — konteks microdrama Indonesia, tiga hook berbeda
  formula, dialog bertiming, shot berisiko ditandai sebelum generate, checker/repair loop.
- `danjdewhurst/story-skills` (MIT) — promise/payoff registry, open questions, checker
  checker narasi (pola daftar periksa per butir).
- `jtydhr88/screenwriting-skills` (MIT) — dialog sebagai aksi, said/unsaid/unsayable, value
  turn, series engine.
- Mirror `zsy2099/shuohao-skills` (Apache-2.0 terlihat) — estimasi durasi dari kecepatan baca,
  line book, cold-open gate.
- `zenstory-ai/drama-skills` (MIT menurut dokumentasi repo) — traceability lintas dokumen,
  review yang tidak mengedit sumber.
- AI Micro Drama Writer dan Vertical Drama Intelligence — lisensi belum terverifikasi; hanya
  mekanik umum core expectation, loop arc, knowledge–belief, dan story obligations yang diambil
  sebagai pola, tanpa menyalin teks/tabel/kode.
- Klaim viral/retensi repo packaging belum terverifikasi independen dan bias pasar paywall luar;
  formula diterjemahkan ke TikTok Indonesia, episode 60–120 detik, klip 10 detik, mode
  dialog menurut contract/dialog-mode.md, lalu diuji data akun sendiri.

Bila teks atau kode berlisensi MIT/Apache suatu saat benar-benar dipakai, atribusi dan
pemberitahuan lisensi wajib dipertahankan. Pendekatan baku kita tetap: ambil polanya, tulis
modul sendiri.

## LAMPIRAN PELAJARAN EP.2 — ANTI-PENGULANGAN (2026-12-17, presedensi terendah; contoh serial Sang Pahlawan)
1. Hook detik pertama: episode dibuka dampak/pertanyaan visual
   besar, bukan tokoh diam atau keroyokan yang baru panas di
   detik ke-4 (C02 tiga detik pertama indeks gerak 7,0).
2. Dialog tidak menutup klip aksi dalam keadaan diam; dialog di
   jeda napas antar-pertukaran (bukan saat kontak), serangan
   berikutnya masuk sesudah baris selesai (ekor dialog C01/C09
   jatuh ke ~9,2). [DIGANTI: redaksi lama "dialog di tengah
   gerak" dicabut agar tidak dibaca dialog saat kontak.]
3. Denouement maks 2 klip tenang berturut-turut lalu
   cliffhanger; tiga klip tenang (C10-C12) menguras retensi.
4. Setup cliffhanger wajib visual skala besar yang terbaca
   sekali lihat (bayangan berdiri C10 lolos; bayangan
   tertinggal setengah detik C11 gagal).
5. Tokoh yang sudah debut wajib dibayar di episode berikutnya
   (Penjaga Tua); jangan debut tanpa janji pembayaran.
6. Tiap klip maks 3 petarung terbaca; narasi keroyokan ditulis
   bergantian masuk frame, bukan semua tokoh sekaligus.

## LAMPIRAN DAYA TARIK PENONTON (2026-12-17, presedensi terendah)
- 2 detik pertama [DIGANTI: 3 detik dicabut, angka resmi 2]: dampak + pertanyaan visual (siapa bayangan
  itu, senjata baru apa) sebelum penjelasan apa pun.
- Tiap 10 detik satu janji baru dibuka atau dibayar; tidak ada
  klip yang hanya mengulang keadaan klip sebelumnya.
- Judul episode = pertanyaan/ancaman, bukan label; caption
  dibuka hook perbandingan besar lalu pertanyaan biner.
- Cliffhanger visual besar + satu kalimat bisikan, cut hitam
  maks 0,5 detik, janji dibayar episode berikutnya.
- Rotasi medan, senjata, dan pasangan bertarung tiap episode
  agar tidak bosan; ikon balai desa selalu hadir sebagai jangkar.

## GEOGRAFI CERITA (2026-12-18; ruang lingkup: serial Sang Pahlawan)
Naskah serial Sang Pahlawan ditulis sebagai perjalanan melewati min 3
zona (definisi zona: `skills/serial-pahlawan/SKILL.md`), maks 4
klip berturut-turut satu zona, beat lebar masuk zona wajib;
bukan satu arena 12 klip. Micro-drama umum sebaliknya: 1 lokasi
utama, tanpa establishing pembuka. Tiap zona mengubah
mekanik aksi, cahaya, dan taruhan; transisi antar zona
adalah beat cerita. Satu klip = satu bukti dramatis;
intensitas bernapas, jeda tetap bergerak. Detail gerbang
variasi shot/lokasi: `skills/sutradara-film/SKILL.md`.

## LAMPIRAN PELAJARAN EP.4-5 — HOOK, MENGGANTUNG, KSATRIA, MUSUH BENGIS (2026-12-18, presedensi terendah)
Arahan pemilik berlaku untuk semua naskah micro-drama serial:
- Hook di depan: detik 0-2 ancaman sudah terjadi, bukan akan
  terjadi; penonton bertanya kenapa, bukan menunggu mulai.
- Menggantung di belakang: potong sebelum jawaban, pilihan
  biner komentar; episode selesai rapi tanpa utang = cacat.
- Hero kalah wajib melawan sengit dan tetap ksatria: dua
  serangan kena, satu nyaris menang, musuh membayar harga,
  kalah karena pilihan melindungi, bukan tak berdaya/memelas.
- Musuh kejam melakukan kekejaman di layar: pilihan mustahil,
  sekutu dipaksa menyakiti sahabat, yang mati pun diganggu.
- Cerita urut sebab-akibat; lokasi mengikuti kejadian; tokoh
  25–45% tinggi frame di beat wide/tempur medan luas (apa pun
  rasionya) agar terasa layar lebar.

## DIALOG NYAMBUNG — UJI 5 PINTU (2026-12-18, arahan pemilik) — SUMBER KANONIK

Bagian ini dan TEMPUR BERCERITA di bawah adalah satu-satunya
sumber kanonik aturan dialog/tempur untuk serial Sang Pahlawan,
micro-drama, dan tempur. Skill lain hanya memuat ringkasan +
rujukan ke sini; amendemen dilakukan di sini, lalu ringkasan
diselaraskan, dan aturan lama ditandai [DIGANTI: ...] atau
dihapus. Deadpan = delivery tenang, volume stabil, tidak
berteriak; bukan izin baris pendek generik. Baris pendek =
2–8 kata, ≤14 suku kata, estimasi ≤2,0 dtk (glosarium; ambang checker baris tempur).

Latar: dialog "Antre. Satu-satu." di Ep.5 dinilai pemilik sering
tidak nyambung cerita karena diulang sebagai template deadpan
warisan tanpa sebab-akibat. Aturan ini berlaku semua episode
berikutnya, semua genre serial/micro-drama/tempur.

Setiap baris dialog terkunci wajib lulus LIMA pintu, ditulis di
kartu beat/manifest sebelum generate:
(a) **Pemicu terlihat** di adegan yang sama sebelum baris
    diucapkan (serangan, pengakuan, benda, keputusan lawan).
(b) **Sasaran hadir**: lawan bicara/sasaran ada di frame atau
    eyeline jelas ke arahnya; bukan bicara ke kamera/kosong.
(c) **Mengubah keadaan**: keputusan, info, harga, atau relasi
    berubah karena baris itu. Uji hapus: baris dihapus = cerita
    berubah. Tidak berubah = baris hiasan, hapus.
(d) **Hanya tokoh itu, hanya momen itu**: baris menyebut nama,
    harga, misi, atau relasi spesifik adegan ini; baris yang bisa
    dipindah ke episode/klip lain tanpa terasa salah = template,
    tulis ulang.
(e) **Akibat terlihat** sesudahnya di klip sama/berikutnya:
    reaksi, keputusan, serangan, atau pengorbanan yang disebabkan
    baris itu.
Gagal satu pintu = tulis ulang atau hapus. Diam, napas, dan aksi
lebih baik daripada one-liner yang tidak nyambung.

**Larangan eksplisit pemilik:** "Antre. Satu-satu." dan variannya
("Antre dulu.", "Satu-satu saja.") DILARANG di episode selanjutnya.
One-liner deadpan generik lain ("Sudah? Berikutnya.", "Siapa lagi?")
default dilarang; pengecualian hanya bila antrean musuh BENAR-BENAR
terlihat menyerang bergantian dan hero terlihat mengaturnya, dan
tetap wajib lulus 5 pintu tertulis. Ksatria dibuktikan postur,
keputusan, dan harga yang dibayar — bukan slogan.

Contoh dialog ksatria yang BENAR (terikat adegan, bukan template):
- Ke sahabat yang dirasuki, sambil menahan tangannya:
  "Siluet. Pulang." (nama + relasi + misi di satu baris)
- Ke penagih yang menstempel warga: "Tagih aku. Lepaskan mereka."
  (tawaran harga diri menggantikan warga, akibat: penagih memilih)
- Ke sekutu yang mau berkorban: "Detikmu bukan untukku, Ki."
  (menolak pengorbanan spesifik yang sedang ditawarkan)
Contoh DILARANG: baris gagah tanpa pemicu/sasaran/akibat, dialog
mengisi sunyi, eksposisi berkedok perintah, slogan warisan diulang
karena pernah terdengar keren di episode lama.

### Penerapan di kartu beat & line book
- Kartu beat tiap klip berdialog wajib field: pemicu, sasaran,
  perubahan keadaan, akibat (skema lengkap Bagian 6). Kosong
  satu = baris belum terkunci.
- Subtitle semua baris terucap di semua versi distribusi,
  kalimat utuh mengikuti audio; zona aman 72–88% tinggi frame,
  margin ≥6% lebar, maks 2 baris/cue, cue ≥1 dtk, cakupan token
  ≥95%, offset median ≤0,35 dtk. "Dialog kunci" bukan kategori
  subtitle; baris yang lulus 5 pintu adalah baris kunci.
- Audit line book ditambah uji pindah-episode: baris yang bisa
  dipindah klip/episode lain tanpa salah = template, tulis ulang
  dengan nama/harga/misi spesifik atau hapus.
- Eksposisi misi ditulis sebagai kartu/subtitle/dialog
  sebab-akibat sejak naskah; jangan berharap gambar menjelaskan
  aturan hitung. Meter = overlay deterministik, bukan glif AI.

## TEMPUR BERCERITA — RASIO AKSI/DIALOG & TABEL INFO (2026-12-18)

Pemilik: penonton bingung isi cerita membuat episode tidak
menarik; pertempuran harus banyak tetapi diimbangi dialog agar
alur dipahami. Ini mengubah anggaran dialog naskah serial aksi:
dialog bukan hiasan langka, melainkan pembawa narasi utama
bersama aksi. Uji DIALOG NYAMBUNG 5 pintu tetap berlaku penuh.

### Rasio baku episode 12 klip (serial Sang Pahlawan / episode tempur 12 klip)
- >=8 klip pertempuran/kontak nyata; >=10 klip berdialog nyambung
  1–2 baris pendek (2–8 kata) per klip; total 12–16 baris; maks
  2 klip tanpa dialog dan hanya bila sebab-akibat visualnya tak
  ambigu. Episode tempur bukan 12 klip memakai proporsi sama
  dibulatkan ke atas (>=2/3 klip kontak, >=5/6 klip dialog,
  1–2 baris/klip) kecuali pemilik menetapkan lain tertulis.
  Micro-drama non-tempur tidak memakai rasio ini: tepat 2 baris
  6–9 kata/klip (pengecualian klip reaksi ditandai di kartu beat).
- Klip tempur tanpa satu info cerita baru = filler, maks 1
  berturut-turut. Info baru: keinginan, aturan, harga,
  pengkhianatan, kelemahan, perubahan relasi.
- Pola klip: serangan -> jeda napas dialog sebab -> balasan
  yang membuktikan/membantah dialog -> akibat/harga.
- [DIGANTI: aturan lama klip aksi maks satu baris/turn dicabut]
  diganti 1–2 baris di jeda napas antar-pertukaran; estimasi
  tuturan tetap wajib muat (total ucap ≤6,5 dtk/klip).

### Tabel info per klip (wajib di kartu beat)
Kolom: klip | tempur? | info baru masuk | dialog/visual
pembawa | akibat yang berubah. Baris kosong di info atau akibat
= klip belum layak generate. Sesudah klip 3/6/9/12 lakukan uji
penonton awam: siapa mau apa, kenapa bertarung, apa taruhannya,
apa yang berubah. Cold-viewer gate gagal bila satu jawaban hanya
bisa dijawab dari bible, bukan dari filmnya.
Nama + peran tokoh disebut saat pertama tampil episode itu oleh
tokoh berkepentingan di dalam konflik. Aturan diulang bervariasi:
dialog saat dipakai menang, visual/overlay/subtitle, lalu akibat
yang membuktikan. Eksposisi bukan ceramah: yang menjelaskan
adalah tokoh yang diuntungkan/dirugikan aturan itu; bila tak ada,
kartu misi singkat lebih jujur daripada dialog palsu.
Dialog adalah senjata: musuh membocorkan aturan karena
sombong/menagih, sekutu memperingatkan kelemahan, hero menyebut
nama/harga/misi untuk mengubah pilihan lawan.

Contoh pembawa info (pola Ep.5, bukan mengubah naskahnya):
C03 Nyai: "Semua yang bernapas punya detik, Javas" (aturan
tagihan); C05 Goro: "Tanduknya retak, Mas. Pukul titik yang
sama!" (kelemahan); C08 Nyai: "Tanpa bracer, detikmu bocor
paling deras" (rem + harga); C10 Siluet asli: "Mas... ini
tanganku, bukan tangannya" (relasi/perlawanan dari dalam).

## LINT RISIKO KATA DIALOG — PELAJARAN EP.7 (2026-12-18, P1)

Bukti Ep.7: "lampion" terdengar ambigu (probabilitas kata ASR
0,08), "selendangku" dan "dentangkan" terpecah oleh ASR, kata
ekstra "Sekarang" muncul, dan dua baris terlambat ±1,1–1,5 detik.
Sumber kanonik dialog tetap bagian uji 5 pintu di atas; lint ini
adalah saringan tambahan sebelum line book dikunci.

- **Kata kunci dialog hook/klimax** dilarang berupa kata langka
  atau berimbuhan panjang (>3 suku kata) bila ada sinonim
  frekuensi tinggi yang maknanya sama di adegan itu
  (mis. "lampion" → "lampu", "selendangku" → "selendang ini").
  Kata langka yang memang nama/istilah canon boleh dipertahankan
  hanya bila diuji di pilot dan lolos transkrip.
- Dialog di atas jeritan/kerumunan wajib **jendela jeritan
  diturunkan** yang tertulis di prompt/beat (mis. "screams drop,
  clear close dialogue") selama baris diucapkan; tanpa jendela
  itu baris dipindah ke beat yang lebih sunyi.
- **Dialog dilarang di beat gigitan dan beat kontak penentu**;
  baris hanya di jeda napas sebelum/sesudahnya (konsisten
  `tempur-sinematik` Tata Bahasa Gigitan dan uji 5 pintu).
- Transkrip ambigu (kata kunci probabilitas rendah, kata
  terpecah, kata ekstra) tidak pernah auto-lolos: statusnya
  AMBIGU dan masuk **antrean vonis telinga pemilik**, dikumpulkan
  dan diajukan **satu kali per batch** (bukan satu-satu menghalangi
  lane lain), lalu keputusan pemilik dicatat di laporan produksi
  dan subtitle mengikuti audio terucap.

## MESIN KEJELASAN NARASI — ANTI-LORE-OVERLOAD (2026-12-19)

Agar cerita tidak terasa berbelit-belit atau hanya dipahami pembaca bible (pelajaran Episode 7), setiap naskah episode/film wajib lolos empat prinsip kejelasan layar lebar sebelum masuk `kompilator-narasi-prompt`:

1. **Aturan 1-2-1 per Episode/Film Pendek:**
   - **1 Pertanyaan Dramatis Utama** (contoh: *"Mampukah Sang Pahlawan menyelamatkan Nara sebelum dentang ketiga?"*).
   - **2 Kekuatan Berlawanan** yang jelas di frame (Hero + sekutu vs Antagonis + ancaman).
   - **1 Aturan Dunia Visual Sederhana:** jika sebuah aturan butuh lebih dari satu kalimat untuk dipahami penonton awam, pangkas atau tunjukkan langsung lewat akibat visual, bukan dialog penjelasan.
2. **Rantai Sebab-Akibat *"Oleh Karena Itu / Tetapi"*** (`causal_link`):
   - Dilarang menyusun adegan dengan pola *"lalu / kemudian"* tanpa konsekuensi.
   - Setiap kartu beat/klip wajib menulis hubungan kausal dari klip sebelumnya: `[Keadaan klip N-1] → OLEH KARENA ITU [pilihan/aksi klip N] → TETAPI [rintangan/harga baru]`.
3. **Silent Movie Test (Show-Don't-Tell):**
   - Sebelum dialog dikunci, uji seluruh beat tanpa suara: penonton awam wajib tetap memahami siapa mengejar apa, siapa menghalangi, dan apa yang dipertaruhkan hanya dari aksi, ekspresi, dan properti.
4. **Jangkar Emosi Manusia sebelum Lore:**
   - Taruhan personal yang langsung dimengerti semua penonton (melindungi sahabat/keluarga, menepati janji, memilih siapa yang diselamatkan) wajib muncul lebih dulu di 20% awal sebelum mekanik kekuatan atau aturan dunia diperkenalkan.
5. **Kerangka SCENE per Adegan Drama:**
   - Setiap adegan/klip drama wajib memetakan 5 unsur ringkas: **S**pacing (jarak fisik & posisi tokoh), **C**haracter (keinginan tokoh saat itu), **E**motion (pergeseran emosi *awal → akhir*), **N**arrative (info baru yang mengubah pilihan), dan **E**xit (kait keluar yang memaksa klip berikutnya terjadi).



## LOGLINE VIRAL DAN RETENSI PENONTON (2026-12-20)

- **Logline satu napas:** tokoh yang dikenali, benda atau janji
  aneh yang hidup, ancaman yang datang hari ini, pilihan mustahil,
  dan harga bila gagal. Penonton baru harus paham taruhan tanpa
  menonton episode sebelumnya.
- **Premis musim satu kalimat:** aturan dunia yang bisa diulang
  penonton, misalnya setiap fajar satu makhluk pulang menagih dan
  pahlawan harus memilih siapa yang dibayar. Premis adalah mesin
  episode, bukan ringkasan plot.
- **Hook 0 sampai 2 detik:** gambar paling aneh atau berbahaya
  lebih dulu, pertanyaan terbaca, lalu konteks. Jangan membuka
  dengan penjelasan, pemandangan kosong, atau tokoh berjalan.
- **Tangga pertanyaan:** pertanyaan episode dijawab sebagian di
  tengah, dibayar di klimaks, dan diganti pertanyaan lebih besar
  di cliffhanger. Janji penonton lama dibayar sebelum janji baru
  ditanam, supaya penonton merasa diikuti, bukan ditipu.
- **Satu info baru per klip:** tiap klip mengubah satu hal yang
  penonton ketahui. Dialog panggil-jawab menyebut tujuan, bahaya,
  atau harga dengan kata sederhana. Nama dan benda penting
  diulang visual, bukan dijelaskan panjang.
- **Taruhan personal dan rumah:** kemenangan selalu terikat orang
  atau rumah yang dikenali penonton, bukan sekadar mengalahkan
  monster. Musuh mengancam yang lemah dan penolong lebih dulu.
- **Cliffhanger pilihan biner:** akhir episode memotong pada
  pertanyaan spesifik yang bisa dijawab penonton di komentar,
  misalnya PENJAGA atau PENAGIH. Pertanyaan itu wajib dibayar atau
  diperdalam pembuka episode berikut.
- **Paket viral jujur:** thumbnail tiga kata dari konflik nyata,
  judul menjanjikan kejadian yang benar-benar terbaca, caption
  membuka pertanyaan biner yang sama dengan cliffhanger. Klaim
  judul mengikuti skala kehancuran dan korban yang terbaca.
- **Uji penonton awam:** sesudah klip 3, 6, 9, dan 12 penonton
  baru bisa menyebut siapa menginginkan apa, siapa menghalangi,
  dan apa harga kegagalannya. Bila tidak, naskah diperbaiki.

## DIALOG HIDUP (koreksi evaluasi 2026-12-20)

Dialog yang benar belum tentu hidup. Dua belas baris slogan
satu arah menyampaikan plot tetapi tidak menghidupkan relasi.
Episode >=6 klip wajib: (1) minimal satu pertukaran
tanya-jawab dua pembicara yang mengubah keputusan, bukan dua
slogan berurutan; (2) minimal satu baris biasa/manusiawi
sebelum baris besar — kontras yang membuat baris besar
meledak; (3) baris kunci ber-subteks: yang dikatakan tidak
sama persis dengan yang dimaksud. Delivery dibedakan per
tokoh di voice bible; register deklarasi seragam untuk semua
tokoh adalah cacat naskah. Ditegakkan `dialogue_alive_gate`.

## Anggaran timing dialog 10 detik (2026-12-20)

Bukti pilot folklore Omni Flash: 3 baris pendek (19 kata, 40 suku
kata) tersampaikan utuh dalam 10,03 dtk. Aturan baris dialog
bukan angka kaku: 3 baris ≤8 kata/baris sah bila estimator
kompilator + 0,3 dtk reaksi muat jendela berurutan sesudah hook
aksi, tidak menimpa kontak, face-to-face menghadap lawan bicara
dengan eyeline ke target, non-pembicara mulut tertutup bereaksi.
Mode dialog (native|voiceover|hybrid) ditentukan
[contract/dialog-mode.md](../../contract/dialog-mode.md) — skill ini
menulis line book untuk mode apa pun dan tidak mengasumsikan native;
fotorealistik default aman voiceover kecuali pilot dialog tersulit
lulus transkrip kata-per-kata. Suara ganda dilarang.
Detail angka dan rate terkalibrasi (teriak 6,2; tegas 6,4;
emosional 5,9 suku kata/detik) milik `kompilator-narasi-prompt`
Bagian 4 — skill ini tidak menyalin angka berbeda. Micro-drama
tetap baku 2 baris/klip kecuali adegan dialog 3 baris pendek
yang lolos anggaran timing checker.