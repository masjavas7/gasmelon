---
name: "realisme-sinematik"
description: "Kemampuan lintas genre mode fotorealistik gasmelon: manusia biasa yang tidak terlihat AI lewat brief realisme, desain manusia biasa berciri stabil, keyframe gambar lolos mata pemilik sebelum video apa pun, image-to-video satu klip satu shot satu gerakan, bahasa kamera saksi nyata, imperfection terkendali, negative anti-CGI verbatim, mode dialog menurut contract/dialog-mode.md, gate QC terlihat-AI delapan aspek, dan ekonomi model/kuota yang gagal semurah mungkin di tahap gambar. Pakai untuk membuat, merevisi, atau menilai klip tokoh fotorealistik genre apa pun yang mengadopsinya (folklore-epik, superhero-sinematik), termasuk manusia berskala raksasa. Jangan pakai untuk memaksa anime, kartun, atau stilisasi disengaja menjadi realistis, dan jangan pakai sebagai izin text-to-video klip tokoh: mode ini melarangnya."
---

# REALISME SINEMATIK — Manusia Biasa, Keyframe Dulu, Jangan Terlihat AI

Skill ini kemampuan lintas genre, bukan genre pack: ia memegang satu
pertanyaan yang menentukan lolos/gagalnya mode fotorealistik — "apakah
ini manusia asli yang difoto/direkam kamera nyata, atau terlihat AI?"
Standar pemilik yang mengikat: tokoh fotorealistik adalah **manusia
biasa yang sangat realistis**; yang membedakannya dari manusia lain
hanya hal yang memang dinyatakan brief (mis. ukurannya yang sangat
besar pada raksasa folklore). Bukan kartun, bukan patung, bukan CGI
hiper-detail. Kata kuncinya: **jangan sampai terlihat AI**.

Kejujuran di depan: realisme tidak bisa dijamin prompt, skill, atau
model mana pun. Prompt hanya menaikkan peluang. Bukti satu-satunya
adalah keyframe gambar yang lolos mata pemilik, lalu satu klip
image-to-video yang lolos mata pemilik. Seluruh alur skill ini dibangun
untuk gagal semurah mungkin — di tahap gambar — sebelum kredit video
terbakar. Pelajaran pilot 2026-12-20 yang melahirkan skill ini: empat
klip text-to-video tanpa keyframe/reference_file melanggar aturan
keyframe-first repo sendiri dan hasilnya sangat terlihat AI; yang
gagal pertama-tama kepatuhan alur, bukan kekurangan kata "realistic".

Satu aturan hanya ditulis utuh di satu skill; di sini dirujuk, tidak
diduplikasi: canon dan sheet di [bible-master](../bible-master/SKILL.md),
cerita dan dialog di [narasi-micro-drama](../narasi-micro-drama/SKILL.md),
shot list di [sutradara-film](../sutradara-film/SKILL.md), manifest dan
prompt render di
[kompilator-narasi-prompt](../kompilator-narasi-prompt/SKILL.md), gerbang
izin generate di
[gerbang-janji-produksi-video](../gerbang-janji-produksi-video/SKILL.md),
gerbang audio di [gerbang-audio-narasi](../gerbang-audio-narasi/SKILL.md),
finishing dan voiceover di [finishing-film](../finishing-film/SKILL.md),
standar umum di
[standar-produksi-video](../standar-produksi-video/SKILL.md), strategi
perhatian L0 di [attention-war](../../contract/attention-war.md),
routing dan angka resmi di [AGENTS.md](../../AGENTS.md) dan
[rules.yaml](../../contract/rules.yaml). Genre pack yang mengadopsi
mode ini (folklore-epik, superhero-sinematik) merujuk ke sini dan tidak
menduplikasi aturan realisme di pack-nya. Komedi-laga dan
anime-sinematik tidak dipaksa masuk mode ini tanpa keputusan tertulis
pemilik: komedi hidup dari wajah lokal dan dialog, anime memang bukan
realisme.

## Kontrak pemakaian

