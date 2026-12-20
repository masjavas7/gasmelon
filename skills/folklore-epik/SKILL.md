---
name: "folklore-epik"
description: "Genre pack tipis folklore epik skala raksasa di atas mesin inti gasmelon: raksasa adalah manusia biasa berskala sangat besar yang sangat realistis (bukan patung, bukan makhluk), pelindung sawah desa, bayangan raksasa di kabut, petani kecil, sawah hijau damai, tokoh orisinal, bahasa visual skala terbaca, konsistensi manusia raksasa, fase 0-10, gate skala, emosi perlindungan, dan terlihat-AI, pilot vertikal 27-45 detik. Wajib memakai realisme-sinematik. Pakai untuk membuat, merevisi, atau menilai film pendek vertikal folklore epik berskala raksasa yang hangat dan misterius. Jangan pakai untuk meniru yokai, kaiju, tokoh, kostum, atau karya berlisensi tertentu, horor jump-scare, tempur berkelahi sebagai tontonan utama (pakai tempur-sinematik), atau drama dialog tanpa skala raksasa (pakai micro-drama-sinematik)."
---

# FOLKLORE EPIK — Raksasa Pelindung, Sawah Damai, Skala yang Terbaca

Genre pack ini tipis dengan sengaja: ia hanya menambah janji penonton,
mesin cerita, bahasa visual skala, dan gate khusus folklore di atas
mesin inti gasmelon. Jiwa yang dipegang sama di semua genre: rumah
produksi film AI yang sangat profesional — fase step by step sistematik
0–10, artefak tertulis, gate berbukti — yang memenangkan Attention War
dengan viralitas tinggi yang etis: rasa penasaran yang dibayar lunas di
dalam video, bukan clickbait, bukan janji palsu, bukan ketakutan murahan.
Genre ini mengadopsi mode fotorealistik: **raksasa adalah manusia
biasa berskala sangat besar yang sangat realistis** — yang
membedakannya dari manusia lain hanya ukurannya; bukan patung, bukan
makhluk berlumut/berakar, bukan kartun. Aturan realisme (brief,
desain manusia, keyframe-first gate mata pemilik, bahasa kamera
nyata, negative anti-CGI, dialog voiceover, QC terlihat-AI, ekonomi
kuota) milik [realisme-sinematik](../realisme-sinematik/SKILL.md) dan
**wajib dirujuk serta dijalankan** untuk setiap klip genre ini; pack
ini tidak menduplikasinya. Satu aturan hanya ditulis utuh di satu
skill; di sini dirujuk, tidak diduplikasi: canon dan sheet di
[bible-master](../bible-master/SKILL.md),
cerita dan dialog di [narasi-micro-drama](../narasi-micro-drama/SKILL.md),
shot list di [sutradara-film](../sutradara-film/SKILL.md), manifest dan
prompt render di
[kompilator-narasi-prompt](../kompilator-narasi-prompt/SKILL.md), gerbang
izin generate di
[gerbang-janji-produksi-video](../gerbang-janji-produksi-video/SKILL.md),
gerbang audio di [gerbang-audio-narasi](../gerbang-audio-narasi/SKILL.md),
finishing dan paket posting di [finishing-film](../finishing-film/SKILL.md),
strategi perhatian L0 di [attention-war](../../contract/attention-war.md),
routing dan angka resmi di [AGENTS.md](../../AGENTS.md) dan
[rules.yaml](../../contract/rules.yaml). `tempur-sinematik` hanya dirujuk
bila ada kontak fisik sungguhan; folklore epik bukan genre berkelahi.

## Kontrak pemakaian

**Presedensi global (AGENTS.md, identik di semua skill):** (1) keselamatan
dan izin pemilik pada tugas ini; (2) L0 Attention War
(`contract/attention-war.md`): perhatian siapa, hook, friction, distribusi,
analytics — produksi melayani strategi perhatian, bukan sebaliknya;
(3) `AGENTS.md` untuk routing, kuota, izin, berhenti, laporan;
(4) skill genre/episode spesifik ini, dengan master bible/state episode
sebagai sumber fakta canon; (5) `standar-produksi-video` sebagai standar
umum; (6) lampiran, contoh, dan pelajaran bertanggal. Amendemen menandai
`[DIGANTI: ...]` atau menghapus aturan lama, bukan menumpuk. Canon tokoh:
state episode/master bible menang; tokoh mati tidak dihidupkan kembali
tanpa keputusan eksplisit pemilik tercatat di bible.

