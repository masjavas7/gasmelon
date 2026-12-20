---
name: "superhero-sinematik"
description: "Genre pack tipis film pendek superhero orisinal: orang biasa melawan supervillain orisinal di kota hancur pasca-perang, duel jarak dekat, petir energi dan ledakan terukur, power system berbatas tertulis, destruction dan casualty ledger, taruhan emosional keberanian orang biasa. Pakai untuk membuat, merevisi, atau menilai episode superhero, duel manusia super, atau klimaks kota hancur. Jangan pakai untuk karakter berlisensi seperti Doctor Doom atau tokoh Marvel/DC mana pun, tempur bela diri tanpa kuasa super (pakai tempur-sinematik), gerak sama persis dari driving video (pakai motion-control-referensi), atau menyalin kostum, logo, dialog, dan adegan film superhero orang."
---

# SUPERHERO SINEMATIK — Orang Biasa Melawan Supervillain Orisinal

Genre pack ini tipis dengan sengaja: ia hanya memegang mesin inti superhero — janji
penonton, kontras kuasa, batas kuasa, identitas terkunci, kota hancur yang
konsisten, VFX berakibat, dan klimaks keberanian. Koreografi tempur umum milik
[tempur-sinematik](../tempur-sinematik/SKILL.md), canon dan sheet milik
[bible-master](../bible-master/SKILL.md), cerita milik
[narasi-micro-drama](../narasi-micro-drama/SKILL.md), shot milik
[sutradara-film](../sutradara-film/SKILL.md), manifest dan prompt render milik
[kompilator-narasi-prompt](../kompilator-narasi-prompt/SKILL.md), standar umum milik
[standar-produksi-video](../standar-produksi-video/SKILL.md), dan finishing milik
[finishing-film](../finishing-film/SKILL.md). Premis pack ini orang
biasa, jadi mode fotorealistiknya mengadopsi
[realisme-sinematik](../realisme-sinematik/SKILL.md) sebagai aturan
realisme utuh yang **wajib dirujuk dan dijalankan**: keyframe lolos
mata pemilik sebelum video, larangan text-to-video klip tokoh, dialog
voiceover finishing, negative anti-CGI verbatim, QC terlihat-AI
delapan aspek. Satu aturan hanya ditulis utuh di satu
skill; pack ini merujuk, bukan menyalin.

Jiwa pack ini rumah produksi yang sangat profesional: setiap fase sistematik, setiap
klaim berbukti frame, setiap kuasa berbatas, setiap kerusakan berakibat. Di atasnya
bekerja [Attention War L0](../../contract/attention-war.md): produksi melayani
strategi perhatian, bukan sebaliknya. Spektakel tanpa janji yang dibayar adalah
kebisingan; keberanian orang biasa yang terbaca adalah produknya.

## Kontrak pemakaian

**Presedensi global (identik di semua skill, sumber [AGENTS.md](../../AGENTS.md)):**
(1) keselamatan dan izin pemilik pada tugas ini; (2) Attention War L0 untuk strategi
perhatian; (3) `AGENTS.md` untuk routing, kuota, dan gerbang; (4) skill
genre/episode spesifik ini, dengan master bible proyek sebagai sumber fakta canon;
(5) `standar-produksi-video` sebagai standar umum; (6) contoh dan lampiran
bertanggal. Aturan baru menandai `[DIGANTI: ...]` atau menghapus aturan lama, bukan
menumpuk. Dua aturan setingkat bertentangan: berhenti, laporkan ke pemilik.

- **Scope:** duel superhero orisinal jarak dekat di kota hancur: kontras kuasa,
  power system, kostum/identitas, set pasca-perang, VFX petir/ledakan, ledger
  kerusakan dan korban, eskalasi, dan klimaks emosional. Di luar scope: asal-usul
  panjang, tim superhero besar, perang antar-armada, dan kota yang pulih seketika di
  akhir episode.
- **Pemicu:** superhero, supervillain, manusia super, duel kuasa, petir energi,
  ledakan kota, orang biasa melawan yang jauh lebih kuat.
- **Input wajib:** brief Attention War fase 0, master bible dengan sheet hero,
  villain, dan set kota, power system tertulis kedua pihak beserta batasnya, taruhan
  emosional satu kalimat, dan status hak semua tokoh. Input belum ada = kerjakan
  fase pemiliknya dulu, jangan melompat ke prompt.