**Presedensi global (AGENTS.md, identik di semua skill):** (1) keselamatan
dan izin pemilik pada tugas ini; (2) L0 Attention War
(`contract/attention-war.md`): perhatian siapa, hook, friction, distribusi,
analytics — produksi melayani strategi perhatian, bukan sebaliknya;
(3) `AGENTS.md` untuk routing, kuota, izin, berhenti, laporan;
(4) skill genre/episode spesifik, dengan master bible/state episode
sebagai sumber fakta canon; (5) `standar-produksi-video` sebagai standar
umum; (6) lampiran, contoh, dan pelajaran bertanggal. Amendemen menandai
`[DIGANTI: ...]` atau menghapus aturan lama, bukan menumpuk. Canon tokoh:
state episode/master bible menang; tokoh mati tidak dihidupkan kembali
tanpa keputusan eksplisit pemilik tercatat di bible.

- **Kewajiban baca sebelum generate:** agent yang akan menggenerate
  gambar atau video mode fotorealistik wajib membaca aturan repo yang
  berlaku sebelum generate apa pun: `START-HERE.md`,
  `contract/CORE.md`, `contract/dialog-mode.md`, `AGENTS.md`, skill ini utuh, skill
  genre terpilih, dan bagian manifest/checker di
  `kompilator-narasi-prompt`. Generate dari ingatan, ringkasan, atau
  prompt contoh lama tanpa membaca aturan berlaku adalah pelanggaran
  alur, walau hasilnya kebetulan bagus. Bila aturan yang dibaca
  bertentangan setingkat, berhenti dan laporkan ke pemilik.
- **Scope:** brief realisme, desain manusia biasa, keyframe-first,
  bahasa kamera nyata, imperfection terkendali, negative anti-CGI,
  satu klip satu shot satu gerakan, mode dialog per
  contract/dialog-mode.md, gate QC
  terlihat-AI, dan ekonomi model/kuota mode fotorealistik. Di luar
  scope: janji penonton dan mesin cerita genre (milik pack genre),
  penulisan naskah penuh, anatomi manifest, dan finishing — semuanya
  milik skill inti yang dirujuk di atas.
- **Pemicu:** brief menyatakan `realism_mode: fotorealistik`, genre pack
  mengadopsi skill ini, atau pemilik menuntut tokoh "manusia asli /
  sangat realistis / jangan terlihat AI". Mode stilisasi
  (`realism_mode: stilisasi`) tidak memakai gerbang skill ini; anime
  dan kartun tidak dipaksa realistis.
- **Input wajib:** brief genre fase 0, master bible dengan sheet tokoh
  (`bible-master`), dan brief realisme Bagian 1 terjawab tertulis.
  Tanpa brief realisme, tidak ada keyframe yang boleh digenerate.
- **Satuan generate & kuota (satu cara hitung):** klip **10 detik**
  mengikuti satuan repo; kuota maks **6 klip video sukses per instruksi
  pemilik yang mengizinkan generate**, retake sukses menghitung sama,
  gambar diam tidak menghitung kuota video. Ekonomi kredit model
  mengikuti Bagian 9: batas percobaan ditetapkan tertulis sebelum
  generate pertama, bukan sesudah kredit terbakar. Rantai serial/klip
  dependen **tidak diparalelkan**.
- **Berhenti 403/kuota:** generator menolak (403/kuota/wilayah) =
  berhenti, jangan mengulang permintaan yang sama pada giliran yang
  sama, laporkan error persisnya dan pilihan nyata ke pemilik.
- **Keluaran wajib:** brief realisme tertulis, desain manusia + sheet
  fotorealistik terkunci, keyframe per klip berstatus disetujui mata
  pemilik (file + hash + siapa menyetujui + kapan), prompt
  image-to-video hasil render manifest per klip, klip generate nyata,
  vonis QC Bagian 8 per aspek dengan bukti frame, dan laporan format
  AGENTS.md.
- **Larangan mutlak:** text-to-video untuk klip tokoh fotorealistik
  (Bagian 3); generate video dari keyframe yang belum lolos mata
  pemilik; mode dialog di luar tabel contract/dialog-mode.md
  (Bagian 7); desain
  arketipe CGI (patung batu/lumut/akar, mata menyala, aura, zirah
  robot generik, fisika kartun) untuk tokoh yang dinyatakan manusia
  biasa; bahasa pujian penyebab look-AI (perfect, flawless, ultra
  detailed, 8K, masterpiece, hyper realistic, HDR, glass skin, epic
  drone, perfect gimbal) dan frasa kontradiktif dalam satu style
  (photorealistic + cartoon physics/anime-inspired); teks/logo pada
  pakaian tokoh; mengulang prompt yang sama persis sesudah gagal;
  klaim "sudah realistis/tidak terlihat AI" sebelum pemilik
  mengatakannya; substitusi slideshow untuk klip generate.