- **Scope:** janji penonton, mesin cerita, bahasa visual skala raksasa,
  konsistensi manusia raksasa, dan gate khusus folklore epik vertikal
  27–45 detik. Realisme manusia raksasa di luar scope pack ini dan
  wajib mengikuti `realisme-sinematik` (`realism_mode: fotorealistik`).
  Di luar scope: penulisan naskah penuh, anatomi prompt per klip, koreografi
  tempur, dan finishing — semuanya milik skill inti yang dirujuk di atas.
- **Pemicu:** brief berbunyi folklore, legenda desa, raksasa pelindung,
  manusia raksasa damai, bayangan besar di kabut, petani kecil berhadapan
  dengan manusia yang jauh lebih besar, atau sawah/desa yang dijaga
  sosok manusia berskala raksasa.
- **Input wajib:** brief tertulis (janji penonton satu kalimat, emosi akhir
  yang dituju, durasi target), master bible proyek bila seri, dan keputusan
  `ip_status` orisinal (Bagian 5). Tanpa brief, fase 0 belum selesai dan
  tidak ada fase berikutnya yang boleh dimulai.
- **Satuan generate & kuota (satu cara hitung):** klip **10 detik**.
  Kuota maks **6 klip video sukses per instruksi pemilik yang mengizinkan
  generate**; retake yang sukses menghitung kuota yang sama, generate
  gagal/ditolak tidak. Rantai serial/klip dependen **tidak diparalelkan**:
  klip berikut menunggu induknya lolos QC dan state nyatanya terkunci;
  hanya persiapan independen yang boleh paralel.
- **Berhenti 403/kuota:** generator menolak (403/kuota/wilayah) = berhenti,
  jangan mengulang permintaan yang sama pada giliran yang sama, laporkan
  error persisnya dan pilihan nyata ke pemilik.
- **Format:** `vertikal_9_16` adalah baku genre ini; rasio mengikuti
  `project.format.aspect_ratio` manifest bila pemilik menetapkan lain.
  Geometri skala Bagian 3 ditulis untuk portrait: ketinggian frame adalah
  panggung raksasa, lebar frame adalah panggung sawah dan desa.
- **Keluaran wajib:** brief fase 0 + brief realisme
  (`realisme-sinematik` Bagian 1), master bible + model sheet manusia
  raksasa dan petani, keyframe per klip lolos mata pemilik sebelum
  video apa pun, naskah beat, shot list berskala, manifest lolos
  checker + prompt hasil render per klip (lewat
  `kompilator-narasi-prompt`), pilot satu klip
  risiko skala terbesar, klip generate nyata, QC frame Bagian 8, final
  terakit, paket posting, dan laporan format AGENTS.md. **Pilot** = klip
  risiko terbesar (skala + konsistensi manusia raksasa tersulit), bukan klip pertama
  yang mudah; pilot gagal sistemik = batch berhenti sampai manifest/prompt
  diperbaiki.
- **Larangan mutlak:** meniru yokai, kaiju, tokoh, siluet khas, kostum,
  dialog, watermark, atau beat persis karya berlisensi dan video orang;
  raksasa dirancang/digenerate sebagai patung batu, tubuh berlumut/
  beranyaman akar, kulit batu/kayu, mata menyala, aura, atau makhluk
  fantasi apa pun — raksasa genre ini manusia biasa berskala sangat
  besar (`realisme-sinematik` Bagian 2); text-to-video klip raksasa/
  petani dan dialog native di klip (larangan mode fotorealistik);
  raksasa sebagai monster pembunuh demi shock; gore sebagai payoff;
  clickbait yang tidak dibayar di dalam video; klaim setara referensi
  sebelum pemilik menilai pilot; mengulang generate yang ditolak 403/kuota
  pada giliran yang sama; substitusi slideshow untuk klip generate.