- **Satuan generate dan kuota:** klip 10 detik; kuota maks 6 klip video sukses per
  instruksi pemilik yang mengizinkan generate, pilot dan retake sukses terhitung,
  still tidak. Rantai klip dependen tidak diparalelkan; klip berikut menunggu
  induknya lolos QC dan state nyatanya terkunci.
- **Berhenti 403/kuota:** generator menolak karena 403, kuota, atau wilayah =
  berhenti pada giliran yang sama, jangan mengulang permintaan yang sama, laporkan
  error persis dan pilihan nyata.
- **Keluaran wajib:** bible adegan superhero (kontras kuasa, power system, kostum
  terkunci, denah set, ledger awal), manifest lolos checker dengan prompt hasil
  render per klip, pilot klip risiko terbesar, QC frame Bagian 11, final terakit
  bila episode, dan laporan format `AGENTS.md`. Pilot gagal sistemik = batch
  berhenti sampai manifest atau prompt diperbaiki di hulunya.
- **Larangan mutlak:** Doctor Doom, tokoh Marvel, DC, atau karakter berlisensi mana
  pun beserta kostum, logo, nama jurus, dan dialog khasnya; teks/logo/
  tulisan apa pun pada pakaian hero maupun villain (teks generate
  gibberish membocorkan asal AI, `realisme-sinematik` Bagian 2);
  villain tanpa aset/sheet sendiri yang dikarang generator menjadi
  robot/zirah CGI generik; menang karena plot armor
  atau kuasa baru yang muncul di klimaks; gore dan penderitaan korban sebagai
  payoff; kota dan korban yang reset seolah tak terjadi apa-apa; klaim setara film
  blockbuster sebelum pemilik menilai pilot; substitusi slideshow untuk klip
  generate.
- **Gerbang lolos/gagal:** QC Bagian 11 plus ambang `AGENTS.md`. Gagal = satu cacat
  fatal saja: identitas atau kostum berubah, kuasa melanggar batas tertulis, ledger
  kerusakan/korban putus, kontak tanpa reaksi, atau emosi keberanian tidak terbaca.
  Lolos = nol fatal; lolos dengan peringatan = nol fatal plus cacat mayor tertulis
  satu per satu. Vonis akhir hanya pemilik.

## 1. Janji penonton dan Attention War

Janji genre ini satu kalimat yang bisa dibayar dalam 27–45 detik: orang yang
jelas-jelas kalah kuasa memilih tetap berdiri di antara supervillain dan orang yang
ia lindungi, dan pilihan itu berharga. Penonton berhenti karena kontrasnya terlihat
di frame pertama — sosok kecil berpakaian biasa di jalan retak, sosok raksasa
berenergi di ujung jalan — bukan karena ledakan terbesar.

Brief fase 0 wajib menjawab, sebelum bible ditulis:

- `audience` dan `promise`: siapa yang berhenti scroll dan janji jujur apa yang
  dibayar episode ini.
- `hook_type` dan `curiosity_gap`: pertanyaan terbuka hook, misalnya bagaimana orang
  tanpa kuasa bisa menghentikan yang tak terhentikan, beserta titik bayarnya.
- `friction`: gesekan sehat yang bisa diperdebatkan, misalnya lari menyelamatkan
  diri versus tinggal menyelamatkan orang lain, dirumuskan adil untuk dua sisi.
- `reward_payoff`: kepuasan yang diterima karena bertahan — keberanian yang berhasil
  membeli waktu, bukan kemenangan mustahil yang menipu janji.
- `comment_trigger` dan `discussion_question`: pilihan dua sisi yang adil, bukan
  pertanyaan kosong.
- `anchor_line`, `next_episode_title`, dan `binary_choice` berisi a, b, payoff:
  jangkar ingatan dan janji episode berikut yang lahir dari akibat episode ini.
- `distribution_pack`, `multiplication_plan`, `measurement_plan`, dan `metric`:
  kemasan per platform, turunan bernilai beda, dan ukuran keberhasilan yang jujur.
  Viralitas tidak dijanjikan; yang dirancang adalah janji, retensi, payoff, dan
  distribusi.

Hook dilarang menjanjikan kuasa atau kemenangan yang tidak ada di isi. Thumbnail dan
judul memakai frame impact nyata episode, bukan poster tokoh berlisensi atau ledakan
yang tidak terjadi.