- **Gerbang lolos/gagal QC:** QC Bagian 8 plus ambang AGENTS.md.
  **GAGAL** = ≥1 aspek FATAL pada rubrik terlihat-AI (kulit plastik,
  mata kosong, jari menyatu, kain patung/teks gibberish, cahaya tanpa
  sumber, gerak morphing, latar lukisan, skala ragu): berhenti di
  tahap itu, perbaiki satu variabel, jangan lanjut membakar kredit.
  **LOLOS** = 0 fatal dan pemilik menyatakan tidak terlihat AI/layak
  digerakkan (keyframe) atau layak dipakai (klip). **LOLOS DENGAN
  PERINGATAN** = 0 fatal + cacat mayor tertulis satu per satu di
  laporan dan diterima pemilik. Vonis akhir "terlihat AI / tidak"
  hanya pemilik; agent QC teknis lebih dulu dengan bukti frame.

## 1. Brief realisme (teks, 0 kredit)

Sebelum gambar apa pun digenerate, lima pertanyaan ini terjawab
tertulis di brief/bible proyek:

1. **Siapa manusianya?** Umur terbaca, pekerjaan/hidupnya, wajah dan
   tubuh manusia biasa seperti apa (Bagian 2).
2. **Seberapa besar terhadap pembanding tetap?** Untuk tokoh berskala
   tidak biasa: angka tetap terhadap pembanding yang selalu hadir
   (gubuk, kelapa, petani, pintu, mobil) dan tidak berubah antar-klip.
   Tokoh skala normal: nyatakan normal, jangan diam-diam membesar
   demi heroik.
3. **Di mana?** Lokasi kerja nyata yang hidup tidak sempurna, bukan
   latar kartu pos: benda, kabel, noda, dan ketidakteraturan yang
   membuktikan tempat itu dipakai manusia.
4. **Cahaya jam berapa, dari mana?** Satu sumber cahaya dinamai
   (matahari pagi dari kiri, lampu warung, langit berawan), arah dan
   kualitasnya konsisten antar-klip.
5. **Kamera siapa?** Satu identitas kamera per episode (Bagian 4):
   HP saksi, dokumenter, atau kamera film — dan kenapa kamera itu ada
   di sana.

Brief yang menjawab dengan kata sifat genre ("raksasa epik berlumut",
"villain berzirah petir") belum brief realisme; tulis ulang sampai
jawabannya manusia, tempat, cahaya, dan kamera yang bisa difoto.

## 2. Desain manusia biasa

Tokoh fotorealistik dirancang sebagai orang yang bisa ditemui, bukan
arketipe:

- **Proporsi dan umur normal.** Sedikit perut, bahu tidak simetris,
  lengan kerja, umur terbaca di wajah dan tangan. Binaragawan
  simetris, wajah patung, dan tubuh superhero untuk tokoh yang
  dinyatakan orang biasa adalah kegagalan desain sebelum prompt
  ditulis.
- **Kulit hidup.** Pori, keringat, belang matahari, kerutan wajar,
  debu/lumpur di tempat yang masuk akal. "Natural skin" sebagai satu
  frasa tidak cukup melawan lima perintah material lain; spesifikkan
  kulit, keringat, dan noda sampai terbaca.
- **Pakaian kain nyata terkunci.** Pakaian yang sama persis antar-klip:
  kerut siku/lutut, jahitan, kancing, noda, keliman bergerak tertinggal
  saat tubuh bergerak. Pakaian adalah ciri stabil, bukan kostum
  fantasi. **Tanpa teks, logo, atau tulisan apa pun pada pakaian** —
  teks generate hampir selalu gibberish dan langsung membocorkan asal
  AI.
- **Ciri manusiawi stabil sedikit tapi khas.** Dua-tiga ciri yang
  selalu sama (kemeja biru pudar + handuk di bahu + uban pelipis kiri;
  topi ember + kemeja kerja lusuh) lebih kuat daripada sepuluh detail
  yang berubah tiap render. Ciri wajib orisinal; kombinasi ciri yang
  merupakan sidik jari IP terkenal (siluet + warna + aura) tertolak di
  meja desain lewat gate IP visual pra-generate, bukan sesudah kredit
  terpakai — deklarasi `ip_status` administratif bukan pemeriksaan
  visual.