- **Gerbang lolos/gagal QC:** QC Bagian 8 plus ambang AGENTS.md.
  **GAGAL** = ≥1 cacat FATAL (skala tidak terbaca, manusia raksasa
  berubah identitas/proporsi antar-shot, terlihat AI pada satu aspek
  rubrik `realisme-sinematik` Bagian 8, kaki menembus tanah, referensi
  skala hilang, emosi perlindungan tidak sampai, ip tidak orisinal):
  retake
  penyederhanaan satu variabel. **LOLOS** = 0 fatal; **LOLOS DENGAN
  PERINGATAN** = 0 fatal + cacat mayor tertulis satu per satu di laporan.
  Vonis akhir "lolos/setara referensi" hanya pemilik.

## 1. Janji penonton dan Attention War etis

Janji genre ini satu kalimat dan harus bisa diucapkan sebelum produksi:
"Di sawah yang damai ini, ada yang jauh lebih besar yang menjaga — dan
kamu akan melihatnya cukup dekat untuk merasa dilindungi, bukan diancam."
Penonton yang dituju: penikmat folklore dan suasana desa, penonton vertikal
yang berhenti karena skala dan misteri, bukan karena kekerasan. Emosi yang
dijual berurutan: penasaran (apa itu di kabut), takjub (sebesar itu),
hangat (ia menjaga, bukan menyerang), tenang (desa aman, pagi datang).

Empat field attention baru wajib terisi di brief fase 0 dan dibuktikan di
final, bukan sekadar ditulis:

- `curiosity_gap`: pertanyaan terbuka yang dibuka di 3 detik pertama dan
  hanya terjawab sebagian di tengah, lunas di akhir. Contoh sah: "Bayangan
  sebesar bukit itu bergerak — menjaga atau mengancam?" Contoh tidak sah:
  pertanyaan yang jawabannya tidak ada di video.
- `reward_payoff`: bayaran rasa penasaran yang terlihat di frame, bukan di
  caption. Di genre ini bayarannya adalah pengungkapan skala penuh plus
  gestur perlindungan yang terbaca (tangan raksasa menahan angin, menaungi,
  atau menggeser kabut dari petak yang baru ditanami).
- `comment_trigger`: satu pertanyaan diskusi yang lahir dari cerita, mis.
  "Di desamu, siapa yang dipercaya menjaga sawah?" Pemicu komentar adalah
  undangan bercerita, bukan pancingan marah, bukan tebakan berhadiah palsu.
- `distribution_pack`: paket posting lengkap dari `finishing-film`
  (thumbnail skala terbaca, judul janji yang sama dengan isi, caption,
  pertanyaan diskusi, anchor line episode berikut bila seri). Distribusi
  dirancang di fase 0, dieksekusi di fase 10; thumbnail tidak boleh
  menjanjikan raksasa yang tidak muncul di video.

Friction khas genre: penonton mengira raksasa = ancaman. Seluruh film
adalah pembuktian sebaliknya lewat tindakan kecil yang lembut. Bila
pembuktian itu tidak terlihat di frame, friction tidak terjawab dan film
gagal janji walau gambarnya indah.

## 2. Mesin cerita folklore

Mesinnya bukan pertarungan, melainkan perjumpaan skala yang mengubah rasa
aman. Lima roda yang wajib berputar dalam 27–45 detik:

1. **Dunia kecil yang damai dulu.** Sawah hijau, air memantulkan langit,
   petani kecil bekerja dengan ritme biasa. Kedamaian harus terasa nyata
   sebelum diganggu, supaya perlindungan punya harga.
2. **Tanda sebelum sosok.** Bayangan melintasi petak, kabut bergerak melawan
   angin, burung berhenti, air beriak tanpa sebab. Misteri dibangun dari
   akibat, bukan dari sosok yang langsung dipamerkan.
3. **Skala diungkap bertahap.** Sebagian dulu (kaki di pematang jauh, tangan
   di atas gubuk, siluet di kabut), penuh hanya sekali di puncak. Pengungkapan
   penuh yang terlalu dini membunuh rasa penasaran; yang tidak pernah datang
   membunuh payoff.
4. **Gestur perlindungan, bukan serangan.** Raksasa melakukan satu tindakan
   lembut yang hanya bisa dilakukan yang sebesar itu: menaungi bibit dari
   hujan deras, menahan luapan air dengan telapak, menghalau kabut dingin,
   atau sekadar duduk diam sampai petani berani melanjutkan kerja.