## 2. Kontras kuasa: ordinary hero melawan supervillain

Mesin genre ini ketimpangan yang terbaca tanpa dialog. Tulis kontrasnya dalam lima
sumbu sebelum naskah, dan jaga kelimanya di setiap klip:

1. **Skala tubuh dan ruang.** Villain menguasai ruang: lebih tinggi, lebih lebar,
   bayangannya menutup jalan. Hero kecil di frame, tetapi selalu di antara villain
   dan yang dilindungi.
2. **Sumber kuasa.** Villain berkuasa dari energi atau teknologi yang
   terlihat mahal dan asing, tetapi villainnya sendiri **manusiawi dan
   beraset sendiri** (sheet/keyframe fotorealistik terkunci di bible,
   wajah/kulit/pakaian manusia nyata) — bukan robot CGI generik
   berzirah mengkilap, kecuali bible menetapkan tokoh itu memang bukan
   manusia dan pemilik menyetujuinya tertulis. Hero berkuasa dari hal biasa yang spesifik: mengenal
   gang kota ini, tangan terlatih pekerjaannya, benda sehari-hari, dan keberanian.
3. **Kostum dan warna.** Keluarga warna berlawanan dan tidak bertukar antar-shot;
   hero warna tanah dan kain biasa, villain warna dingin atau energi menyala.
   Penonton membedakan pihak dalam satu detik dari siluet dan warna.
4. **Gerak.** Villain bergerak hemat dan berat, seolah gravitasi berpihak padanya.
   Hero bergerak lincah, rendah, dan selalu membayar tiap langkah dengan napas dan
   luka yang menumpuk.
5. **Harga.** Villain kehilangan kendali atau kesombongan; hero kehilangan hal
   nyata: tenaga, alat, tempat berlindung, atau kesempatan lari. Tanpa harga,
   keberanian tidak terbaca.

Hero boleh punya kuasa kecil, tetapi kuasa itu tidak menghapus ketimpangan. Bila
hero ternyata sama kuat sejak awal, genre ini gugur menjadi duel setara dan janji
penontonnya batal.

## 3. Power system dan batas kuasa tertulis

Setiap kuasa, milik hero maupun villain, ditulis di master bible dalam format yang
sama sebelum naskah:

- **Nama dan wujud terlihat:** apa yang penonton lihat saat kuasa bekerja — warna,
  bentuk, arah, dan bunyinya. Kuasa tak terlihat yang hanya dijelaskan dialog
  dilarang.
- **Sumber dan bahan bakar:** dari mana energi datang dan apa yang habis saat
  dipakai. Kuasa tanpa bahan bakar adalah plot armor yang menunggu terjadi.
- **Batas keras:** jarak maksimum, jumlah pemakaian, waktu pemulihan, dan kondisi
  yang mematikannya. Batas ditulis angka atau keadaan terlihat, bukan kata sifat.
- **Biaya tubuh:** gemetar, mimisan ringan tanpa gore, napas putus, armor retak,
  inti meredup. Biaya terlihat di frame sesudah pemakaian dan menumpuk antar-klip.
- **Kelemahan yang bisa dipakai lawan:** celah yang ditanam kecil di klip awal dan
  dibayar di klimaks. Kelemahan yang baru diumumkan di klimaks dilarang.
- **Yang tidak bisa dilakukan kuasa ini:** daftar negatif eksplisit, misalnya petir
  tidak menembus karet basah, ledakan tidak membedakan kawan dan lawan.

Aturan menang: hero menang, menahan, atau membeli waktu hanya dengan kombinasi yang
sudah ditanam — batas villain, pengetahuan set, benda biasa, dan pilihan berkorban.
Kuasa baru, bentuk baru, atau tingkat baru di klimaks tanpa tanam dan harga adalah
fatal cerita. Villain juga tidak boleh tiba-tiba bodoh; ia kalah karena batasnya
sendiri dan keputusan hero, bukan karena naskah.

## 4. Kostum dan identitas terkunci

- Sheet hero dan villain dibuat di fase 1 sebelum naskah: wajah, rambut, kostum
  utuh, siluet, dan palet. Passport outfit disalin verbatim ke setiap prompt;
  parafrase kostum antar-klip adalah sumber drift identitas.