- **Setiap tokoh yang muncul wajib aset.** Apa pun muncul dua cut atau
  lebih — termasuk rival dan villain — wajib sheet/reference gambar
  sendiri di bible (`bible-master`). Tokoh tanpa aset dikarang model
  menjadi bentuk generik terdekat: tinju tanpa tubuh, robot zirah,
  siluet raksasa kedua. Villain mode realisme adalah manusiawi dan
  beraset sendiri, bukan robot CGI generik, kecuali bible menetapkan
  tokoh itu memang bukan manusia dan pemilik menyetujuinya tertulis.
- **Satu-satunya hal tidak wajar adalah yang dinyatakan brief.**
  Raksasa folklore: hanya skalanya. Orang biasa superhero: hanya
  keberaniannya. Semua hal lain wajar membosankan — di situlah daya
  tariknya.

## 3. Keyframe-first: gate mata pemilik sebelum video

Urutan baku mode fotorealistik, tidak dilompati:

1. **Character sheet** manusia Bagian 2 terkunci di bible.
2. **Keyframe gambar fotorealistik** per klip, dibuat lewat
   `still-keyframe-storyboard` (keputusan shot, skala terukur
   berbatas tubuh, audit foreground, QC uji ukur): satu gambar adalah
   frame pertama persis klipnya, bukan poster. Keyframe membekukan
   momen **sebelum** aksi utama, sehingga prompt video tinggal
   menggerakkannya. Variasi dan kegagalan ditampung di tahap gambar
   yang murah ini.
3. **Gate mata pemilik.** Keyframe dinilai rubrik Bagian 8 (aspek gerak
   dilewati). Belum lolos = video tidak digenerate, titik. Keyframe
   lolos dikunci ber-ID: file + sha256 + `approved_by` pemilik +
   tanggal persetujuan tercatat di manifest/bible. Shot berikutnya
   memakai keyframe/sheet lolos sebagai referensi gambar; dukungan
   image reference/ingredients di akun pemilik diverifikasi di UI
   generator, tidak diasumsikan.
4. **Image-to-video** dari keyframe lolos itu (Bagian 6).

**Larangan text-to-video:** klip tokoh fotorealistik tidak boleh
digenerate text-to-video. Tanpa referensi gambar, identitas, pakaian
lokal, dan skala dikarang model dari prior arketipe terkuatnya —
persis kegagalan pilot. Text-to-video hanya sah di luar mode ini
(stilisasi, atau klip tanpa tokoh yang dinyatakan brief), dan
penyimpangan untuk klip tokoh butuh keputusan tertulis pemilik yang
mencatat risikonya, bukan kebiasaan agent.

## 4. Bahasa kamera nyata

Buang bahasa pujian, ganti bahasa kamera yang bisa diverifikasi frame:

- **Satu identitas kamera per episode**, dipilih di brief realisme:
  `hp_saksi` (HP orang yang kebetulan ada di sana), `dokumenter`
  (kamera dokumenter 35mm, operator berdiri di lokasi), atau `film`
  (kamera film, lensa dan gerak terkendali). Untuk folklore sawah,
  rekomendasi baku dokumenter/HP saksi.
- **Perilaku kamera disebut, bukan dipuji:** lensa spesifik (35mm),
  slight handheld sway, focus breathing, exposure shift wajar, motion
  blur alami, grain halus, langit boleh overexposed, subjek sering
  terpotong frame seperti rekaman saksi sungguhan. Tesnya: "ada yang
  memotret/merekam momen ini" — foreground orang/benda lain, subjek
  berperilaku bukan berpose.
- **Cahaya satu sumber tidak sempurna:** cahaya alami jam yang
  dinamai brief, arah konsisten, contact shadow di tanah/air, warna
  natural tanpa grade iklan; sedikit underexposed lebih manusiawi
  daripada HDR merata.