5. **Akhir damai atau menggantung yang jujur.** Damai: pagi, sawah utuh,
   petani menunduk kecil, raksasa kembali jadi bayangan. Menggantung:
   satu tanda baru (jejak segar, suara rendah jauh) yang membuka episode
   berikut tanpa membatalkan payoff episode ini.

Manusia raksasa berperilaku seperti manusia biasa yang sangat besar:
bernapas, berkeringat, pakaiannya tertinggal saat bergerak, langkahnya
lambat bermassa. Keajaiban genre ini hanya skala dan kelembutannya,
bukan kuasa, aura, atau wujud makhluk.

Aturan mesin: petani tidak pernah jadi penonton pasif — ia memilih sesuatu
(berhenti, menunduk, menawarkan hasil panen kecil, melanjutkan menanam)
dan pilihan itu adalah separuh cerita. Raksasa tidak berbicara dengan
dialog manusia kecuali bible menetapkan sebaliknya; komunikasinya gestur,
jeda, dan skala. Dialog manusia mengikuti matriks genre di AGENTS.md dan
skill narasi; genre ini hidup dari gambar dan suara alam, bukan dari
penjelasan lisan tentang legenda.

## 3. Bahasa visual skala raksasa

Skala adalah tokoh utama. Aturan yang tidak bisa ditawar:

- **Manusia biasa, hanya skalanya yang tidak wajar.** Raksasa
  dispesifikasikan sebagai manusia Indonesia biasa (umur terbaca,
  proporsi normal sedikit perut, kulit hidup berkeringat dan belang
  matahari, pakaian kain nyata lusuh yang sama persis antar-klip)
  mengikuti `realisme-sinematik` Bagian 2, dengan kamera saksi nyata
  dan imperfection terkendali (Bagian 4–5 skill itu). Satu-satunya
  hal tidak wajar di frame adalah ukuran; semua lain wajar
  membosankan. Frasa material makhluk (batu, lumut, akar, kayu) di
  prompt/style lock genre ini adalah cacat desain FATAL sebelum
  generate.
- **Referensi skala wajib di tiap shot raksasa, berbatas tubuh.**
  Setiap frame yang memuat raksasa wajib memuat minimal satu pembanding
  yang ukurannya diketahui penonton: manusia petani, gubuk, pohon
  kelapa, tiang listrik desa, atau petak sawah berpematang. Batas
  pemilik 2026-12-20: petani utuh tidak lebih besar dari lengan bawah
  raksasa dan hanya setinggi mata kakinya, sebidang tanah dengan kaki
  raksasa; pematang garis tipis lebih sempit dari telapak kaki raksasa
  (raksasa tidak berdiri di pematang); satu kaki melintasi beberapa
  petak; gubuk setinggi mata kaki. Pembanding adalah aset terkunci
  sendiri. Shot raksasa tanpa pembanding, atau pembanding melanggar
  batas tubuh, = skala tidak terbaca = FATAL, seindah apa pun
  rendernya. Cara membuat dan mengukurnya:
  `still-keyframe-storyboard` Bagian 6 dan 9.
- **Tiga lapis kedalaman selalu, foreground diaudit skalanya**
  [DIGANTI: foreground framing besar dilarang untuk subjek raksasa,
  2026-12-20]. Midground aksi (petak, gubuk, jalan tanah) dan
  background skala (kabut, bukit, siluet raksasa) wajib; foreground
  dekat kamera hanya elemen kecil yang membuktikan kedalaman tanpa
  membesar. Daun padi out-of-focus berukuran sangat besar di depan
  kamera DILARANG: penonton membaca daun raksasa = dunia ikut
  membesar, skala raksasa runtuh (kegagalan keyframe v2). Audit dan
  uji ukur foreground mengikuti `still-keyframe-storyboard`
  Bagian 6 dan 9. Frame datar satu lapis membunuh rasa besar,
  tetapi foreground raksasa membunuh skalanya lebih cepat.
- **Kabut dan atmosfer adalah alat skala, bukan hiasan.** Kabut memisahkan
  lapis, menyembunyikan sebagian tubuh agar imajinasi memperbesar sisanya,
  dan memberi jalan masuk/keluar sosok tanpa teleportasi visual. Kabut
  yang menelan seluruh sosok di shot pengungkapan adalah kegagalan payoff.