- Kostum hero lahir dari hidup orang biasa — pakaian kerja, jaket, sarung tangan,
  tas — dengan satu penanda khas orisinal yang mudah dikenali siluetnya. Kostum
  villain orisinal penuh dan manusiawi: pakaian/peralatan manusia nyata
  yang diciptakan untuk proyek ini, dengan sheet dan keyframe
  fotorealistiknya sendiri sebelum generate; villain tanpa aset adalah
  cacat hulu, bukan kebebasan generator. Armor/topeng/emblem hanya bila
  bible menguncinya sebagai benda nyata yang dipakai manusia itu,
  bukan tubuh robot CGI. Pakaian hero dan villain tanpa teks/logo.
- Emblem, logo, pola warna, dan bentuk topeng yang mengingatkan pada karakter
  berlisensi dilarang, termasuk variasi dekatnya. Ragu terhadap kemiripan = ganti
  desain di fase 1, bukan berharap generator menyamarkannya.
- Kerusakan kostum adalah ledger: sobek, hangus, dan debu menumpuk searah waktu dan
  tidak pulih antar-klip tanpa beat perbaikan terlihat.
- Wajah hero tetap manusia biasa yang lelah dan takut; topeng penuh hanya bila bible
  menguncinya dan emosi tetap terbaca lewat tubuh, napas, dan suara.

## 5. Set kota pasca-perang yang konsisten

Kota hancur adalah tokoh ketiga, bukan latar acak. Fase 1 mengunci denah satu ruas
kota: jalan retak, dua-tiga bangunan rusak dengan ciri tetap, satu landmark miring,
kendaraan terbengkalai, dan jalur aman tempat warga berlindung. Plate set dibuat
dari denah itu dan dipakai ulang; generator tidak diminta mengarang kota baru tiap
klip.

- Geografi duel tetap: hero dan villain punya sisi dan arah hadap konsisten
  mengikuti garis aksi `tempur-sinematik`; tukar sisi hanya sebagai beat terlihat
  lalu geografi ditetapkan ulang dengan shot lebar.
- Tiga lapis kedalaman selalu ada: puing foreground, duel midground, skyline rusak
  background. Frame datar satu lapis terbaca murah secepat apa pun geraknya.
- Warga adalah bagian koreografi, bukan wallpaper: busur reaksi sadar, terkejut,
  berlindung, dan lega hanya sesudah ancaman berhenti, mengikuti aturan reaksi
  sekitar tempur-sinematik. Warga cuek berjalan di tengah duel petir adalah fatal
  realisme.
- Cahaya dan cuaca terkunci satu keadaan per episode, misalnya senja berdebu dengan
  asap tipis; perubahan cahaya hanya karena sumber terlihat seperti ledakan atau
  inti villain menyala.

## 6. VFX petir, ledakan, dan ledger akibat

VFX adalah peristiwa sebab-akibat, bukan hiasan. Setiap petir dan ledakan ditulis
lima hal: sumber, jalur, sasaran, reaksi tubuh dan lingkungan, dan sisa akibatnya di
frame berikut.

- **Petir energi:** lahir dari titik tubuh atau alat yang sama setiap kali, berwarna
  satu keluarga, menyambar lewat jalur terbaca, dan berhenti pada sasaran atau
  penangkal yang masuk akal. Petir yang mengisi seluruh frame menghapus koreografi;
  maks satu sambaran besar per beat kontak.
- **Ledakan:** didahului pemicu terlihat, gelombang debu dan serpihan searah gaya,
  lalu hening singkat dan debu jatuh. Ledakan tanpa pemicu dan tanpa sisa adalah
  kembang api.
- **Destruction ledger:** catat per klip kerusakan yang lahir — dinding retak, kaca
  pecah, kendaraan bergeser, jalan ambles — dan wariskan ke klip berikut. Kerusakan
  hanya bertambah; bangunan yang runtuh tidak berdiri lagi, puing yang bergeser
  tidak kembali. Ledger ditulis di state manifest, bukan diingat.
- **Casualty ledger:** catat siapa terluka, siapa pingsan, siapa diselamatkan, dan
  di mana tubuh mereka berada di frame berikut. Korban tidak hilang, tidak bangkit
  segar tanpa beat, dan tidak digandakan generator. Jumlah warga terkunci.
- **Keselamatan visual:** luka ditunjukkan lewat akibat dan reaksi, bukan gore; anak
  dan warga sipil tidak dijadikan tontonan penderitaan; ledakan tidak diarahkan
  sebagai instruksi nyata. Ketegangan lahir dari pilihan, bukan dari menyiksa tokoh.