- **Dilarang bahasa CGI/iklan:** epic drone, sweeping crane, perfect
  gimbal, orbit mulus mengelilingi tokoh, zoom punch, saturasi neon,
  bloom kabut meledak, kontras HDR di mana-mana. Itu tanda tangan
  visual AI, bukan kemewahan.
- **Satu gerakan kamera per klip**, lambat dan sedikit, bermotivasi
  mengikuti aksi. Gerakan bertabrakan menimbulkan jitter/morphing.

## 5. Imperfection terkendali dan negative verbatim

**Imperfection adalah fitur.** Manusia sempurna terbaca boneka.
Pilih satu-dua imperfection per frame dari daftar tetap proyek dan
ulang antar-klip sebagai jangkar kontinuitas: asimetri wajah wajar,
flyaway hair, kulit tidak merata/belang, keringat di dahi/leher,
pakaian lived-in bernoda, subjek berperilaku bukan berpose, foreground
membuktikan ada operator kamera, latar kerja tidak rapi. Imperfection
dipilih dan dicatat (`imperfection_set` di manifest/bible), bukan
diharapkan muncul sendiri dan bukan ditumpuk sampai tokoh terlihat
kotor karikatur.

**Negative anti-CGI baku verbatim** di prompt gambar dan video mode
fotorealistik, disesuaikan seperlunya per genre tanpa mengencerkan
intinya:

```text
No CGI, no 3D render, no cartoon, no anime, no illustration, no
painting, no plastic skin, no waxy skin, no airbrushed beauty filter,
no statue, no stone or wooden body, no superhero physique, no
bodybuilder muscles, no glowing eyes, no aura, no fantasy costume,
no armor, no perfect symmetry, no flawless skin, no studio lighting,
no morphing, no face change, no clothing change, no extra fingers,
no extra people, no text, no watermark, no logo.
```

Negative mengurangi, tidak menghapus: ia bukan pengganti keyframe
lolos dan bukan izin menumpuk perintah positif yang bertentangan
dengannya. Adegan ditulis ulang positif lebih dulu (manusia asli, foto
dokumenter, cahaya nyata), negative pendek menjaga tepinya. Negative
generik identik semua genre tanpa menyesuaikan kegagalan nyata genre
itu (patung, teks pakaian, wajah berubah) adalah peringatan QC prompt.

## 6. Satu klip = satu shot = satu gerakan

- **Satu shot kontinu, tanpa cut di dalam klip.** Cerita dibangun
  rangkaian klip di editing, bukan tiga beat + tiga framing + dialog
  + sembilan fakta dalam satu klip. Beban berlebih membuat geografi
  melompat, tokoh muncul/hilang, dan close-up akhir memaksa wajah —
  titik terlemah generate — tampil paling besar.
- **Satu gerakan utama terbaca per klip**, mulai dan berhenti
  bertahap. Tokoh berskala raksasa bergerak lambat bermassa: inersia
  terlihat, kain/rambut tertinggal, lingkungan bereaksi terlambat
  (riak menyusul langkah, daun bergoyang sesudahnya). Gerak lambat
  bermassa adalah gerak kontinu yang sah, bukan pose diam. Manusia
  kecil dalam frame cukup satu gestur kecil.
- **Prompt image-to-video hanya gerak.** Identitas dikunci gambar
  keyframe; prompt menyebut gerakan utama, reaksi lingkungan
  terlambat, gerak kamera, dan ambience — tanpa mendeskripsikan ulang
  tokoh/pakaian/lokasi secara panjang dan tanpa lembar spesifikasi
  beat/persen/fakta. Prompt video yang panjangnya menyaingi prompt
  gambar adalah tanda alur terbalik.
- **Akhir klip di tengah gerak lambat** agar cut terasa mengalir dan
  state akhir bisa diwarisi klip berikut.
- **Efek bukan kewajiban tiap klip.** Partikel/ledakan/petir paling
  mudah dikenali sebagai generate dan memakan anggaran gerak sehingga
  gerak manusia kaku/melar/membeku. Momen manusia biasa tanpa efek
  adalah pembuktian standar realisme; efek hanya bila cerita
  menuntutnya dan batas kuasanya tertulis di bible genre.

## 7. Mode dialog: contract/dialog-mode.md yang menentukan