- **Gerak lambat bermassa.** Raksasa bergerak lebih lambat dari manusia
  dan geraknya punya inersia: mulai perlahan, berhenti perlahan, kain pakaian/
  rambutnya tertinggal, tanah dan air bereaksi sesudahnya
  (riak menyusul langkah, padi bergoyang terlambat). Gerak raksasa secepat
  manusia terbaca sebagai manusia berkostum yang diperbesar.
- **Kamera menghormati skala.** Low angle secukupnya untuk rasa besar,
  gerakan kamera lambat dan sedikit, tidak ada whip-pan atau shake gaya
  tempur. Kamera yang panik membuat raksasa terasa kecil; kamera yang
  tenang membuat penonton merasa kecil.
- **Cahaya pagi/senja dan palet sawah.** Hijau padi, air keperakan, kabut
  putih hangat, siluet raksasa lebih gelap atau lebih terang satu stop dari
  latar agar terbaca di layar kecil. Raksasa menyatu warna dengan latar
  sampai hilang adalah cacat mayor; hilang di shot kunci adalah fatal.
- **Sawah tetap damai dan hidup.** Air bergerak, padi bergoyang, burung
  atau capung sesekali, petani bekerja. Sawah beku seperti lukisan membuat
  raksasa terbaca tempelan; lingkungan yang hidup membuat skala dipercaya.

## 4. Konsistensi manusia raksasa

Raksasa adalah tokoh manusia, bukan efek dan bukan makhluk.
Konsistensinya dikunci sebelum generate, dan sheet fotorealistiknya
mengikuti `bible-master` + `realisme-sinematik` Bagian 2–3:

- **Model sheet manusia raksasa wajib** di master bible
  (`bible-master`): tampak depan, samping, siluet penuh, detail
  kepala/tangan/kaki, pakaian terkunci, dan satu panel skala
  berdampingan dengan petani serta gubuk. Tanpa panel skala, sheet
  belum selesai. Keyframe lolos mata pemilik per klip adalah gerbang
  sesudah sheet; sheet saja tidak mengizinkan generate video.
- **Proporsi terkunci dalam angka.** Tinggi raksasa dinyatakan terhadap
  pembanding tetap (mis. setinggi tiga pohon kelapa, kepala di atas atap
  gubuk dua kali lipat) dan angka itu tidak berubah antar-shot, antar-klip,
  antar-episode tanpa keputusan bible tertulis.
- **Ciri manusiawi stabil sedikit tapi khas.** Dua-tiga ciri manusia
  yang selalu sama (mis. kemeja biru pudar berlengan digulung, handuk
  kecil di bahu, uban di pelipis kiri) lebih kuat daripada sepuluh
  detail yang berubah tiap render. Ciri khas wajib orisinal dan
  manusiawi; ciri material makhluk (lumut, akar, kulit batu) dan
  kemiripan disengaja dengan makhluk berlisensi adalah pelanggaran
  larangan mutlak.
- **Petani juga terkunci.** Kostum, caping/topi, alat, dan warna petani
  sama di semua shot; petani yang berubah pakaian di tengah sawah merusak
  kepercayaan skala sama fatalnya dengan raksasa yang berubah.
- **Lanskap terkunci.** Posisi gubuk, pohon penanda, arah pematang, dan
  bukit latar sama antar-klip; kontinuitas lanskap adalah separuh
  kontinuitas raksasa karena skala dibaca dari lanskap.
- **State diwarisi.** Frame akhir klip N adalah anchor awal klip N+1;
  posisi raksasa, arah hadap, keadaan kabut, dan basah/keringnya sawah
  dicatat di manifest dan tidak di-reset diam-diam.

## 5. Manifest genre

Manifest tetap milik `kompilator-narasi-prompt`; genre ini menetapkan nilai
dan field yang wajib hadir untuk folklore epik:

- `genre_primary: folklore_epik`, `realism_mode: fotorealistik`, dan
  format `vertikal_9_16` (kecuali pemilik menetapkan format lain di
  brief; penyimpangan dicatat alasannya). Mode fotorealistik berarti
  keyframe lolos mata pemilik prasyarat render video, text-to-video
  klip tokoh tertolak, dan dialog jalur voiceover finishing
  (`realisme-sinematik` Bagian 3, 6, 7; penegakan manifest di
  `kompilator-narasi-prompt`).