## 7. Koreografi duel jarak dekat sebab-akibat

Duel genre ini jarak dekat: kuasa besar dipaksa bertarung di ruang sempit puing,
sehingga keberanian dan kecerdikan terbaca. Mekanik kontak, beat bertimestamp,
dialog di luar kontak, dan QC frame mengikuti `tempur-sinematik`; pack ini menambah:

- Jarak tempur ditulis per klip mode tempur sebagai `combat_distance` zona J0 sampai
  J4 beserta sebab perubahan jarak dan penanda ketegangan saat rapat. Musuh
  berdekatan santai tanpa kontak, senjata terarah, atau kuda-kuda tatapan dilarang.
- Tiap pertukaran adalah rantai sebab-akibat: serangan kuasa villain memaksa hero
  memakai set, pemakaian set mengubah geografi, geografi baru membuka celah batas
  villain. Beat tanpa akibat fisik atau informasi baru adalah filler.
- Hero tidak menahan gaya lurus dengan gaya setara; ia membelokkan, menghindar,
  memakai puing sebagai perisai, dan memotong serangan saat baru lahir. Satu kontak
  berani per klip cukup bila harganya terlihat.
- Dialog maks dua baris pendek per klip tempur, di jeda napas atau sambil bergerak
  sesuai aturan tempur yang berlaku, dan selalu mengubah keputusan. Baris hero
  menyebut pilihan dan harga; baris villain menyebut keyakinan yang nanti patah oleh
  batasnya sendiri.
- Kamera vertikal menyusun duel diagonal kedalaman: hero dekat kamera di bawah,
  villain jauh di atas, petir dan puing bergerak masuk kedalaman. Kepala, kaki, dan
  lantai terlihat dengan margin pada beat kontak.

## 8. Eskalasi dan klimaks

Tangga eskalasi menaikkan satu variabel per klip: jarak makin rapat, bahan bakar
villain makin habis tetapi serangannya makin nekat, jalur lari hero makin tertutup,
atau taruhan emosi makin personal. Pengulangan ledakan yang sama besar bukan
eskalasi.

Struktur episode pendek yang baku:

1. **Hook kontras:** frame pertama ketimpangan terbaca dan pilihan hero terlihat
   sebelum penjelasan apa pun.
2. **Harga pertama:** hero mencoba cara biasa dan gagal dengan akibat nyata; batas
   villain tertanam kecil di sini.
3. **Titik terendah:** hero terpojok, alat atau tempat berlindung hilang, warga yang
   dilindungi dalam bahaya langsung.
4. **Pilihan berani:** hero memakai celah yang ditanam dengan membayar harga yang
   sudah disiapkan; inilah payoff janji.
5. **Akibat dan jangkar:** villain mundur, tertahan, atau kehilangan kendali karena
   batasnya; kota dan korban tetap membawa akibat; baris jangkar membuka episode
   berikut.

Klimaks bukan ledakan terbesar, melainkan keputusan termahal. Ledakan terbesar boleh
mengiringi keputusan itu, tidak menggantikannya.

## 9. Manifest genre pack

Manifest episode superhero memakai field lintas genre yang berlaku di kontrak repo:

- `project.genre_primary: "superhero"` dan `project.genre_secondary: ["tempur"]`.
  Genre sekunder tidak boleh berisi genre primer; field genre lama tidak dipakai
  bersamaan dengan nilai berbeda.
- `project.format: "vertikal_9_16"` untuk episode vertikal. Format lain hanya bila
  brief pemilik menyebutnya, dan geometri duel diterjemahkan ke format itu, bukan
  dipotong paksa.
- `project.ip_status: "orisinal"` dan `ip_status` yang sama per tokoh di
  `characters`. Status berlisensi tanpa hak atau tidak diketahui tidak boleh
  diterbitkan komersial; pack ini memang hanya untuk tokoh orisinal.
- `project.superhero_mode: true` agar `combat_distance` per klip tempur ditegakkan
  checker, ditambah gate yang relevan dari `AGENTS.md` seperti attention, bible,
  story clarity, tempo, dan continuity. Gate yang benar-benar tidak berlaku
  dinyatakan lewat mekanisme resmi repo beserta alasannya, bukan dimatikan
  diam-diam.