Mode dialog (native|voiceover|hybrid) ditentukan tabel keputusan
[contract/dialog-mode.md](../../contract/dialog-mode.md), bukan
skill ini. Default aman fotorealistik = voiceover; native hanya
sesudah pilot dialog tersulit lulus transkrip kata-per-kata +
face-to-face + speaker lock. Alasan kehati-hatian: bibir + suara
native adalah sumber terlihat-AI terbesar dan memaksa model membagi
perhatian dari gerak dan identitas. Bila mode terpilih voiceover:

- **Voiceover off-screen di finishing** (`finishing-film`): narasi/
  dialog direkam/digenerate terpisah, ambience generator menjadi bed
  di bawahnya, subtitle mengikuti voiceover terucap.
- Tokoh dalam frame **tidak berbicara**: mulut tertutup, bernapas,
  menoleh, bergestur. Raksasa folklore tidak berdialog; komunikasinya
  gestur, jeda, dan skala.
- Bila dialog manusia memang dibutuhkan cerita, pembicara di luar
  frame atau membelakangi kamera, dan suaranya tetap jalur voiceover
  finishing — bukan bibir generate yang mengejar kata.
- Native/hybrid hanya lewat bukti pilot di contract/dialog-mode.md
  (+ anggaran timing dialog kompilator lolos checker + face-to-face).
  Keputusan tertulis pemilik tanpa bukti pilot hanya forced-pass
  berlabel deviasi tercatat di manifest, bukan lolos bersih.
  Suara ganda (native + narator tempelan) dilarang; TTS hanya klip
  terbukti kosong/salah kata + exception pemilik di `audio_ledger`.

## 8. Gate QC "terlihat AI?" — delapan aspek

Cara menilai: frame beku zoom 100% wajah/tangan **dan** putar dua kali
(normal + lambat). Pertanyaan penentu tiap aspek: *"Kalau ini
foto/video HP orang desa, apa yang janggal?"* Agent QC teknis pertama
per aspek dengan bukti frame; **vonis "terlihat AI / tidak" hanya
pemilik** — agent tidak menyatakan "sudah realistis" sebelum pemilik
mengatakannya. Satu aspek FATAL = GAGAL, tidak dirata-rata dengan
aspek yang bagus.

| Aspek | LOLOS bila | GAGAL (FATAL) bila |
|---|---|---|
| Kulit | Pori, keringat, belang matahari, kerutan wajar; tekstur berubah kena cahaya | Mulus merata, plastik/lilin, beauty-filter, kilau seragam |
| Mata & wajah | Asimetris wajar, tatapan berarah jelas, kedip normal, gigi tidak sempurna | Mata kosong/kaca, tatapan meleset, wajah simetris patung, senyum iklan |
| Tangan & jari | 5 jari, sendi/kuku masuk akal, gestur wajar | Jari lebih/kurang/menyatu, berubah bentuk antar-frame |
| Pakaian | Kerut mengikuti gerak, noda/jahitan/kancing stabil, kain tertinggal saat bergerak | Kain karet/patung, pola berubah, detail berganti antar-frame, teks gibberish |
| Cahaya & bayangan | Satu matahari/sumber jelas, contact shadow di tanah/air, langit boleh overexposed | Cahaya dari mana-mana, melayang tanpa bayangan kontak, glow tepi tubuh |
| Gerak | Lambat bermassa untuk skala besar, mulai-berhenti bertahap, lingkungan bereaksi terlambat | Gerak manusia normal diperbesar, meluncur, morphing, kaki menembus tanah/pematang |
| Latar | Tempat hidup tidak sempurna: pematang miring, kabel, gubuk nyata, air keruh | Lukisan/poster, pola tile game, latar membeku |
| Skala | 2 detik penonton paham seberapa besar vs pembanding tetap; proporsi tetap | Skala ragu, menyusut/membesar tengah klip, pembanding hilang |

Urutan perbaikan bila gagal, murah dulu: gagal keyframe → redo
keyframe satu variabel berubah (variabel pertama biasanya jarak kamera
lebih jauh/wajah lebih kecil, atau cahaya lebih miring/berawan — bukan
menambah kata sifat), video tidak digenerate; keyframe lolos tapi
gerak gagal → sederhanakan prompt gerak, retake model sama; gagal
aspek sama di kedua model yang dicoba → batas model saat ini, berhenti
dan laporkan, tawarkan penyederhanaan shot. Batas putaran tiap tahap
ditetapkan di depan (Bagian 9). **Jangan membakar kredit mengulang
prompt yang sama.**