- `project.attention` terisi penuh termasuk empat field Bagian 1:
  `curiosity_gap`, `reward_payoff`, `comment_trigger`, `distribution_pack`,
  di samping field attention yang sudah ditegakkan checker.
- `ip_status: orisinal` wajib dinyatakan eksplisit, dengan catatan singkat
  sumber inspirasi umum (folklore Nusantara sebagai tradisi bersama) dan
  pernyataan tidak meniru karya berlisensi tertentu. `ip_status` selain
  orisinal menghentikan produksi sampai pemilik memutuskan tertulis.
- Field yang memang tidak berlaku dinyatakan `not_applicable` beserta
  alasannya, bukan dikosongkan diam-diam: mis. `combat_distance:
  not_applicable` (tidak ada kontak tempur), `dialogue_rapat:
  not_applicable` bila episode tanpa dialog manusia, `tempo_gate:
  not_applicable` bila tidak ada segmen aksi cepat. `not_applicable` tanpa
  alasan satu kalimat tidak sah.
- Per klip raksasa: referensi skala yang hadir, proporsi terkunci yang
  dipakai, keadaan kabut masuk/keluar, dan gestur perlindungan bila ada,
  ditulis di manifest agar QC Bagian 8 bisa memeriksa tanpa menebak.

## 6. Fase 0–10 versi genre ini

Fase tidak dilompati; kegagalan kembali ke fase pemiliknya. Ringkas per
fase: tujuan, input, langkah kunci, artefak, gate, syarat lanjut.

| Fase | Tujuan | Input → Artefak | Gate / syarat lanjut |
|---|---|---|---|
| 0 Brief | Janji dan emosi terkunci | Ide pemilik → brief tertulis + 4 field attention | Janji satu kalimat disetujui; `ip_status` orisinal |
| 1 Bible | Canon manusia raksasa dan desa | Brief → master bible + model sheet manusia + panel skala | Proporsi angka terkunci; ciri manusiawi stabil; sheet lolos gerbang gaya |
| 2 Naskah | Mesin cerita berputar | Bible → naskah beat 27–45 dtk | Tanda→ungkap→gestur→akhir hadir; petani memilih |
| 3 Shot list | Skala dirancang per shot | Naskah → shot list + referensi skala per shot | Tiap shot raksasa punya pembanding tertulis |
| 4 Manifest | Prompt bisa dirender | Shot list → manifest + prompt render + hash | Checker hijau; field genre Bagian 5 lengkap |
| 5 Pilot | Risiko skala + realisme dibuktikan | Manifest → keyframe risiko terbesar lolos mata pemilik → 1 klip I2V risiko terbesar | Vonis pemilik atas keyframe lalu klip; gagal sistemik = berhenti, perbaiki hulu |
| 6 Generate | Klip nyata dalam kuota | Pilot lolos → batch klip maks kuota | Rantai dependen tidak paralel; state diwarisi |
| 7 QC mentah | Cacat tertangkap dini | Klip → vonis QC frame Bagian 8 | 0 FATAL; mayor tertulis; retake satu variabel |
| 8 Finishing | Film terasa utuh | Klip lolos → edit, grade, audio, subtitle | Audio gate lolos; loudness sesuai AGENTS.md |
| 9 QC final | Janji terbukti di final | Final → QC berangka + rubrik genre | Gate khusus Bagian 7 semua lolos |
| 10 Posting | Distribusi dan belajar | Final → paket posting + bible diperbarui | `distribution_pack` dieksekusi; metrik dicatat |

## 7. Gate khusus folklore epik

Di atas gate mesin inti, tujuh gate ini menentukan LOLOS, LOLOS DENGAN
PERINGATAN, atau GAGAL untuk genre ini:

1. **Skala terbaca.** Penonton baru, tanpa konteks, bisa menjawab dalam
   2 detik seberapa besar raksasa dibanding petani/gubuk di shot kunci.
   Ragu = GAGAL.
2. **Kontinuitas manusia raksasa dan lanskap.** Proporsi, ciri manusiawi stabil, posisi
   gubuk/pohon/pematang, dan arah kabut konsisten antar-shot dan antar-klip.
   Berubah tanpa beat yang menjelaskan = FATAL.
3. **Emosi perlindungan sampai.** Gestur lembut raksasa dan reaksi petani
   (takut yang berubah jadi tenang/berani) terlihat di frame, bukan hanya
   di naskah. Raksasa yang hanya berdiri besar tanpa gestur = mayor;
   raksasa yang terbaca mengancam di akhir = GAGAL janji.