- `project.attention_gate: true` dengan brief lengkap Bagian 1, termasuk field baru
  `curiosity_gap`, `reward_payoff`, `comment_trigger`, dan `distribution_pack`,
  serta `multiplication_plan` dan `measurement_plan` agar tidak diperingatkan
  checker.
- State per klip membawa destruction ledger, casualty ledger, sisa bahan bakar
  kuasa, dan kerusakan kostum sebagai state masuk dan keluar yang diwarisi klip
  berikut.
- `project.generate_budget` mengikuti kuota pemilik; budget menyisakan ruang retake
  karena checker menghitung klip yang butuh generate, bukan keberhasilan per
  attempt.

Prompt hanya hasil render manifest lewat `kompilator-narasi-prompt`. Prompt tulis
tangan yang melewati checker dilarang, termasuk untuk pilot.

## 10. Fase 0–10 step by step

Fase tidak dilompati; kegagalan kembali ke fase pemiliknya dan cacat hilir yang
lahir di hulu diperbaiki di hulu.

0. **Brief Attention War:** janji, hook, friction, payoff, distribusi, metrik.
   Gerbang: janji bisa dibayar 27–45 detik.
1. **Master bible dan sheet:** hero, villain, set kota, power system berbatas,
   kostum terkunci, ledger awal. Gerbang gaya dan `ip_status` orisinal semua tokoh.
2. **Naskah:** tangga eskalasi Bagian 8, dialog sebab-akibat, celah villain tertanam
   sebelum klimaks. Gerbang: menang tanpa plot armor terbaca dari naskah saja.
3. **Shot list dan blocking:** geografi duel, zona jarak, impact frame, busur reaksi
   warga. Gerbang: kontras kuasa terbaca di storyboard tanpa dialog.
4. **Manifest dan checker:** field Bagian 9, prompt render, hash. Gerbang:
   `tools/check_prompts.py` hijau.
5. **Pilot risiko terbesar:** klip kontak petir dan reaksi terdekat, bukan klip
   pembuka yang mudah. Vonis pemilik sebelum batch.
6. **Generate batch dalam kuota:** rantai serial berurutan, state ledger diwarisi,
   retake satu variabel per perbaikan.
7. **QC mentah per klip:** frame Bagian 11, dialog per jendela, transkrip, ledger
   utuh antar-klip.
8. **Edit dan audio:** grade kontras hero-villain, ducking di bawah dialog, subtitle
   mengikuti audio terucap, motif skor.
9. **QC final berangka:** loudness target repo, rubrik episode, frame kontak dan
   impact frame diperiksa ulang di file final.
10. **Paket posting dan bible:** thumbnail dari frame nyata, judul membayar janji,
    distribusi per platform, ledger akhir dan akibat kota ditulis kembali ke master
    bible.

## 11. Gate khusus dan QC frame

Periksa frame awal, sebelum kontak, tepat kontak, recoil, sisa VFX, dan pose akhir
tiap klip. Gate khusus genre ini, di atas QC tempur dan standar umum:

- **Kuasa konsisten:** wujud, warna, sumber, jarak, dan biaya kuasa sama dengan
  bible; tidak ada kuasa atau tingkat baru.
- **Ledger utuh:** kerusakan, korban, bahan bakar, dan kostum hanya bergerak searah
  dan cocok dengan state manifest.
- **Emosi keberanian terbaca:** penonton baru bisa menunjuk siapa yang takut, siapa
  yang memilih tinggal, dan apa harganya hanya dari gambar dan suara. Ragu = fatal
  emosi.
- **IP orisinal:** tidak ada siluet, emblem, kostum, nama, atau dialog yang
  mengingatkan karakter berlisensi.
- **Keselamatan visual:** tanpa gore sebagai payoff, tanpa penderitaan sipil yang
  dieksploitasi, tanpa instruksi kekerasan nyata.
- **Kontras bertahan:** hero tetap kalah kuasa sampai pilihan klimaks; villain tetap
  mengancam sampai batasnya bekerja.
- **VFX berakibat:** tiap petir dan ledakan punya sumber, sasaran, reaksi, dan sisa;
  frame sesudah ledakan tidak bersih.
- **Identitas dan jumlah tokoh:** wajah, kostum, sisi layar, dan jumlah warga
  terkunci; tidak ada duplikat atau anggota ekstra.
- **Tidak terlihat AI:** rubrik delapan aspek `realisme-sinematik`
  Bagian 8 tanpa FATAL, termasuk tanpa teks gibberish pada pakaian/
  topi/plat dan tanpa villain terbaca robot CGI generik; vonis akhir
  pemilik.