## 9. Ekonomi model dan kuota

- **Gagal di tahap termurah.** Urutan belanja selalu: brief teks
  (0 kredit) → keyframe gambar → satu klip image-to-video pembuktian
  → batch. Tidak ada model video, semahal apa pun, dari keyframe yang
  belum lolos mata pemilik.
- **Batas percobaan tertulis sebelum generate:** jumlah generate
  keyframe maks, jumlah generate video maks, dan plafon kredit tahap
  itu dinyatakan di dry-run (`gerbang-janji-produksi-video`) dan
  disetujui pemilik. Mencapai batas tanpa lolos = berhenti dan
  laporkan aspek gagal terbanyak + pilihan nyata (ubah variabel,
  sederhanakan shot, tunggu model lebih baik, atau stilisasi disengaja
  rapi) — bukan diam-diam menambah percobaan.
- **Satu variabel berubah per percobaan.** Mengubah lima hal sekaligus
  membuat kegagalan berikutnya tidak mengajarkan apa-apa. Prompt yang
  sama persis tidak pernah diulang sesudah gagal; yang diubah
  staging/variabelnya, dicatat di attempt manifest.
- **Pilihan model berbasis bukti, bukan harga atau gengsi:** keyframe
  lolos yang sama digerakkan model murah vs model lebih mahal
  berdampingan satu kali sebelum memutuskan default proyek. Model
  murah untuk iterasi/massal bila lolos mata pemilik; model mahal
  hanya shot kunci dan hanya bila terbukti terasa beda. Harga kredit
  model dibaca dari UI generator akun pemilik dan dicatat apa adanya;
  angka yang belum terverifikasi tidak dianggarkan.
- **Kuota repo tetap berlaku:** maks 6 klip video sukses per instruksi
  pemilik, pilot dan retake sukses terhitung, still tidak. Batas
  kredit tahap uji yang lebih ketat dari kuota menang atas kuota.
- **Pustaka bukti:** setiap prompt disimpan berpasangan hasil + model
  + verdict mata pemilik + tell kegagalannya (aspek Bagian 8 yang
  gagal). Realisme yang bisa diulang lahir dari proses tercatat, bukan
  dari prompt yang diingat-ingat.

## 10. Fase step by step mode fotorealistik

Fase repo 0–10 tidak dilompati; skill ini menetapkan gerbang realisme
di fase pemiliknya. Kegagalan kembali ke fase pemiliknya.

| Fase | Gerbang realisme | Syarat lanjut |
|---|---|---|
| 0 Brief | Brief realisme Bagian 1 terjawab; `realism_mode: fotorealistik` dinyatakan | Lima pertanyaan tertulis, bukan kata sifat genre |
| 1 Bible | Desain manusia Bagian 2 + sheet fotorealistik terkunci (`bible-master`) | Ciri stabil + pakaian terkunci; gate IP visual lolos |
| 2 Naskah | Mode dialog diputuskan contract/dialog-mode.md | `dialogue_mode` + fallback per klip di manifest |
| 3 Shot list | Satu klip satu shot satu gerakan; pembanding skala per shot | Gerakan utama tertulis per klip |
| 4 Manifest | Manifest + prompt render lolos checker (`kompilator-narasi-prompt`) | Keyframe per klip terdaftar; T2V tokoh tertolak |
| 5 Pilot | Keyframe risiko terbesar lolos mata pemilik, lalu 1 klip I2V pembuktian | Vonis pemilik; gagal = berhenti di tahap itu |
| 6 Generate | Batch dalam kuota + batas kredit tertulis | Rantai dependen tidak paralel; state diwarisi |
| 7 QC mentah | Rubrik delapan aspek Bagian 8 per klip | 0 FATAL; mayor tertulis; retake satu variabel |
| 8 Finishing | Jalur audio sesuai `audio_ledger` (satu jalur/klip, tanpa suara ganda) | Audio gate lolos; loudness sesuai AGENTS.md |
| 9 QC final | Rubrik Bagian 8 di file final + vonis pemilik | Pemilik menyatakan tidak terlihat AI |
| 10 Posting | Paket posting jujur, thumbnail dari frame nyata | Tidak menjanjikan realisme yang tidak ada di isi |