4. **Hook misteri 3 detik.** Tiga detik pertama memuat tanda atau bayangan
   yang membuka `curiosity_gap`; pembuka sawah indah tanpa tanda adalah
   mayor, pembuka yang menjawab semua misteri sekaligus juga mayor.
5. **Akhir damai atau menggantung yang jujur.** Payoff dibayar sebelum
   akhir; gantungan hanya membuka pertanyaan baru, tidak membatalkan
   bayaran episode ini. Akhir yang memotong payoff = GAGAL.
6. **`ip_status` orisinal.** Manusia raksasa, petani, desa, dan beat
   adalah ciptaan proyek; tidak ada siluet, nama, kostum, atau adegan
   khas karya berlisensi. Ragu soal kemiripan = berhenti dan tanya
   pemilik, bukan lanjut generate.
7. **Tidak terlihat AI.** Rubrik delapan aspek `realisme-sinematik`
   Bagian 8 lolos di keyframe dan di klip, dengan vonis akhir pemilik.
   Satu aspek FATAL (kulit plastik/patung, mata kosong, jari menyatu,
   kain patung, cahaya tanpa sumber, gerak morphing, latar lukisan,
   skala ragu) = GAGAL walau enam gate di atas hijau.

## 8. QC frame

Periksa frame: pembuka 0–3 detik, tanda pertama, pengungkapan sebagian,
pengungkapan penuh, gestur perlindungan, reaksi petani, frame akhir —
bukan hanya detik ganjil. LOLOS bila semua ya: referensi skala hadir di
tiap shot raksasa; proporsi dan ciri manusiawi sama dengan model sheet
+ keyframe lolos; rubrik terlihat-AI delapan aspek
(`realisme-sinematik` Bagian 8) tanpa FATAL;
kaki raksasa berhubungan masuk akal dengan tanah/pematang/air (tidak
melayang, tidak menembus); petani sama orang, sama kostum, ukurannya
konsisten terhadap gubuk; lanskap tidak berpindah; kabut memisahkan lapis
tanpa menelan shot kunci; gerak raksasa lambat bermassa dengan reaksi
lingkungan yang menyusul; sawah hidup (air, padi, burung); hook 3 detik
membuka pertanyaan; payoff terlihat; akhir sesuai janji; tidak ada teks
liar, logo, watermark; durasi dan resolusi terverifikasi ffprobe;
loudness final sesuai AGENTS.md.

Keputusan: cacat skala, identitas manusia raksasa, terlihat-AI,
kaki-tanah, dan ip adalah
FATAL, retake dengan penyederhanaan **satu variabel** (tambah pembanding
skala, kunci kamera, kurangi gerak raksasa, perjelas siluet dari kabut,
ganti gestur rumit jadi gestur tunggal). Jangan mengulang prompt gagal
yang sama persis dan jangan menambah kata sifat sebagai perbaikan.
Cacat mayor yang diterima wajib tertulis satu per satu di laporan sebagai
LOLOS DENGAN PERINGATAN; tidak ada mayor yang disembunyikan.

## 9. Risiko generator dan mitigasi

- **Proporsi melayang.** Tinggi raksasa berubah antar-shot karena model
  tidak punya ingatan skala. Mitigasi: panel skala di sheet, pembanding
  tetap di tiap prompt, proporsi angka di manifest, QC shot kunci
  berdampingan sebelum batch lanjut.
- **Kaki menembus tanah atau melayang.** Kaki raksasa adalah titik kontak
  skala tersulit. Mitigasi: kaki di pematang/air dangkal dengan riak dan
  bayangan kontak tertulis, gerak langkah sedikit dan lambat, shot kaki
  khusus hanya bila pilot membuktikan aman.
- **Skala berubah antar-shot.** Raksasa menyusut saat kamera dekat.
  Mitigasi: batasi variasi jarak kamera per klip, kunci posisi gubuk/pohon
  sebagai jangkar, cut hanya sesudah skala terbaca ulang di shot lebar.