Keputusan retake menyederhanakan satu variabel: kurangi beat, perbesar jarak, kunci
kamera, kecilkan sambaran, ganti plate set, atau pindahkan dialog. Mengulang prompt
gagal yang sama persis dan menambah kata sifat bukan perbaikan.

## 12. Risiko generator

- **Drift kostum dan emblem:** armor rumit bermutasi antar-klip. Mitigasi: sheet
  fase 1, passport verbatim, emblem sederhana, dan QC siluet per frame kontak.
- **Petir menelan frame:** sambaran memenuhi layar dan menghapus tubuh. Mitigasi:
  satu sambaran per beat, jalur dan sasaran tertulis, larangan petir latar tanpa
  sumber.
- **Kota mengarang ulang:** bangunan berubah bentuk tiap klip. Mitigasi: plate set
  dan denah terkunci, landmark tetap, ledger kerusakan di state.
- **Korban hilang atau berlipat:** kerumunan generator tidak stabil. Mitigasi:
  jumlah warga kecil dan terkunci, posisi berlindung tetap, casualty ledger per
  klip.
- **Ledakan tanpa sebab:** model menambah ledakan sebagai bumbu. Mitigasi: pemicu
  tertulis per ledakan dan larangan ledakan tambahan di constraint prompt.
- **Hero menjadi superhero generik:** kostum biasa berubah jadi armor mengkilap.
  Mitigasi: penanda orang biasa dikunci di passport dan negative lock, kontras warna
  dijaga.
- **Dialog tertimpa dampak:** baris kunci hilang di bawah SFX. Mitigasi: dialog di
  jeda napas, ducking, dan transkrip QC.
- **Penolakan filter:** kekerasan dan ledakan bisa ditolak generator. Mitigasi:
  bahasa prompt fokus koreografi dan akibat lingkungan tanpa gore; penolakan 403
  atau kuota tetap berhenti sesuai kontrak, bukan diakali diam-diam.

Batas verifikasi jujur: kepatuhan generator terhadap ledger, batas kuasa, dan
sambaran petir satu jalur belum terbukti sampai pilot dinilai pemilik. Pack ini
menaikkan peluang dan membuat kegagalan terukur; ia tidak menjanjikan hasil setara
film.

## 13. Pilot orisinal 27–45 detik

Pilot episode adalah tiga sampai empat klip 10 detik yang membuktikan seluruh mesin
genre, bukan trailer ledakan:

1. **Klip hook:** kontras kuasa dan pilihan hero terbaca di dua detik pertama; warga
   berlindung; batas villain tertanam.
2. **Klip harga:** cara biasa hero gagal, ledger kerusakan dan korban lahir, bahan
   bakar villain terlihat berkurang.
3. **Klip klimaks:** duel jarak dekat, satu sambaran petir berakibat, hero memakai
   celah tertanam dan membayar harga.
4. **Klip akibat bila empat klip:** villain tertahan atau mundur karena batasnya,
   kota tetap hancur, baris jangkar episode berikut terucap di jeda napas.

Pilot dinyatakan siap dinilai pemilik hanya bila manifest lolos checker, QC frame
Bagian 11 nol fatal, ledger utuh dari klip pertama sampai terakhir, dan emosi
keberanian terbaca tanpa penjelasan pembuatnya. Gagal sistemik pada satu gate
berarti kembali ke fase pemilik gate itu — bible untuk kuasa dan identitas, naskah
untuk plot armor, shot list untuk geografi, manifest untuk ledger — bukan menambah
generate berharap beruntung. Di situlah profesionalisme pack ini diuji: janji kecil
yang dibayar penuh, berulang, dengan bukti.

## Efek superhero realistis + dialog simultan (v1.17.0)

Petir/energi villain wajib interaksi fisik (cahaya di
kulit/pakaian/puing, debu, getaran kamera, motion blur,
tidak bersih sempurna), orang biasa tetap manusia asli
tanpa kostum. Dialog sambil menahan/menghindar/maju,
kontak membingkai baris. Gate `vfx_realism`. Catatan:
pilot superhero 2026-12-20 gagal kebijakan Flow (refund)
— prompt berikutnya hindari ancaman membakar dan kontak
hantaman eksplisit, konflik tetap terbaca.