## 11. Risiko generator dan mitigasi

- **Wajah plastik/simetris.** Mitigasi: imperfection terkendali,
  cahaya miring tidak sempurna, jarak kamera lebih jauh sebelum
  menambah kata sifat; close-up wajah hanya sesudah keyframe medium
  membuktikan kulit dan mata.
- **Identitas bergeser antar-frame/klip.** Mitigasi: keyframe lolos
  sebagai referensi gambar, prompt video hanya gerak, ciri stabil
  sedikit, satu gerakan kamera; wajah berubah = FATAL, bukan mayor.
- **Tangan/jari menyatu.** Mitigasi: gestur sederhana, tangan memegang
  benda besar, hindari tangan dekat kamera sebelum pilot membuktikan
  aman; jumlah jari diperiksa frame beku.
- **Pakaian lokal salah wujud** (sarung jadi celana, peci jadi ikat
  kepala). Mitigasi: sheet/keyframe bergambar pakaian persisnya;
  deskripsi teks saja tidak cukup untuk benda lokal yang tidak dikenal
  model global.
- **Teks gibberish di pakaian/properti.** Mitigasi: larangan teks
  pakaian Bagian 2 + negative verbatim; teks terbaca hanya dari
  finishing (subtitle/kredit), bukan generate.
- **Skala melayang/menyusut.** Mitigasi: pembanding tetap di tiap
  frame, angka skala brief tidak berubah, contact shadow dan reaksi
  lingkungan terlambat, QC shot kunci berdampingan sebelum batch.
- **Tokoh tanpa aset dikarang model.** Mitigasi: element matrix —
  semua yang muncul berulang wajib gambar referensi, termasuk rival/
  villain dan prop skala.
- **Latar kartu pos CGI.** Mitigasi: lokasi kerja tidak sempurna,
  cahaya satu sumber, warna natural, langit overexposed; saturasi dan
  bloom ditolak di keyframe, bukan diperbaiki grade.

## 12. Batas verifikasi

Belum terverifikasi sampai keyframe dan klip pembuktian dinilai
pemilik: apakah model gambar/video di akun pemilik saat ini sanggup
menghasilkan manusia biasa (termasuk berskala raksasa) yang dinyatakan
pemilik tidak terlihat AI, dukungan image reference/ingredients di UI
generatornya, dan harga kredit tiap model di akun itu. Skill ini
menaikkan peluang, menetapkan gerbang, dan membuat kegagalan murah
serta terukur; ia tidak menjanjikan hasil tidak-terlihat-AI dan tidak
mengklaim setara referensi mana pun. Bukti lapangan pertama — termasuk
bila GAGAL — wajib dicatat sebagai pembaruan bertanggal di bawah bagian
ini dengan vonis pemilik apa adanya, dan aturannya diperbaiki di hulu,
bukan ditambal kata sifat.

## Efek tempur bukan tempelan game (v1.17.0)

Efek energi/lengan elastis/aura di jalur fotorealistik
wajib membumi: cahaya efek memantul kulit, pakaian, dan
tanah; debu, kerikil, dan angin bereaksi; kamera bergetar
halus; motion blur; efek berkedip dan tidak sempurna.
Lengan karet adalah kulit manusia yang meregang dengan
urat, keringat, berat, dan bayangan — bukan kartun.
Keyframe tempur dokumenter, bukan wow bersih. Gate
`vfx_realism` di checker; lihat pelajaran
`docs/PELAJARAN-2026-12-20-EFEK-TEMPELAN-GAME-DIALOG-MENGHENTIKAN-TEMPUR.md`.

## Talking-host opini tidak terasa AI (v1.31.0)

Host opini hasil generate wajib berbicara native ke kamera:
selfie HP vertikal jarak satu lengan, ruangan asli tidak
sempurna, cahaya jendela satu arah, kulit berpori, kedip,
napas, gerakan kepala kecil, handheld goyang halus. Tanpa
studio polos, papan raksasa, teks pakaian, kulit plastik,
atau senyum iklan. Satu klip satu kalimat, jump cut antar
klip, sisipan foto asli ber-kredit. Pilot dialog tersulit
lulus transkrip dan sinkron mulut sebelum batch; vonis
tidak terlihat AI hanya dari pemilik/penonton awam.