- **Manusia raksasa berubah wajah/kulit/pakaian, atau terbaca patung
  CGI.** Mitigasi: ciri manusiawi stabil sedikit, negative anti-CGI
  verbatim `realisme-sinematik` Bagian 5, keyframe lolos sebelum
  video,
  sheet referensi sama untuk semua klip, hindari close-up wajah raksasa
  sebelum pilot membuktikan konsistensi.
- **Kabut menelan payoff atau hilang total.** Mitigasi: keadaan kabut
  masuk/keluar ditulis per klip, pengungkapan penuh dirancang di kabut
  menipis, bukan kabut tebal.
- **Petani berlipat atau berubah.** Mitigasi: jumlah manusia terkunci di
  manifest, kostum kontras sawah, petani tidak masuk frame raksasa tanpa
  posisi tertulis.
- **Sawah jadi lukisan beku.** Mitigasi: gerak air dan padi ditulis
  eksplisit per beat, suara alam mengikuti gambar, bukan ambient generik.
- **Raksasa terbaca monster/patung.** Mitigasi: desain manusia biasa
  Bagian 4 dan larangan material makhluk adalah bagian brief/sheet/
  prompt, bukan harapan; gestur lembut dan reaksi petani yang
  menenangkan terlihat di frame, mata dan postur tenang manusia
  dikunci di sheet, tidak ada geraman, aura, atau serangan sebagai hook.

## 10. Contoh pilot 27–45 detik (tokoh orisinal)

Contoh bentuk, bukan canon wajib: "Penjaga Pematang" — manusia
Indonesia orisinal ±45 tahun berskala sangat besar (sekitar delapan
kali tinggi gubuk), kemeja biru pudar berlengan digulung, handuk kecil
di bahu, uban pelipis kiri, kaki telanjang berdebu lumpur kering;
petani kecil bercaping dengan keranjang bibit, sawah hijau berkabut
pagi, gubuk dan tiga kelapa sebagai jangkar skala. Keyframe klip
gestur lolos mata pemilik lebih dulu; prompt image-to-video hanya
gerak langkah/telapak lambat bermassa, tanpa dialog native. Durasi target 36 detik, empat klip 10 detik diringkas di
edit, atau tiga klip penuh plus napas akhir.

- **0–3 dtk (hook):** petani menanam, bayangan sebesar bukit melintasi
  petak melawan arah awan, burung berhenti. `curiosity_gap` terbuka.
- **3–10 dtk (tanda):** kabut di ujung sawah bergerak, siluet kaki raksasa
  sebesar gubuk melangkah lambat di pematang jauh, riak air menyusul.
  Petani berhenti, memegang caping.
- **10–20 dtk (ungkap):** kabut menipis, raksasa penuh terbaca terhadap
  kelapa dan gubuk; ia tidak mendekati petani, melainkan duduk di tepi
  sawah menghadap luapan air yang naik.
- **20–30 dtk (gestur):** telapak raksasa menahan luapan agar petak bibit
  tidak terendam; petani, sesudah jeda takut, melanjutkan menanam di
  bawah naungan bayangannya. `reward_payoff` dibayar di frame.
- **30–36 dtk (akhir damai):** air surut, pagi jernih, petani menunduk
  kecil; raksasa bangkit lambat, kembali jadi bayangan di kabut.
  `comment_trigger` di caption, bukan di dialog.

Pilot yang digenerate pertama bukan klip pembuka, melainkan klip
20–30 detik: gestur telapak, skala penuh, petani dalam frame yang sama —
risiko terbesar genre ini dalam satu klip.

## 11. Batas verifikasi

Belum terverifikasi di generator kita sampai pilot dinilai pemilik:
manusia berskala raksasa yang dinyatakan pemilik tidak terlihat AI
(rubrik `realisme-sinematik` Bagian 8), konsistensi proporsi raksasa
antar-shot portrait, kaki raksasa di
pematang/air tanpa menembus, kabut yang menipis terkendali, gestur
telapak lembut tanpa jari berubah jumlah, dan petani kecil yang tetap
sama orang di frame berskala raksasa. Skill ini menaikkan peluang dan
menetapkan gate; ia tidak menjanjikan hasil dan tidak mengklaim setara
referensi mana pun. Bukti lapangan pertama wajib dicatat sebagai
pembaruan bertanggal di bawah bagian ini, dengan vonis pemilik apa adanya,
termasuk bila pilot GAGAL dan aturannya harus diperbaiki di hulu.
