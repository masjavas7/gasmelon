---
name: "tempur-sinematik"
description: "Skill prompting adegan tempur/berkelahi video AI ala keluarga Seedance/Kling, diadopsi ke generator sendiri: klip 10 detik, koreografi rantai keadaan serangan-tangkisan-reaksi, geografi garis aksi, logika tempur per petarung, beat bertimestamp, dialog nyambung sebab-akibat di luar kontak, audio per dampak, realisme lingkungan dan reaksi orang sekitar, QC frame kontak fatal. Pakai untuk membuat, merevisi, atau menilai adegan berkelahi, duel bela diri, satu lawan banyak, atau micro-drama aksi. Jangan pakai untuk gerak sama persis dari driving video (pakai motion-control-referensi), dialog drama tanpa aksi (pakai micro-drama-sinematik), atau menyalin tokoh/dialog/aset video referensi orang."
---

# TEMPUR SINEMATIK — Prompting Berkelahi ala Seedance/Kling di Generator Sendiri

Skill ini hasil adopsi pola dari riset 2026-12-17: dokumentasi resmi
Seedance (ByteDance/BytePlus/Dreamina) dan Kling (Kuaishou), repo
prompting tempur publik, panduan resmi Veo/Sora/Runway, sinematografi
koreografi film, dan bedah satu video referensi Facebook (reel Eddy
Setia, caption Wizstar AI). Yang diambil adalah **mekaniknya**, bukan
sintaks platform, bukan tokoh/dialog/aset referensi. Sintaks khas
Seedance (`{} <> () []`, @Image) dan Kling (@Element, Omni Reference,
Motion Brush) tidak diasumsikan dipahami generator kita; pemisahan
informasinya yang diadopsi. Sumber kunci dicantumkan di Bagian 10;
pola ditulis ulang dengan kata sendiri, prompt koleksi tidak disalin.

## Kontrak pemakaian

**Presedensi global (AGENTS.md Bagian 0, identik di semua skill):** (1) keselamatan dan izin pemilik pada tugas ini; (2) `AGENTS.md` untuk perilaku agent; (3) skill genre/episode spesifik, dengan master bible/state episode sebagai sumber fakta canon; (4) `standar-produksi-video` sebagai standar umum; (5) lampiran, contoh, dan pelajaran bertanggal. Amendemen menandai `[DIGANTI: ...]` atau menghapus aturan lama, bukan menumpuk. Canon tokoh: state episode/master bible menang; tokoh mati tidak dihidupkan kembali tanpa keputusan eksplisit pemilik tercatat di bible.

- **Scope:** koreografi dan prompting adegan tempur klip 10 detik.
  Cerita/dialog kanonik milik `narasi-micro-drama`/`serial-pahlawan`
  (di sini hanya ringkasan operasional: larangan "Antre. Satu-satu."
  + variannya, uji 5 pintu, tempur bercerita); manifest/checker milik
  `kompilator-narasi-prompt`; shot episode milik `sutradara-film`.
  Tokoh/senjata khas serial di bawah adalah lampiran serial: canon
  hanya di dalam serial itu dan mengikuti master bible, opsional di
  luar serial. Lingkungan pemilik (path/alat lokal) lampiran opsional,
  bukan hukum.

- **Pemicu:** adegan berkelahi, duel, bela diri, satu lawan banyak,
  aksi tempur dalam micro-drama/film pendek AI.
- **Input wajib:** bible tokoh (master bible sheet bila seri), arena,
  siapa unggul dan harga kemenangannya, dialog bila ada.
- **Satuan generate & kuota (satu cara hitung):** klip **10 detik**.
  Kuota maks **6 klip video sukses per instruksi pemilik yang mengizinkan generate**; retake yang
  sukses menghitung kuota yang sama, generate gagal/ditolak tidak.
  Rantai serial/klip dependen **tidak diparalelkan**: klip berikut
  menunggu induknya lolos QC dan state nyatanya terkunci; hanya
  persiapan independen yang boleh paralel.
- **Berhenti 403/kuota:** generator menolak (403/kuota/wilayah) =
  berhenti, jangan mengulang permintaan yang sama pada giliran yang
  sama, laporkan error persisnya dan pilihan nyata ke pemilik.
- **Format:** rasio mengikuti `project.format.aspect_ratio` manifest
  (mis. serial 4:5); 9:16 hanya bila manifest kosong. Geometri
  Bagian 4 berlaku untuk format portrait (tinggi > lebar); format
  landscape memakai diagonal horizontal cerminnya. Jurus lebar
  horizontal diterjemahkan ke geometri format terpilih, bukan
  dipotong paksa.
- **Keluaran wajib:** bible adegan tempur (tokoh, arena, kuasa, pose
  awal/akhir), manifest beat lolos checker + prompt hasil render
  per klip anatomi Bagian 3 (lewat `kompilator-narasi-prompt`;
  state masuk/keluar dan jumlah penyerang terkunci di manifest),
  pilot satu klip pertukaran risiko terbesar, klip generate nyata,
  QC frame kontak Bagian 7, final terakit bila episode, laporan
  format AGENTS.md. Deep focus tempur menang atas shallow genre
  lain; kamera mengikuti tabel mode Bagian 1 (bukan selalu locked).
  Still geografi duel disiapkan sebelum generate untuk pertukaran
  rawan. **Pilot** = klip risiko terbesar (kontak/dialog/state
  tersulit), bukan klip pertama yang mudah; pilot gagal sistemik =
  batch berhenti sampai manifest/prompt diperbaiki.
- **Larangan mutlak:** menyalin tokoh, kostum khas, dialog, watermark,
  atau beat persis video orang; gore/darah sebagai payoff; klaim
  setara referensi sebelum pemilik menilai pilot; mengulang generate
  yang ditolak 403/kuota pada giliran yang sama; substitusi slideshow
  untuk klip tempur generate.
- **Gerbang lolos/gagal QC:** QC Bagian 7 plus ambang AGENTS.md
  Bagian 5. **Gagal** = ≥1 cacat FATAL (kontak, anatomi, identitas,
  jumlah tokoh, sisi layar pada frame impact, dialog tertimpa
  kontak, kerumunan cuek): retake penyederhanaan satu variabel.
  **Lolos** = 0 fatal; **lolos dengan peringatan** = 0 fatal +
  cacat mayor tertulis satu per satu di laporan. Vonis akhir
  "lolos/setara referensi" hanya pemilik.

## 1. Hukum tempur (tidak bisa ditawar)

### Mode tempur: dipilih SATU per klip, ditulis di manifest `mode`

Mode terpilih mengalahkan hukum umum yang bertentangan dengannya;
hukum kontak/dialog/skala/identitas tidak pernah kalah oleh mode.
Bila pemilik tidak menyebut mode: `duel` untuk 1 lawan 1,
`keroyokan` untuk 1 lawan banyak dalam episode serial.

| Mode | Pertukaran tuntas/klip 10 dtk | Beat manifest | Kamera (angka, bukan kata sifat) | Dialog |
|---|---|---|---|---|
| `duel` (default 1v1) | 1 | 3–4 | locked atau tracking/orbit ≤15°/klip | 1–2 baris di jeda napas |
| `cepat` | 4–6 | 5–6 | whip-pan hanya mengikuti badan terlempar; cut pada dampak | lihat status mode cepat di bawah |
| `keroyokan` (default 1 lawan banyak) | 3 panjang (rantai kontak beruntun di dalamnya) | 3–6 | satu take orbit 60–90°/klip sambil tracking | 1–2 baris sambil bergerak tanpa kontak |
| `blockbuster` | ≥1, shot wide–tight 4–5 | 4–6 | orbit 30–45° saat lemparan; whip hanya bumbu ≤1/klip | 1–2 baris di jeda napas |
| `gang`/`tempur`/`fight` (label lama) | ≥3 | 5–6 | mengikuti `keroyokan` | 1–2 baris di jeda napas |

Medium-wide badan penuh adalah baku **beat kontak**, bukan seluruh
klip: beat dialog boleh medium-close, beat geografi extreme-wide,
sesuai kuota shot `sutradara-film` dan `scale_pct` manifest.

### Definisi operasional (makna tunggal, dipakai checker + QC)

- **Kontak:** frame saat anggota tubuh/senjata menyentuh tubuh/guard
  lawan; jendela kontak = detik kontak ±0,2 dtk, ditulis
  `beats[].contact_at_sec[]`. Near-miss = serangan lewat ≤sejengkal
  dari target dengan reaksi menghindar terlihat, tanpa sentuhan.
- **Pertukaran tuntas:** serangan → kontak/near-miss → reaksi →
  posisi baru, selesai ≤2,2 dtk (mode keroyokan: 3 pertukaran
  panjang 3–3,5 dtk yang masing-masing berisi rantai kontak).
  Jumlahnya ditulis `beats[].exchanges`; beat tanpa kontak/
  near-miss `exchanges: 0` dan tidak dihitung pertukaran. Beat
  manifest = segmen timestamp, bukan sinonim pertukaran.
- **Dampak terbaca:** kontak dengan reaksi tubuh/properti terlihat
  dalam 1 frame (terdorong, kaki bergeser, kain/debu bergerak).
  **Terbaca** (tokoh): wajah/badan utuh dikenali di frame.
  **Jelas** (peran/pembicara): penonton baru bisa menunjuk siapa
  kawan/lawan dan siapa bicara dalam 1 detik dari gambar+suara.
- **Baris pendek:** baris tempur maks **8 kata** dan estimasi ucap
  maks **2,0 dtk**; baris 9–12 kata hanya klip dialog non-kontak
  dengan jendela ≥2,4 dtk; >12 kata bukan baris pendek.
- **Jeda napas:** jendela tanpa kontak ≥ estimasi baris + 0,3 dtk
  reaksi pendengar, jarak terbuka/senjata menahan, eyeline pembicara
  ke sasaran, mulut pembicara terlihat. Dialog boleh dimulai hanya
  di jeda napas; bergerak melangkah/berputar tanpa kontak BOLEH,
  menangkis/menerima dampak TIDAK. Serangan berikut masuk sesudah
  kata terakhir + reaksi 0,3 dtk, bukan menimpa baris.
- **Info baru:** fakta yang mengubah keputusan klip berikut, ditulis
  format "penonton kini tahu X, karena itu tokoh melakukan Y"
  (`story.new_info`). **Filler:** klip tempur tanpa info baru, atau
  info sama persis klip sebelumnya; maks 1 filler berturut-turut.
- **Loudness:** final target **−14 LUFS, hijau −15..−13, kuning
  −16..−15 dan −13..−12, merah di luar −16..−12, true peak
  ≤−1 dBTP** semua genre; angka −16 LUFS hanya stem musik
  sebelum mix. Klip mentah
  dinormalisasi ke target yang sama sebelum rakit; klip drama tidak
  di bawah −18 LUFS.

1. **Koreografi adalah rantai keadaan, bukan daftar jurus.**
   Posisi awal → siapa menyerang → jalur anggota tubuh → pertahanan
   → titik kontak → reaksi tubuh → pemulihan → posisi akhir. Model
   mengikuti urutan peristiwa, bukan alasan fisiknya; prompt yang
   menyediakan mekaniknya.
2. **Satu klip = satu mode (tabel di atas).** Mode `duel`: satu
   pertukaran utama. Satu penyerang melakukan kontak pada satu
   waktu (maks 2 penyerang kontak dalam jendela 1 dtk yang sama),
   satu teknik per beat, satu gerakan kamera per shot. Lima jurus
   dalam dua detik tanpa mode cepat/keroyokan adalah resep morphing.
3. **Geografi sebelum jurus.** Penonton tahu siapa di mana, jaraknya,
   dan sisi frame masing-masing sebelum pukulan pertama. Garis aksi
   180°: kamera tetap di satu sisi, petarung A selalu sisi yang sama,
   B sisi sebaliknya. Tukar sisi hanya sebagai beat terlihat, lalu
   geografi ditetapkan ulang dengan shot lebar.
4. **Teknik = label gaya sekali + mekanik bagian tubuh.** Nama aliran
   (silat, kung fu, taekwondo, MMA) hanya label; eksekusi diuraikan:
   postur, langkah, anggota yang bergerak, target, kontak, reaksi.
   "Jurus silat cepat" membuat model menebak; "melangkah diagonal,
   menangkis lengan lawan ke luar dengan lengan bawah kiri, menyapu
   pergelangan kaki depan lawan dengan kaki kanan" bisa dirender.
5. **Logika tempur ditulis sebelum jurus.** Per petarung: siapa
   mengontrol jarak, tugas tetap tiap tangan, penggerak serangan
   (rotasi pinggul, putaran bahu, pivot kaki, kompresi lutut).
   Tanpa reset ke kuda-kuda netral di tengah pertukaran; serangan
   berikutnya mulai dari posisi akhir serangan sebelumnya.
6. **Kontak dibuktikan reaksi.** Serangan berhenti di guard/lengan
   penangkis, berat badan penerima terdorong, kaki bergeser, kain
   bergetar, debu terangkat. Tanpa reaksi, pukulan terbaca melayang;
   reaksi mendahului kontak terbaca palsu.
7. **Kamera lebih tenang daripada petarung, per mode.** Angka
   orbit/whip mengikuti tabel mode; di luar itu orbit/whip/shake/
   zoom yang tidak tertulis di manifest dilarang karena menelan
   koreografi dan memicu drift. Kata "cepat/pelan" tanpa angka
   (derajat/detik) tidak sah sebagai instruksi kamera.
8. **Slow motion adalah tanda baca.** Hanya aksen singkat pada satu
   kontak/hindaran, lalu kembali kecepatan normal dinyatakan.
   Slow seluruh klip terasa latihan lambat.
9. **Dialog tidak pernah saat kontak** (definisi kontak/jeda napas
   di atas). Maks 1–2 baris pendek per klip tempur, lulus uji
   5 pintu (pemicu terlihat, sasaran hadir, mengubah keadaan, hanya
   tokoh+momen itu, akibat terlihat; detail kanonik di skill narasi/
   serial). "Antre. Satu-satu." dan variannya dilarang. Pembicara
   berlabel konstan + delivery enum + aksi pengikat; lawan mulut
   tertutup beraktivitas. Bahasa Indonesia ditandai eksplisit.
10. **Frame kontak adalah gerbang fatal.** Cacat anatomi/kontak pada
    momen impact menggagalkan klip walau frame lain bagus.
11. **Lingkungan wajib bereaksi, bukan cuek.** Orang sekitar, hewan,
    kendaraan, dan properti di arena adalah bagian koreografi, bukan
    wallpaper hidup. Warga yang tetap berbelanja/mondar-mandir cuek
    saat perkelahian pecah di depan mata membuat adegan ngaco dan
    tidak realistis walau tempurnya bagus (vonis pemilik 2026-12-17,
    film balai desa). Setiap klip tempur di ruang publik
    wajib mengunci busur reaksi sekitar (Bagian 2.5): sadar →
    terkejut/ketakutan saat kontak pertama → membeku menonton dari
    tepi aman → lega hanya setelah penyerang terduduk/keluar.
    Mengunci posisi kerumunan saja ("ramai di tepi") TIDAK cukup;
    perilaku dan emosinya yang dikunci.

## 2. Pola referensi yang diadopsi (dan yang diperbaiki)

Bedah referensi 2026-12-17 menunjukkan formula yang berulang di video
tempur keluarga Seedance/Kling: tokoh utama tenang melawan
beberapa penyerang, dialog pendek sebelum ledakan aksi, multi-shot
cut per pertukaran, satu pose hero terbaca siluetnya, payoff tenang
seolah tak terjadi apa-apa. Trik konsistensinya: penyerang bertopeng/
wajah tertutup, dialog di mulut yang tak terlihat, cut dan motion
blur menyembunyikan frame kontak.

Yang kita adopsi: struktur pemicu terlihat → dialog sebab → ledakan
akibat → reaksi harga, satu teknik terbaca per 1–2 detik, pose hero
satu per klip, dialog di jeda napas. Ketenangan hero dibuktikan
keputusan dan harga yang dibayar, bukan baris datar template.
Yang kita perbaiki, bukan tiru: jumlah penyerang tidak boleh berubah
antar-shot, senjata yang muncul wajib selesai nasibnya, kontak harus
terbukti reaksi (bukan blur saja), fisika lompatan tidak melayang,
dan tidak ada watermark/teks liar.

## 2.5 Realisme lingkungan & reaksi orang sekitar (wajib ruang publik)

Arena publik yang hidup (pasar, balai desa/toko, warung, terminal,
sekolah, jalan) menaikkan rasa nyata hanya bila lingkungannya
bereaksi seperti manusia sungguhan menyaksikan perkelahian.
Keramaian cuek lebih buruk daripada arena kosong: penonton langsung
membaca adegannya palsu. Aturan ini lahir dari kegagalan nyata
2026-12-17 — enam klip dengan warga "ramai di tepi" ditolak pemilik
karena warga sibuk berbelanja mondar-mandir di tengah pertarungan;
retake dengan busur reaksi di bawah dinyatakan realistis.

**Busur reaksi sekitar (kunci per klip, selaras timestamp beat):**

1. **Sadar (lead-in, sebelum kontak):** aktivitas normal berhenti
   bertahap — kepala menoleh ke sumber ketegangan, langkah tertahan
   di tengah, obrolan putus, wajah cemas. Bukan semua membeku
   serentak seperti patung; reaksi menjalar dari yang terdekat.
2. **Terkejut/ketakutan (kontak pertama):** gasp bersama, tangan
   menutup mulut, mundur selangkah merapat ke tepi aman (teras,
   dinding, balik meja/gerobak), ibu menarik anak ke belakang
   tubuhnya, barang belanjaan/keranjang tetap di tangan atau
   diletakkan tergesa — tidak ada yang lanjut berbelanja, berjalan
   melintasi arena, atau membelakangi pertarungan.
3. **Membeku menonton (pertukaran berlangsung):** semua mata ke
   tengah arena, bisik-bisik tegang, satu-dua pemuda mengangkat HP
   merekam, flinch/gasp kecil di tiap dampak besar atau senjata
   terayun, mundur lagi bila petarung mendekat ke tepi mereka.
   Jumlah orang terkunci dan tidak berubah antar-klip; tidak ada
   yang masuk jalur kontak kecuali beat intervensi tertulis.
4. **Lega (hanya setelah penyerang terduduk, mundur, atau keluar):**
   gumaman lega, tangan turun dari mulut, tepuk kecil, senyum
   gugup, ibu memeluk anak, HP diturunkan. Lega/tepuk tangan di
   tengah pertukaran yang belum selesai = tidak realistis.
5. **Klip penutup/payoff:** kerumunan bertransisi ke keadaan baru
   (antrean terbentuk lagi, warga mendekat hati-hati, pedagang
   membuka lapak) — bukan reset cuek seolah tak terjadi apa-apa.

**Properti & lingkungan ikut bereaksi:** debu/kertas beterbangan di
dampak, kursi/meja bergeser bila tersenggol jalur recoil, barang
jatuh berbunyi, hewan kabur dari arena, kendaraan berhenti atau
menghindar, pintu/tirai bergerak. Properti berbahaya (tabung gas,
kompor, kaca) dikunci tidak disentuh dan kerumunan menjauhinya;
senjata jatuh jauh dari properti berbahaya dan dari kerumunan.

**Audio sekitar mengikuti busur yang sama:** obrolan normal →
hening tegang → gasp kontak pertama → bisik-bisik + suara HP →
gumaman lega. Ambient belanja ceria yang terus berjalan di bawah
pertarungan adalah cacat realisme, sama fatalnya dengan visual cuek.

**Cara mengunci di prompt/manifest:**

- Plate referensi arena harus sudah memuat perilaku reaksinya
  (warga berhenti menonton terkejut di tepi), bukan hanya
  keramaiannya; plate warga cuek menghasilkan klip cuek.
- Geografi manifest menyebut keadaan reaksi, mis. "12 shocked
  watchers at edges", dan constraint menyebut larangannya, mis.
  "crowd shocked, never shops" — bukan sekadar "crowd at edges".
- Beat bertimestamp memuat reaksi sekitar per fase busur di atas,
  diselaraskan ke kontak pertama, dampak terbesar, dan akhir
  pertukaran; reaksi tidak mendahului penyebabnya.
- Arena benar-benar privat/tertutup (gudang kosong, atap, hutan)
  boleh tanpa kerumunan, tetapi ketiadaan orang harus masuk akal
  dari ceritanya dan lingkungan tetap bereaksi (debu, properti).

## 3. Anatomi prompt klip tempur (urutan tetap)

```text
[1 FORMAT+KAMERA] <aspect_ratio manifest>, 10 seconds, <framing beat kontak> full-body
  shot, eye-level, deep focus, <satu gerakan kamera + kecepatan +
  arah + titik akhir>. Both fighters' heads, feet and the floor
  visible with margin.
[2 PERAN REFERENSI] Sheet A menentukan hanya wajah/kostum A; sheet B
  hanya B; plate arena hanya ruang/cahaya. Yang tidak boleh terbawa
  dinyatakan eksplisit.
[3 JANGKAR TOKOH] Exactly ONE A (<label + 2-3 ciri stabil + kostum
  kontras>) always on the LEFT facing RIGHT; exactly ONE B (<ciri>)
  always on the RIGHT facing LEFT. Jarak awal <x langkah>, kaki di
  tanah, guard terangkat, mata terkunci ke lawan. No other people.
[4 ARENA] <permukaan, properti kunci sedikit, cahaya sumber+arah,
  palet 3-5 warna, gaya>. Latar sederhana kontras kostum; tidak ada
  properti besar di tengah arena, tidak ada cermin. Ruang publik:
  kerumunan terkunci jumlahnya di tepi aman dengan busur reaksi
  Bagian 2.5 (sadar → terkejut → membeku menonton → lega), bukan
  keramaian cuek; tengah arena tetap kosong sebagai jalur kontak.
[5 LOGIKA TEMPUR] A: <kontrol jarak, tugas tangan kanan/kiri,
  penggerak tubuh>. B: <...>. Real speed; brief slow motion only at
  <satu kontak>. No reset to neutral stance mid-exchange.
[6 BEAT BERTIMESTAMP]
  0-2s geografi/kuda-kuda (+ dialog pembuka bila ada)
  2-5s serangan pertama + pertahanan + reaksi
  5-8s balasan + reaksi, kuasa bergeser terlihat dari posisi
  8-10s pisah ke jarak aman (+ dialog penutup), pose akhir stabil
  Tiap beat: pelaku bernama, teknik+mekanik, jalur/arah, target,
  respons lawan, bukti kontak, keadaan akhir. Beat kontak pertama,
  dampak terbesar, dan penutup juga memuat reaksi orang sekitar
  fase busur Bagian 2.5 yang selaras timestamp-nya.
[7 AUDIO] Dialogue: - <Nama> (<nada>): "<maks 8 kata, Bahasa
  Indonesia>" / SFX: whoosh ayunan, dampak <permukaan> tepat di
  kontak, kain, langkah di <permukaan>, napas. Ambient noise:
  <spesifik lokasi> mengikuti busur reaksi sekitar (hening tegang,
  gasp, bisik-bisik, lega) — bukan ambient aktivitas normal yang
  terus berjalan cuek di bawah pertarungan. <Tanpa musik / perkusi jarang menipis sebelum
  dampak hero>.
[8 KONTINUITAS+CONSTRAINT] Same faces, hairstyles, costumes, sides
  and arena as the master bible throughout; bodies stay separate,
  anatomy complete, no extra limbs; crowd shocked watching from
  edges, never shops/walks through arena; no subtitles, no text,
  no logo, no watermark.
```

Varian multi-shot rasa Seedance/Kling (3 shot dalam 10 detik: wide
dialog → medium pertukaran → medium reaksi) hanya dipakai setelah
varian satu take lolos pilot. Label, kostum, dan arah hadap diulang
identik di tiap shot; cut sesudah kontak terbaca atau di tengah gerak
meneruskan momentum; kamera tidak menyeberangi sumbu.

## 4. Geometri portrait

Scope: format portrait dari manifest (tinggi > lebar, mis. 4:5,
3:4, 9:16) yang sempit horizontal. Susun petarung **diagonal kedalaman**:
satu lebih dekat kamera di kiri bawah, satu lebih jauh di kanan atas;
serangan bergerak masuk ke kedalaman, bukan menyapu lebar keluar
frame. Badan penuh kepala sampai kaki dengan margin; bila tidak muat
dengan ruang recoil, kurangi jarak gerak dan jumlah beat, jangan
potong kaki atau perbesar close-up. Jurus kaki dan dialog close-up
tidak dipaksa dalam frame yang sama; pisahkan klipnya. Satu lawan
banyak: maks **3 petarung terbaca per frame** dan maks **2 penyerang
melakukan kontak dalam jendela 1 dtk yang sama**; sisanya siluet
latar/di luar frame bergantian masuk. Total penyerang per klip
dikunci di manifest dan tidak berubah antar-shot/klip.

## 5. Pilihan teknik

Aman untuk pilot (siluet jelas, kontak terbatas):
pukulan lurus → slip keluar → pukulan telapak ke bahu; tendangan
depan → blok dua lengan bawah → langkah mundur; sapuan kaki depan →
angkat kaki → kuda-kuda; tangkisan lengan bawah → putar bahu →
dorongan memisahkan jarak. Kontak lengan-ke-lengan, kaki-ke-lengan,
dan near-miss diutamakan; tangkisan yang mengalah mengikuti gaya
terbaca sebagai keahlian.

Hindari sampai pilot stabil: tendangan berputar penuh, split kick
udara, flying knee, grappling lantai, kuncian leher, dua senjata,
tiga penyerang aktif, lompat dari properti, pukulan wajah close-up,
bantingan rumit (satu bantingan = satu klip khusus). Senjata bila ada:
satu, kaku, pegangan dan tangan pemilik dikunci, satu arc gerak, dan
nasibnya selesai di klip yang sama atau dinyatakan terbawa.

## 6. Dialog dan audio tempur

Kontras tenang terikat adegan adalah mesin komedi/drama pola ini:
baris sebab sebelum serangan dan baris akibat sesudah pisah, masing-
masing lulus 5 pintu. Lawan berteriak
boleh, tetapi label pembicara tetap konstan dan tidak tumpang tindih.
Erangan usaha dan napas diarahkan eksplisit agar model tidak mengisi
gumaman kata acak. Suara dibangun per peristiwa: whoosh sebelum →
impact saat kontak sesuai permukaan (tangkisan = tumpul kain/kulit,
badan = thud rendah, tanah = debam+debu) → hembusan penerima →
langkah/kain saat reset. Keputusan musik eksplisit; senyap singkat
sebelum dampak hero adalah alat ritme.

## 7. QC klip tempur (gerbang wajib)

Periksa frame: awal, sebelum kontak, tepat kontak, recoil, pose
akhir — bukan hanya detik ganjil. Lolos bila semua ya:
tepat jumlah tokoh terkunci, tanpa duplikat/anggota tambahan; wajah,
rambut, kostum, aksesori sesuai master bible; sisi layar dan arah
hadap tidak bertukar tanpa beat; kaki berhubungan masuk akal dengan
lantai; tiap serangan punya jalur, target, kontak, reaksi; tangan
tidak menyatu dengan lengan/baju lawan; senjata tetap satu di tangan
pemilik; arena/properti tidak berubah; kamera tidak memotong kaki/
kepala pada momen penting; dialog utuh, pembicara benar, tidak
tertimpa dampak; orang sekitar bereaksi realistis per busur
Bagian 2.5 (berhenti, terkejut/ketakutan, menonton dari tepi,
lega hanya di akhir — warga cuek berbelanja/mondar-mandir di
tengah pertarungan = FATAL realisme, retake); jumlah kerumunan
tetap dan tidak masuk jalur kontak; properti lingkungan bereaksi
masuk akal dan properti berbahaya tidak disentuh; pose akhir jelas dan bisa diwarisi klip berikut;
durasi/resolusi terverifikasi ffprobe; transkrip dialog cocok naskah.

Keputusan: cacat kontak/anatomi/identitas dan cacat realisme
lingkungan (kerumunan cuek) = FATAL, retake dengan
penyederhanaan **satu variabel** (kurangi beat, perbesar jarak, kunci
kamera, ganti grappling jadi tangkisan, pindahkan dialog, ganti
plate arena jadi plate reaksi terkejut + kunci constraint reaksi). Jangan
mengulang prompt gagal yang sama persis dan jangan menambah kata
sifat sebagai perbaikan.

## 8. Alur produksi

Bible adegan (tokoh, arena, kuasa, pose awal/akhir) → manifest +
prompt hasil render anatomi Bagian 3 → `tools/check_prompts.py`
hijau → **pilot klip risiko terbesar** → QC Bagian 7 → batch sesuai
kuota; klip dependen/serial menunggu induk lolos (tidak paralel),
persiapan independen boleh paralel → rakit concat
re-encode, audio ducking di bawah dialog, subtitle mengikuti audio
terucap → QC final loudness/transkrip/frame kontak → paket posting.
Catat tiap klip: prompt, parameter, frame pratinjau, vonis QC, dan
state akhir yang diwarisi.

## 9. Batas verifikasi

Belum terverifikasi di generator kita sampai pilot dinilai pemilik:
kepatuhan timestamp beat, slow-motion ramp satu titik, label
Dialogue/SFX/Ambient, sheet multi-panel saat badan bersilangan,
jumlah kontak aman per 10 detik portrait (usulan awal tiga), dan
dialog Indonesia tepat sebelum serangan. Klaim versi/fitur
Seedance/Kling dari komunitas tidak dijadikan keputusan produksi
tanpa cek sumber resmi. Status pilot pertama (2026-12-17): prompt
final dan sheet tokoh/arena terkunci sudah disiapkan, tetapi generate
ditolak limit video mingguan generator; pilot belum menghasilkan
klip dan belum boleh dinyatakan lolos. Bukti lapangan sesudahnya
(film balai desa, 2026-12-17): tempo master cepat
4–7 aksi terbaca per klip 10 detik dinyatakan oke pemilik;
kerumunan cuek berbelanja dinyatakan ngaco/tidak realistis dan
retake busur reaksi Bagian 2.5 dinyatakan realistis — aturan
reaksi sekitar karena itu naik jadi hukum Bagian 1 butir 11,
bukan saran.

## 10. Sumber pola (dibaca 2026-12-17)

Resmi vendor: panduan prompt Seedance BytePlus/Dreamina
(https://ai.byteplus.com/ark/region:ap-southeast-1/docs/seedance-2-0-prompt-guide,
https://dreamina.capcut.com/seedance/seedance-2-5-prompt), rilis
Seedance ByteDance Seed (https://seed.bytedance.com/en/seedance),
panduan Kling (https://kling.ai/quickstart/text-to-video-prompt-guide,
https://kling.ai/quickstart/klingai-video-3-model-user-guide,
https://kling.ai/quickstart/kling-4-model-user-guide), panduan Veo
(https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1),
Sora (https://developers.openai.com/cookbook/examples/sora/sora2_prompting_guide),
dan Runway (https://help.runwayml.com/hc/en-us/articles/39789879462419-Gen-4-Video-Prompting-Guide).
Repo/komunitas yang polanya diadopsi, bukan teksnya:
LearnPrompt/awesome-seedance, aedev-tools/kling-3-prompting-skill
(lisensi MIT pada file LICENSE), imagineVid/Awesome-wan-3-0-prompts-and-skills,
AtlasCloudAI/awesome-happy-horse-prompts, dan bedah koreografi
Flick (https://flick.art/blog/how-to-choreograph-a-fight-scene-with-ai).
Sinematografi tempur: StudioBinder, Frame.io, No Film School, dan
aturan garis aksi 180 derajat. Lisensi dan status verifikasi tiap
sumber dicatat saat riset; sumber tanpa lisensi jelas hanya diambil
mekanik umumnya.

## Pembaruan 2026-12-17 — MODE AKSI CEPAT (bedah referensi pemilik)

**Status: BERLAKU hanya sebagai mode `cepat`** (tabel mode Bagian 1).
Dialog nol mode ini hanya untuk klip non-episode/iklan; episode
serial tetap wajib rasio dialog tempur bercerita, jadi klip serial
mode `cepat` tetap 1–2 baris di jeda napas.

Referensi dibedah atas perintah pemilik (video Facebook 10,07 dtk,
1280x720): satu jagoan melawan banyak penyerang berpakaian hitam di
lobi hancur. Bukti terukur (scenedetect + beda frame 12 fps):
- 6 shot dalam 10 detik, rata-rata shot 1,7 detik; cut jatuh pada
  dampak/lemparan badan, bukan pada jeda.
- Indeks gerak rata-rata 28,1 (median 28,3), 92% frame bergerak
  tinggi. Pembanding produksi kita: klip penentu duel 8,0 (39%),
  klip hook duel 2,7 (7%). Referensi bergerak ±3,5x klip penentu
  dan ±10x klip hook kita.
- Frame pertama sudah di tengah serangan; tidak ada salam, tidak
  ada dialog, tidak ada pose diam lebih dari ±0,5 detik kecuali
  gag penutup.
- Tiap beat = satu penyerang tumbang/terlempar jauh; badan lawan
  adalah bukti kontak (reaksi dilebihkan: terbang 2–4 meter,
  menabrak perabot/puing, debu dan serpihan beterbangan).
- Kamera ikut bergerak: tracking menyamping, whip-pan mengikuti
  lemparan, push-in cepat saat dampak; bukan locked.
- Lingkungan ikut rusak tiap beat (meja pecah, kaca retak, puing
  bergeser) sehingga kecepatan terbaca walau badan berhenti
  sepersekian detik.

### Aturan mode cepat (dipakai bila pemilik minta "lebih cepat")
1. **Densitas beat naik:** 4–6 pertukaran tuntas per klip 10 detik
   (bukan 1 pertukaran), tiap pertukaran 1,2–2,2 detik dan selalu
   berakhir lawan tumbang/terlempar/keluar frame. Beat tanpa
   akibat fisik dilarang.
2. **Cut internal diizinkan dan wajib** pada dampak: tulis beat
   sebagai shot-shot pendek bertimestamp; cut menyembunyikan
   transisi sulit dan menaikkan tempo tanpa menambah gerak model.
   Garis aksi 180° dan sisi layar tetap dijaga antar-shot.
3. **Kamera bergerak mengikuti energi:** tracking lateral searah
   serangan, whip-pan saat badan terlempar, push-in 0,3 detik pada
   kontak. Locked hanya untuk beat hening yang disengaja.
4. **Mulai di tengah aksi:** frame 0 sudah ada serangan masuk;
   dilarang salam/melingkar/menatap lebih dari 0,5 detik di mode
   ini. Dialog nol hanya klip non-episode/iklan; episode serial
   tetap 1–2 baris pendek di jeda napas (rasio tempur bercerita).
5. **Reaksi dilebihkan terukur:** lawan terlempar 2–4 meter,
   meluncur di lantai, menabrak satu benda yang pecah/bergeser,
   debu/serpihan di udara. Kontak tetap harus terbaca di frame
   kontak (gerbang fatal tidak berubah).
6. **Kata kecepatan wajib di prompt:** "explosive, rapid-fire,
   continuous motion, no pause, full-speed, bodies flying,
   debris in the air" + larangan "no slow motion except one
   0.3s accent, no standing still, no posing".
7. **1 lawan banyak bergelombang** adalah format tercepat:
   penyerang masuk dari dua sisi bergantian, jagoan berputar di
   tengah; jumlah penyerang terkunci dan yang tumbang tetap
   tergeletak terlihat (jangan hilang).
8. **QC tempo terukur (ambang resmi, sama di semua skill):**
   indeks gerak beda-frame (12 fps, skala 160x90) klip tempur
   biasa rata-rata ≥15, klip keroyokan satu-lawan-banyak ≥18,
   dan ≥70%
   frame bergerak tinggi; di bawah itu = retake dengan beat
   dipadatkan, bukan kata sifat ditambah. Angka referensi 28,1
   adalah langit-langit contoh, bukan janji hasil.
9. Mode dipilih **satu per klip** dan ditulis di manifest `mode`
   (tabel Bagian 1); jangan campur dua mode dalam satu klip.

## Pembaruan 2026-12-17 — MODE BLOCKBUSTER HOLLYWOOD (naik kelas dari mode cepat)

**Status: OPSIONAL sebagai mode `blockbuster`**; tidak menggantikan
mode lain dan tidak ditumpuk di atasnya dalam satu klip.

Mode cepat membuat aksi kencang; mode blockbuster membuat aksi kencang
yang terasa MAHAL. Bedanya bukan jumlah pukulan, melainkan ritme,
geografi, cahaya, suara, dan skala. Acuan mekanik (bukan aset):
Mad Max: Fury Road (center-frame, editing sebagai musik visual),
John Wick (wide legible, restraint cut, kontras warna memisahkan
tokoh dari latar), Mission: Impossible (eskalasi berlapis, praktikal),
The Raid (geografi sempit terbaca), 300/Sherlock (speed ramp aksen).

### 1. Ritme: osilasi wide–tight, bukan cepat terus
- Pola shot bergantian: WIDE (geografi: siapa di mana, jarak,
  arah ancaman) → TIGHT/impact frame (rasa pukulan: tinju memenuhi
  frame, wajah, serpihan makro) → WIDE lagi. Maks 4–5 shot tight
  tanpa reset geografi; reset tiap 3–4 detik.
- **Center-frame (Fury Road):** titik aksi penting selalu dekat
  tengah frame antar-cut, mata penonton tidak berburu; inilah yang
  memungkinkan cut sangat cepat tanpa lelah.
- **Eye trace:** arah gerak akhir shot = arah awal shot berikut;
  cut pada vektor gerak yang sama (match on action).
- **Restraint cut (Wick):** sekali per klip, TAHAN shot lebih lama
  (2,5–3,5 dtk) saat jurus terbaik bekerja penuh tanpa cut —
  keberanian tidak memotong adalah tanda mahal; cut cepat terus
  adalah tanda menyembunyikan koreografi lemah.
- **Pacing arc per klip 10 dtk:** 0–2 ledakan pembuka, 2–6
  eskalasi rapat, 6–8,5 puncak terbesar, 8,5–10 release (napas,
  debu jatuh, pose poster). Intensitas maksimum tidak ditahan
  datar; kontras tempo membuat puncak terasa.

### 2. Impact frame sebagai tanda tangan
- Tiap klip wajib 1 impact frame yang bisa jadi poster/thumbnail:
  perspektif dilebihkan (lensa lebar, tinju/kaki besar di
  foreground, kepala lawan tersentak di belakang), motion blur
  searah vektor, serpihan/debu membeku di udara, rim light
  memisahkan siluet.
- Speed ramp hanya di impact frame itu: masuk full-speed →
  0,3 dtk slow → keluar full-speed. Lebih dari satu ramp per klip
  = murahan.

### 3. Kamera & lensa blockbuster
- Bahasa shot terencana: wide master geografi, medium/cowboy
  mekanik badan, close-up dampak/emosi, low angle = kuasa jagoan,
  high/top-down = kerentanan/tata letak, tracking/steadicam =
  aliran kontinu, snap zoom = tanda baca kaget (maks 1 per klip).
- Kamera punya koreografi sendiri: bergerak BERLAWANAN arah
  serangan untuk menambah kecepatan relatif, mengorbit 30–45°
  saat lemparan, push-in saat kontak. Shaky-cam hanya bumbu
  ±2–3 frame saat dampak, bukan gaya utama (era Bourne sudah
  lewat; blockbuster modern = lebar dan terbaca).
- Tulis lensa di prompt: "18-24mm wide-angle for impact frames,
  35mm for masters, deep focus, anamorphic feel, lens flare
  restrained".

### 4. Cahaya, warna, skala produksi
- **Pemisahan tokoh-latar lewat warna/kontras** (Wick): jagoan
  dan lawan beda keluarga warna dari set; latar lebih gelap atau
  lebih terang satu stop dari tokoh; rim/back light wajib di
  impact frame; kabut/debu di udara menangkap cahaya (atmosfer
  = anggaran terlihat).
- **Tiga lapis kedalaman selalu:** foreground (puing/tiang/daun
  lewat dekat kamera), midground aksi, background skala (sawah,
  kota, kerumunan, langit dramatis). Frame datar satu lapis =
  murah, secepat apa pun geraknya.
- **Set ikut hancur berurutan** dan kerusakan menumpuk antar-klip
  (kontinuitas kehancuran dicatat di manifest state), bukan reset.
- Grade akhir di rakit: kontras blockbuster, hitam pekat tapi
  detail bayangan hidup, kulit tetap natural, saturasi selektif
  (aksen warna tokoh dipertahankan, latar diredam).

### 5. Suara blockbuster (setengah kemahalan ada di telinga)
- Impact berlapis lima: sub 30–60 Hz (berat), body 80–250 Hz
  (massa), crack 2–8 kHz (kontak), ekor puing, ruang. Di prompt
  tulis berlapis: "deep sub thump, bone crack transient, debris
  tail, room reverb" — bukan "loud punch".
- **Kontras sebelum dampak:** ambience/musik turun 6–10 dB atau
  hening 0,5 dtk sebelum pukulan terbesar, lalu lepas penuh.
  Keheningan membuat dampak terasa raksasa.
- Musik sebagai metronom aksi: cut dan pukulan jatuh di ketukan;
  satu tema motif pendek berulang (gendang/taiko/taekwondo drum)
  lebih mahal daripada musik generik penuh. Dialog tetap di luar
  kontak; napas dan kain adalah foley wajib.
- Di rakit: loudness final **target -14 LUFS (hijau -15..-13,
  kuning sampai -16..-12), true peak ≤-1 dBTP**
  (angka -16 hanya stem musik sebelum mix), transient dampak tidak
  terpotong limiter; cek sinkron cut-transient ±1 frame.

### 6. Eskalasi & struktur set-piece
- Tangga eskalasi antar-klip: ancaman naik kelas tiap klip
  (tangan kosong → senjata tumpul → lingkungan jadi senjata →
  bos terakhir), bukan pengulangan jumlah. Tiap klip menaikkan
  satu variabel: jumlah, senjata, ketinggian, kecepatan, atau
  taruhan emosi.
- Satu **hero moment** per klip yang hanya bisa dilakukan tokoh
  ini (jurus tanda tangan), ditanam kecil di klip awal, dibayar
  terbesar di klip puncak — sama seperti hukum duel, skala lebih
  besar.
- Previz wajib sebelum batch: storyboard panel per shot (bukan
  per klip) + sound map satu halaman (hit, karakter, keras/
  hening) mengikuti manifest; klip tanpa panel impact = belum
  siap generate.

### 7. Kosakata prompt blockbuster (tempel seperlunya)
"Hollywood blockbuster action cinematography, wide-tight shot
oscillation, center-framed action, impact frame with exaggerated
wide-angle perspective, motion blur, debris frozen in air, rim
light, atmospheric dust, three depth layers, practical
destruction, tracking camera counter-moving against the attack,
speed ramp accent on final impact, deep sub impact sound with
crack transient and debris tail, silence before the biggest hit,
cinematic color contrast, anamorphic feel"
Larangan pendamping: "no shaky-cam chaos, no flat lighting, no
empty background, no slow motion except one accent, no posing".

### 8. QC mode blockbuster (di atas QC mode cepat)
- Indeks gerak ≥15 tempur biasa / ≥18 keroyokan dan ≥70% frame
  tinggi (mode cepat) TETAP,
  ditambah: reset geografi wide ≥1 per 4 detik; ≥1 impact frame
  layak poster per klip; ≥1 restraint shot ≥2,5 dtk per klip;
  tiga lapis kedalaman terlihat di frame contoh; tokoh terpisah
  warna/kontras dari latar; hening/kontras sebelum dampak
  terbesar terdengar; kerusakan set konsisten antar-klip.
- Gagal salah satu = mayor; gagal geografi/kontak = fatal
  (gerbang lama tidak berubah). Klaim "setara blockbuster" hanya
  setelah pemilik menilai; skill ini menaikkan peluang, bukan
  menjanjikan hasil.

## Pembaruan 2026-12-17 — ANTI-KAKU: reverse engineering prompting para master

**Status: BERLAKU semua mode** (tata bahasa gerak), kecuali angka
kamera/pertukaran yang mengikuti tabel mode Bagian 1.

Vonis pemilik: skill bertarung hero masih terasa kaku. Bedah pola
(reverse-engineering) dari para master/suhu koreografi dan prinsip
animasi klasik, diterjemahkan jadi mekanik prompt — bukan meniru
tokoh, dialog, atau adegan film mana pun.

### Diagnosis: kenapa prompt tempur AI terasa kaku

1. **Pose-to-pose tanpa in-between hidup.** Prompt menyebut pose
   akhir tiap beat ("menangkis", "melompat", "mendarat") tetapi
   tidak menyebut perjalanan berat badan di antaranya; model
   melompat pose ke pose seperti manekin.
2. **Semua bagian tubuh mulai dan berhenti serentak.** Kepala,
   bahu, pinggul, lengan, kain berhenti di frame yang sama =
   robot. Tubuh manusia bergerak berurutan: kaki → pinggul →
   bahu → lengan → kepala terakhir; kain dan aksesori tertinggal.
3. **Tanpa ancang-ancang (anticipation) dan tanpa lewat
   (follow-through).** Pukulan yang muncul dari diam dan berhenti
   mendadak tidak punya massa.
4. **Ritme metronom.** Enam beat sama panjang terasa seperti
   latihan hitungan. Master memakai ritme patah: cepat-cepat,
   tahan sepersekian, ledakan.
5. **Reset ke kuda-kuda netral tiap beat.** Petarung asli tidak
   pernah kembali ke nol; posisi akhir serangan adalah awal
   serangan berikut, badan miring, berat di satu kaki.
6. **Reaksi lawan lebih kecil dari serangan.** Penonton merasakan
   pukulan lewat tubuh yang menerima, bukan yang mengayun.
7. **Kaki tertanam datar.** Dua telapak rata dan diam >0,5 detik
   di tengah tempur = patung. Berat selalu berpindah; tumit
   terangkat, ujung jari mencengkeram tanah.
8. **Wajah dan napas mati.** Tanpa kedip, hembusan, rahang
   mengeras sesaat sebelum kontak, tubuh terbaca boneka.

### Pelajaran per master (mekaniknya saja)

- **Yuen Woo-ping** (Drunken Master, Matrix, Crouching Tiger):
  koreografi adalah percakapan karakter — tiap petarung punya
  kosakata gerak sendiri; ritme ledakan lalu jeda disengaja agar
  lelah/ragu terbaca; benda sehari-hari jadi senjata improvisasi;
  lompatan selalu bertumpu pada sesuatu.
- **Sammo Hung**: dampak di atas segalanya; kamera menembus ruang
  duel, tracking searah pihak yang unggul; aksi dan reaksi dalam
  satu frame; pukulan ke arah lensa dibalas kepala tersentak
  masuk frame.
- **Jackie Chan**: mulai dari posisi dirugikan (underdog) sehingga
  harus kreatif; lingkungan adalah senjata (kursi, tangga,
  gerobak); kejelasan geografi; ritme musikal yang disadari
  penonton hanya saat hilang; tiap aksi melahirkan reaksi logis
  berikutnya — sebab-akibat, bukan daftar jurus.
- **Bruce Lee / Jeet Kune Do**: intercepting fist — potong
  serangan lawan saat baru lahir (stop-hit), tangkis dan balas
  dalam satu beat, bukan dua; ekonomi gerak, tanpa ancang
  teatrikal yang membuang waktu; kaki hidup terus bergerak
  (pendulum), tidak pernah tertanam.
- **Donnie Yen**: kecepatan jarak dekat dan trapping tangan
  (Wing Chun) dicampur transisi grappling MMA; ledakan rapat
  lalu berhenti total dengan tatapan — kontras diam meledakkan
  kecepatan berikutnya.
- **Iko Uwais, Yayan Ruhian, Cecep Arif Rahman / Gareth Evans**
  (The Raid): pencak silat Silek Harimau — fluiditas mengalir
  diselingi kontak tajam siku/lutut; puncak dan lembah ritme
  dirancang (peaks and troughs); elakan dan tangkisan adalah
  serangan yang menyamar; gerak seni yang lembut berubah tenaga
  penuh dalam sekejap.
- **Chad Stahelski / 87Eleven** (John Wick): shot lebar dan take
  panjang agar tubuh asli terbaca; koreografi dirancang dan
  dilatih sebelum kamera; kelelahan dan luka menumpuk antar-beat
  (badan tidak reset segar).
- **Prinsip animasi klasik Thomas & Johnston**: anticipation
  (gerak kecil berlawanan sebelum aksi besar), follow-through &
  overlapping action (bagian longgar tertinggal 0,1–0,3 detik),
  arcs (anggota tubuh melengkung, bukan garis lurus mekanis),
  slow-in/slow-out (akselerasi dan deselerasi, tidak linear),
  secondary action (napas, kedip, kain), timing menentukan berat.

### Tata bahasa gerak hero Sang Pahlawan (canon anti-kaku)

Hero adalah orang Jawa ndeso lusuh berkekuatan manusia super:
keluwesannya bukan gaya superhero, melainkan keluwesan orang
biasa yang seumur hidup bergerak di sawah, pasar, dan halaman
basah. Kunci geraknya:

1. **Bahu selalu lemas, tidak pernah tegang terangkat.** Kekuatan
   muncul hanya di frame kontak; sebelum dan sesudahnya badan
   santai seperti orang menunggu antrean.
2. **Berat tidak pernah di tengah.** Selalu 70/30 di satu kaki,
   tumit kaki belakang terangkat, lutut menekuk hidup; perpindahan
   berat terlihat sebelum tangan bergerak.
3. **Langkah silat diagonal dan pola segitiga/S**, geseran rendah
   dekat tanah (sandal jepit menyeret sedikit di paving basah,
   cipratan kecil), bukan lompatan atletik kecuali jurus khas pahlawan.
4. **Elakan dulu, tangkisan membelokkan, baru balas** — serangan
   lawan selalu dilewatkan/diubah arahnya ke lawan lain, tanah,
   atau properti; hero jarang menahan gaya lurus dengan gaya.
5. **Stop-hit ala intercept:** balasan lahir di tengah serangan
   lawan, bukan sesudahnya; tangkis dan pukul satu gerakan
   mengalir (lengan kanan menangkis sambil badan berputar,
   telapak yang sama lanjut menghantam).
6. **Ritme patah khas:** dua gerak cepat, satu tahan 0,3 detik
   dengan tatapan tenang fokus, lalu tiga gerak beruntun. Tidak pernah
   enam beat sama panjang; timestamp beat dibuat tidak rata
   (mis. 1,2 / 1,8 / 1,4 / 2,0 / 1,6 / 2,0 detik).
7. **Kain adalah saksi gerak:** ujung sarung, lengan lurik, tali
   tas selempang, dan ujung blangkon tertinggal 0,1–0,3 detik di
   belakang badan dan mengayun melewati titik berhenti
   (follow-through wajib ditulis di beat kontak dan mendarat).
8. **Kepala datang terakhir.** Pinggul berputar, bahu menyusul,
   kepala menoleh paling akhir mengunci target; mata sudah
   melihat lawan berikutnya sebelum pukulan selesai.
9. **Tangan kiri menjaga jam tanpa kaku:** bukan pose guard
   formal, melainkan tangan santai di dekat perut/dada yang
   sesekali menyentuh jam — kebiasaan orang biasa, bukan kuda-kuda.
10. **Reaksi lawan dilebihkan, hero tetap tenang terikat adegan.** Kontras ini
    adalah tanda tangannya: lawan terlempar, hero sudah
    menggeser berat ke kaki lain sambil menghela napas pendek.
11. **Lingkungan orang biasa jadi senjata:** sarung dikibaskan
    membutakan sesaat, sandal jepit terlepas dan ditangkap lagi
    tanpa menoleh, gerobak beras digeser jadi penghalang, akar
    pohon dan batu lumut jadi tumpuan — improvisasi ndeso, bukan
    properti superhero.
12. **Kelelahan dan kerusakan menumpuk:** napas makin terdengar,
    lurik makin basah/kotor, sarung makin longgar antar-klip;
    tidak reset segar.

### Anatomi beat anti-kaku (wajib per pertukaran)

Tiap beat ditulis lima fase mikro, bukan satu kata kerja:
**ancang** (berat bergeser, lutut menekuk, bahu turun 0,2 dtk) →
**masuk** (langkah diagonal, pinggul memimpin, lengan mengikuti
lengkung) → **kontak** (titik kontak + reaksi lawan lebih besar
dari ayunan) → **lewat** (follow-through: badan dan kain melewati
titik kontak, tidak berhenti mendadak) → **akhir miring**
(berat 70/30, kepala sudah ke target berikut, siap lanjut tanpa
reset). Beat tanpa fase ancang dan lewat = beat kaku, tulis ulang.

### Kosakata prompt anti-kaku (tempel seperlunya, Bahasa Inggris)

"loose relaxed shoulders, weight always shifting 70/30, heels
lifted, knees soft and springy, hips lead the movement, head
turns last, fluid pencak silat diagonal steps low to the ground,
yielding deflections that redirect attacks into other attackers,
intercepting counter born inside the opponent's attack, broken
rhythm two fast moves then a held beat then three in a row,
anticipation dip before every strike, follow-through overshoot,
sarong hem and sling bag lagging behind the body and swinging
past the stop point, cloth and hair overlapping action, arcs not
straight lines, ease-in ease-out acceleration, opponent reaction
bigger than the strike, hero calm and scene-bound, audible short
breaths, feet never planted flat, never resetting to a neutral
stance, movement flows from the end of one strike into the next"

Larangan pendamping: "no stiff mannequin movement, no robotic
synchronized limbs, no frozen poses, no metronome rhythm, no
flat planted feet, no tense raised shoulders, no resetting to
guard between strikes, no linear mechanical motion, no dead
face, no cloth frozen to the body".

### QC anti-kaku (di atas QC Bagian 7 dan mode blockbuster)

- Tidak ada pose beku >0,5 detik di tengah tempur kecuali tahan
  ritme yang disengaja dan tertulis.
- Di frame kontak dan mendarat, kain (sarung/lurik/tali tas)
  terlihat tertinggal atau mengayun melewati badan.
- Berat badan terbaca berpindah antar-beat; dua kaki rata diam
  bersamaan = mayor, berulang = fatal kaku.
- Ritme beat tidak rata; enam pertukaran sama panjang dan sama
  keras = mayor.
- Reaksi lawan ≥ ayunan hero; hero tenang, lawan yang bercerita.
- Kepala hero mengunci target berikut sebelum beat selesai
  minimal sekali per klip keroyokan.
- Gagal dua butir atau lebih = retake dengan anatomi beat
  lima fase, bukan menambah kata "cepat" atau "luwes" saja.

### Sumber bedah anti-kaku (dibaca 2026-12-17)

Yuen Woo-ping: https://www.slashfilm.com/565695/yuen-woo-ping-interview/
dan https://republicofcinema.com/filmmaking/action-design-fight-scenes-character-storytelling
Sammo Hung/Jackie Chan: https://www.filmcomment.com/kaiju-shakedown-sammo-hung/
Bruce Lee/JKD: https://fightencyclopedia.com/blog/blog-jeet-kune-do-principles-and-techniques
The Raid/Iko/Yayan: https://www.denofgeek.com/movies/the-raid-qa-director-gareth-evans-and-star-iko-uwais/
dan https://mubi.com/en/notebook/posts/the-action-scene-the-raid-at-15
John Wick/Stahelski: https://www.motionpictures.org/2019/05/john-wick-chapter-3-parabellum-director-on-the-films-epic-stunts-real-dogs/
Prinsip animasi: https://animationreference.org/resources/12-principles-of-animation-reference
Pencak silat dasar: https://www.cerdasiana.com/2025/09/bela-diri-pencak-silat-penjasorkes-7.html
Yang diambil mekanik umumnya; tidak ada adegan, dialog, atau aset
film yang disalin. Klaim "sudah luwes" hanya setelah pemilik
menilai klip pilot berikutnya.

## Pembaruan 2026-12-17 — KEJELASAN PERAN & PEMBICARA (vonis pemilik pilot C02)

**Status: BERLAKU semua mode.** Nama/penanda tokoh spesifik di
bagian ini adalah lampiran serial Sang Pahlawan; di luar serial pakai
penanda faksi dari bible proyek, canon mengikuti master bible.

Vonis pemilik atas pilot C02: peran antagonis dan hero belum
jelas, dan suara dialog belum jelas siapa berkata apa. Aturan
berikut wajib untuk semua klip tempur berdialog dan keroyokan:

### Kejelasan peran dalam 1 detik pertama
1. **Hero terbesar di antara petarung manusia sekutu pada beat
   pengenal/dialog** dan terdepan di frame pembuka/reset geografi,
   rim light hangat memisahkannya dari latar. Pada beat geografi
   extreme-wide dan melawan raksasa, skala mengikuti `scale_pct`
   manifest, bukan aturan terbesar.
2. **Faksi antagonis punya penanda visual tunggal.** Bayangan
   Penguasa Bayangan: tubuh asap hitam tanpa wajah dengan mata oranye
   menyala — selalu. Siluet asli: hitam solid berkerudung,
   mata manusia biasa, tanpa cahaya oranye. Penonton membedakan
   kawan/lawan dari penanda, bukan dari menebak kostum.
3. **Warna faksi tidak bertukar.** Hero keluarga cokelat
   lurik/sarung, sekutu warna masing-masing (merah bara, biru
   elektrik, baja abu), antagonis hitam-oranye/ungu. Tidak ada
   tokoh berpindah keluarga warna antar-shot.
4. **Arah ancaman terbaca:** antagonis selalu masuk dari sisi/
   kedalaman yang sama (portal, kuburan, latar), hero dan sekutu
   menahan dari sisi arena/teras; garis aksi tidak menyeberang.
5. **Satu antagonis utama per klip diberi momen pengenal:**
   tatapan mata oranye ke kamera, siluet membesar di latar,
   atau suara khasnya mendahului serangan pertama.

### Kejelasan pembicara dialog
1. **Pembicara terlihat mengucapkan.** Saat baris dialog, kamera
   medium/medium-close pada pembicara, mulutnya terlihat
   bergerak sinkron; dialog tidak pernah diucapkan tokoh kecil
   di latar atau membelakangi kamera.
2. **Yang lain diam dan menoleh.** Non-pembicara mulut tertutup,
   kepala/eyes mengarah ke pembicara; tidak ada gerak mulut
   acak, teriakan, atau gumaman menimpa baris kunci.
3. **Tokoh berwajah tertutup (Siluet):** kepala menoleh ke lawan
   bicara, bahu/dada naik-turun mengikuti napas bicara, lawan
   bicara menatapnya dan bereaksi sesudah baris selesai;
   suaranya bisik wanita muda berdesah dekat mikrofon — beda
   total dari suara pria dewasa tenang hero.
4. **Paspor suara beda kelas, bukan beda kata sifat:** hero =
   pria dewasa Jawa, rendah, tenang, jelas; Siluet = wanita muda,
   bisik berdesah; Penguasa Bayangan = raksasa sangat rendah lambat
   bergema; Petarung Api = pria kasar pendek; Penyihir Petir = wanita tajam
   cepat; Goro = mekanis rendah. Gender, umur, dan tekstur
   wajib tertulis di prompt audio, bukan hanya kata sifat suara.
5. **Satu baris, satu napas, jeda sesudahnya.** Baris kunci
   diucapkan di celah kontak, diikuti 0,3 detik reaksi pendengar
   sebelum dampak berikut; musik/ambience turun di bawah dialog.
6. **QC pembicara:** penonton yang baru masuk harus bisa
   menunjuk siapa yang bicara hanya dari gambar + suara.
   Ragu = fatal dialog, retake dengan shot pembicara lebih
   dekat, bukan volume dinaikkan saja.

## Pembaruan 2026-12-17 — ANTI-KAKU V2: mengalir satu take (vonis pemilik uji C03)

**Status: BERLAKU sebagai mode `keroyokan`** (satu take orbit
60–90°, 3 pertukaran panjang). Bukan default duel.

Uji C03 v1 dinyatakan pemilik masih kaku. Bukti terukur:
indeks gerak C03 13,3 dan C02 12,4 (ambang keroyokan ≥18,
referensi pemilik 28,1); frame bergerak tinggi hanya 34%
(ambang ≥70%). Kosakata anti-kaku saja tidak cukup; struktur
klipnya yang membuat kaku:

1. **Enam beat + cut internal = pose-to-pose.** Tiap cut me-reset
   tubuh ke pose baru; model mengisi jeda dengan diam.
2. **Terlalu banyak tokoh dalam frame lebar.** Gerak hero kecil
   relatif terhadap frame; sekutu dan warga mencuri piksel gerak.
3. **Dialog menghentikan badan.** Beat bicara jadi patung
   berbicara; momentum mati di tengah klip.
4. **Kamera diam/tracking datar** membuat gerak terbaca lambat
   walau indeks gerak sedang.

### Aturan v2 (wajib untuk uji dan klip keroyokan hero)
1. **Satu take mengalir, tanpa cut internal.** Kamera mengorbit
   pelan 60–90° mengelilingi hero sambil tracking; latar
   berputar, paralaks terus hidup. Cut hanya bila pemilik minta
   mode cepat.
2. **Tiga pertukaran panjang, bukan enam pendek.** Tiap
   pertukaran 3–3,5 detik berisi rantai kontak beruntun yang
   tumpang tindih: serangan berikut masuk sebelum reaksi
   sebelumnya selesai.
3. **Hero tidak pernah berhenti bergerak.** Langkah melingkar
   terus-menerus mengelilingi titik tengah (langkah silat
   memutar), badan berputar penuh minimal dua kali per klip,
   tangan dan sarung selalu dalam ayunan. Berhenti hanya
   0,3 detik di impact frame terbesar.
4. **Frame lebih dekat:** medium shot lutut-ke-atas untuk hero,
   musuh masuk-keluar frame; sekutu cukup siluet latar atau
   keluar frame. Gerak hero memenuhi frame.
5. **Dialog sambil bergerak tanpa kontak:** baris diucapkan saat
   melangkah memutar di jeda napas, kepala/eyeline ke sasaran,
   mulut terlihat; badan tidak berhenti untuk bicara, dan tidak
   ada kontak dalam jendela baris ±0,2 dtk.
6. **Motion blur dan streak wajib:** lengan, sarung, dan badan
   musuh terlempar meninggalkan jejak blur searah gerak;
   serpihan dan cipratan paving basah di udara tiap kontak.
7. **Kecepatan bervariasi ekstrem:** ledakan 0,5 detik sangat
   cepat, meluncur 1 detik, ledakan lagi; tidak ada kecepatan
   konstan.
8. **QC v2 terukur:** indeks gerak keroyokan ≥18 dan ≥70% frame
   bergerak tinggi tetap gerbang; di bawah itu retake struktur
   (kurangi beat/tokoh, dekatkan kamera, satu take), bukan
   menambah kata sifat. Klaim luwes tetap menunggu vonis pemilik.

### Koreksi kecepatan v2 (vonis pemilik 2026-12-17)
Satu take mengalir saja belum cukup: tempo harus secepat film
laga. Kontak/pertukaran tuntas tiap 0,5–0,8 detik, total
12–14 dampak terbaca per klip keroyokan 10 detik, serangan
berikut masuk sebelum reaksi sebelumnya selesai, whip-pan
mengikuti lemparan, motion blur streak panjang di lengan dan
kain, serpihan/cipratan terus di udara. Dialog tetap di jeda
napas (estimasi baris + 0,3 dtk reaksi, tanpa kontak); serangan
berikut masuk sesudah kata terakhir. Target indeks gerak mendekati
referensi pemilik 28,1, bukan sekadar melewati ambang 18.

## BOTTLENECK EP.2 — PERBAIKAN TERUKUR (2026-12-17)

**Status: BERLAKU** untuk episode serial, dengan koreksi dialog
butir 2 di bawah.
Analisis ulang 12 klip Episode 2 menemukan bottleneck berikut;
aturan ini wajib untuk episode berikutnya:
1. HOOK DETIK PERTAMA: klip pembuka episode dan tiap klip
   keroyokan wajib dampak besar pada detik 0-1 (indeks gerak
   detik pertama >=18). C02 gagal (3 detik pertama rata-rata
   7,0) dan C01 lemah di detik pertama (14,0) — risiko retensi.
2. EKOR DIALOG MENAHAN: dialog di akhir klip menjatuhkan gerak
   (C01 dan C09 dua detik terakhir ~9,2). Dialog wajib sambil
   bergerak tanpa kontak atau di tengah klip di jeda napas;
   [DIGANTI: serangan berikutnya masuk sesudah kata terakhir +
   0,3 dtk reaksi, bukan sebelum kalimat selesai — aturan kontak/
   dialog Bagian 1, 2026-12-18]; dilarang menutup klip aksi dengan
   tokoh diam berbicara lebih dari 1 detik.
3. MAKS TIGA PETARUNG TERBACA per frame, maks 2 penyerang kontak
   dalam jendela 1 dtk yang sama: frame lebar 5+ petarung membuat
   gerak kecil dan sekutu tidak terbaca (C01 Petarung Api/Penyihir Petir,
   C02 indeks 12,4). Fokus 2-3 tokoh foreground, sisanya
   siluet latar atau di luar frame bergantian masuk.
4. LOUDNESS PER KLIP: rentang Episode 2 -12,2 sampai -23,0
   LUFS (selisih 10,9) dan true peak positif di C08/C09.
   Normalisasi tiap klip ke target -14 LUFS (hijau -15..-13),
   true peak maks -1 dBTP SEBELUM rakit; klip drama tidak
   boleh di bawah -18 LUFS.
5. EFEK BAYANGAN HARUS BESAR: bayangan tertinggal setengah
   detik (C11) tidak terbaca; bayangan berdiri (C10) terbaca.
   Efek cerita wajib skala besar/kontras tinggi, bukan detail
   halus yang hanya terlihat di contact sheet.

## SENJATA HERO EP.3 — NUNCHAKU KAYU JATI (2026-12-17)

**Status: LAMPIRAN SERIAL PAHLAWAN** — canon hanya bila master bible
episode menyatakannya; opsional/tidak berlaku di luar serial.
Keputusan pemilik: mulai episode berikutnya Sang Pahlawan
dipersenjatai nunchaku kayu jati gelap berantai besi pendek,
disimpan terselip di sarung pinggang, dikeluarkan hanya saat
keroyokan/ancaman detik. Grammar gerak anti-kaku:
- Putaran tidak pernah berhenti: figure-eight di sisi badan,
  lewat belakang punggung, tangkap di bawah ketiak, lepas lagi
  tanpa jeda pose; blur busur selalu terlihat.
- Rantai membelokkan serangan: lilit pergelangan/tongkat musuh
  lalu tarik ke arah musuh lain (yielding deflection bersenjata).
- Kontak beruntun 0,5-0,8 detik bergantian batang bebas dan
  tendangan sandal jepit; tangan kiri tetap menjaga jam.
- Bunyi: desing putaran + klak kayu, jadi perkusi tempo klip.
- Larangan: pose Bruce Lee meniru, teriakan, kostum berubah;
  wajah tetap tenang ndeso, senjata alat desa bukan kostum.
- Mode double stick: rantai dilepas hanya di klimaks episode
  sebagai kejutan, dua batang di dua tangan pola silang cepat.

## DAYA TARIK AKSI (2026-12-17)

**Status: BERLAKU** sebagai saran koreografi; contoh pasangan tokoh
adalah lampiran serial.
- Senjata/alat baru diperkenalkan dengan dampak, bukan pose:
  putaran pertama langsung memotong serangan musuh.
- Lingkungan ikut bertarung: air, lumpur, karung, jembatan,
  lampu pasar; tiap kontak mengubah medan (cipratan, roboh,
  pecah) agar frame tidak pernah statis.
- Reaksi musuh lebih besar dari ayunan hero; hero tetap tenang,
  kontras itu komedi dan karisma sekaligus.
- Variasi pasangan: hero+Siluet, hero+Ki, Petarung Api menahan diri;
  jangan keroyokan formasi sama dua klip berturut-turut.

## PELAJARAN EP.4 — KALAH HARUS MELAWAN SENGIT (2026-12-18)

**Status: BERLAKU episode baru** (gate checker menyala).
Vonis pemilik: hero kalah tetapi perlawanan dan pertarungan
sengitnya kurang, sehingga ketegangan hilang. Kalah pasif
(terpental, tertimbun, dicekik, diinjak tanpa membalas) adalah
cacat, bukan gaya. Aturan tempur baru:

1. **Struktur tiap klip kalah: dominasi -> perlawanan ->
   eskalasi -> harga.** Musuh membuka unggul, hero membalas
   dengan serangan yang BENAR-BENAR kena dan memaksa musuh
   berubah, musuh menaikkan level (jurus baru, medan, sandera,
   countdown), baru hero kalah dengan harga terlihat.
2. **Minimal dua serangan hero kena per klip tempur.**
   Tangkisan yang membelokkan, tendangan sandal, lilit rantai,
   lemparan karung/gerobak, pukulan jurus khas pahlawan yang membuat
   musuh mundur/retak/kehilangan senjata sesaat. Serangan yang
   selalu meleset membuat hero terlihat lemah, bukan kalah terhormat.
3. **Satu momen nyaris menang per klip kalah.** Penonton harus
   sempat percaya hero bisa membalikkan keadaan: tongkat hampir
   terlepas, musuh terdesak ke tepi, sekutu hampir sampai.
   Ketegangan lahir dari harapan yang dipatahkan, bukan dari
   kekalahan yang sudah pasti sejak detik pertama.
4. **Musuh membayar kemenangan.** Tiap klip musuh menang, ia
   kehilangan sesuatu: orb retak, senjata rusak, anak buah
   tumbang, rahasia terbaca, waktu terbuang. Skor bukan hanya
   musuh 1-0; catat harga musuh di tabel shot.
5. **Hero kalah karena pilihan/nilai, bukan karena tidak bisa.**
   Ia kalah karena melindungi yang lemah, menahan serangan demi
   warga, atau tenggat — sambil tetap bertarung sengit dengan
   satu tangan, kaki, medan, dan akal.
6. **Kontak beruntun, bukan satu pukulan lalu pose.** Pertukaran
   0,5-0,8 detik, lingkungan ikut berubah tiap kontak (karung
   roboh, lapak terbakar, lumpur muncrat, lampion pecah).
   Diam lebih dari 1 detik di klip tempur hanya untuk sunyi
   sesudah tragedi.
7. **Manifest wajib `resistance` per klip tempur:**
   `hero_counter` (serangan hero yang kena), `near_win`
   (momen nyaris menang), `enemy_cost` (harga yang dibayar
   musuh). Checker memperingatkan klip gang tanpa ketiganya.

## KSATRIA KALAH TERHORMAT (2026-12-18, arahan pemilik)

**Status: BERLAKU episode baru** (gate checker menyala).
Koreografi kekalahan Sang Pahlawan: terima serangan dengan
tangkisan yang membelokkan, balas kena, mundur selangkah
dengan kuda-kuda tetap hidup, bangkit sebelum hitungan
penonton selesai. Dilarang: terkapar pasif >1 detik, merangkak
menjauhi musuh, tangan terangkat memohon, wajah panik.
Tercekik/terinjak hanya boleh sesaat dan wajib dibalas
pembebasan diri yang menyakitkan musuh (putar badan, tendang
tumpuan, lilit rantai, manfaatkan medan) walau akhirnya kalah
oleh eskalasi. Manifest klip tempur wajib
`resistance.hero_dignity`: bukti visual hero tetap ksatria
di klip itu (postur, tatapan, dialog, bangkit sendiri).
**Kekerasan terbaca** = akibat terlihat (jatuh, senjata patah,
napas tersengal, luka permanen dicatat di state) tanpa detail
luka/gore dan tanpa penderitaan berkepanjangan >1 dtk; kematian
ditunjukkan keputusan + sunyi + benda peninggalan, bukan tubuh
rusak. Gore sebagai payoff dilarang (kontrak).

## DIALOG TEMPUR NYAMBUNG (2026-12-18, arahan pemilik)

**Status: BERLAKU episode baru** (gate checker menyala).
Ketenangan bukan template. "Antre. Satu-satu." dan variannya
DILARANG, begitu pula one-liner generik ("Sudah? Berikutnya.",
"Siapa lagi?") — checker menolaknya tanpa pengecualian; pengecualian
hanya lewat keputusan pemilik tercatat + perubahan checker. Tiap
baris tempur wajib uji 5 pintu (pemicu terlihat, sasaran hadir,
mengubah keadaan, hanya tokoh+momen itu, akibat terlihat — detail
kanonik skill narasi/serial), diucapkan di jeda napas
antar-pertukaran (definisi Bagian 1), 1–2 baris pendek (≤8 kata,
≤2,0 dtk) per klip tempur, dan serangan/keputusan berikutnya
adalah akibatnya.
Contoh benar: menahan tangan sahabat yang dirasuki sambil
menyebut namanya; menawarkan diri menggantikan warga yang
ditagih. Contoh dilarang: slogan gagah di tengah keroyokan tanpa
sasaran, dialog mengisi jeda kontak, baris warisan episode lama.

## TEMPUR BERCERITA — DIALOG ADALAH SENJATA (2026-12-18)

**Status: BERLAKU episode baru** (gate checker menyala).

Pemilik: pertempuran harus banyak, tetapi penonton bingung bila
dialog tidak membawa alur. Koreografi tempur wajib bercerita:
tiap klip tempur membawa satu informasi baru yang diucapkan/
ditunjukkan (keinginan, aturan, harga, pengkhianatan, kelemahan
musuh, perubahan relasi). Tanpa info baru = filler, dilarang
lebih dari 1 klip filler berturut-turut.

Rasio episode n klip (checker, persis): klip kontak
≥ceil(2n/3), klip berdialog ≥ceil(5n/6), total baris n..ceil(4n/3),
1–2 baris pendek per klip. Untuk 12 klip: ≥8 kontak, ≥10 dialog,
12–16 baris, maks 2 tanpa dialog. Klip kontak dihitung dari
`combat_evidence` + `contact_at_sec`, bukan label mode saja.
[DIGANTI: aturan lama maks satu baris per klip aksi — rasio ini,
2026-12-18]; uji 5 pintu tetap wajib tiap baris.

Pola beat baku:
1. **Serangan** yang menciptakan pertanyaan/kebutuhan info.
2. **Jeda napas dialog sebab** antar-pertukaran: jarak terbuka
   J3/J4 tetapi badan tetap bergerak (mengitari, kejar sejajar,
   menyerang/menghindar; aturan 2 dari 3 bergerak di skill
   `tempo-gerak-aksi`), senjata menahan, eyeline ke sasaran.
   Jeda napas bukan berhenti: dua tokoh diam berhadapan hanya
   untuk dialog dilarang di klip aksi. Bark kontak <=3 kata
   boleh saat grapple/kontak dan bukan turn dialog
   [DIGANTI: pisah lalu dialog diam, 2026-12-20]. Musuh membocorkan aturan
   karena sombong/menagih; sekutu memperingatkan kelemahan yang
   baru terlihat; hero menyebut nama/harga/misi spesifik.
3. **Serangan balasan** yang membuktikan atau membantah dialog
   (pukul titik retak yang disebut, tolak harga yang ditawarkan,
   tahan tangan sahabat yang baru bicara).
4. **Akibat/harga** terlihat: relasi, senjata, tubuh, atau
   taruhan berubah. Tanpa akibat, dialog tadi tempelan.
Dialog tidak saat mulut mustahil/kontak (definisi Bagian 1).
Info baru ditulis "penonton kini tahu X, karena itu tokoh
melakukan Y"; filler = info kosong/sama persis klip sebelumnya.
Nama + peran
disebut saat pertama tampil episode itu di dalam konflik.
Eksposisi oleh tokoh berkepentingan, diulang bervariasi
dialog/visual/subtitle/akibat; bukan ceramah berhenti tempur.

Uji penonton awam sesudah klip 3/6/9/12 (episode 12 klip; skala
proporsional untuk n lain): catat 4 jawaban satu kalimat — siapa
mau apa, kenapa bertarung, apa taruhannya, apa yang berubah.
Jawaban "tidak tahu" = naskah belum kunci, pindahkan info ke
dialog konflik klip itu. Tabel info per klip wajib: info masuk,
dialog/visual pembawa, akibat.
Contoh: C05 "Tanduknya retak, Mas. Pukul titik yang sama!" lalu
pukulan kedua ke titik itu; C08 "Tanpa bracer, detikmu bocor
paling deras" sambil stempel melemahkan Penguasa Bayangan; C10 "Mas...
ini tanganku, bukan tangannya" menghentikan serangan hero.

## Pembaruan 2026-12-18 — MODE HERO KILAT vs MONSTER KEJAM

Berlaku bila pemilik meminta hero bertarung sangat cepat/lincah/hebat
dan/atau monster sangat kasar/kejam, membunuh, dan merusak (genre
horor-aksi). Usulan lengkap: `docs/USULAN-REVISI-TEMPUR-KILAT-MONSTER-KEJAM.md`.
Aturan warga selalu aman/dinding utuh [DIGANTI: mode ini, 2026-12-18]
khusus genre horor-aksi atas brief pemilik; genre lain tidak berubah.

### Hero Kilat (angka, bukan kata sifat)
Per klip tempur 10 dtk: 6–9 kontak terbaca, kontak beruntun tiap
0,5–0,8 dtk, min 4 serangan hero kena, min 1 nyaris menang, min 1
hindaran detik terakhir, hero berpindah min 3 titik (tanah, puing,
atap/tali/batu) lewat parkour. Jurus bernama diulang lintas klip
maks 3 per klip (mis. jurus khas pahlawan, Putaran Rantai Figure-Eight,
Lompatan Tendang Sandal, Sapuan Tombak Diagonal), tiap jurus rantai
keadaan postur→langkah→kontak→reaksi. Prompt wajib frasa terukur:
"explosive rapid-fire martial arts, 6 to 9 readable impacts in 10
seconds, parkour over rubble, last-instant dodge". Kata
cepat/hebat/lincah tanpa angka dilarang. Kecepatan bukan kemenangan:
musuh menang awal, hero membalikkan satu hal, kemenangan mahal.

### Monster Kejam (membunuh dan merusak)
Per klip horde wajib: min 1 aksi membunuh terbaca (korban jatuh
tidak bangkit sebagai manusia, terseret ke gelap, atau bangkit
bermata oranye), min 1 aksi merusak terbaca (atap runtuh, dinding
jebol, jembatan putus, tanah retak, genteng dicakar hancur), min 1
pengeroyokan (≥3 monster mengepung 1 sasaran, maks 2 kontak dalam
1 dtk, maks 3 petarung terbaca/frame, sisanya siluet). Tangga
episode 12 klip: 1–3 monster membunuh/merusak tanpa perlawanan
berarti; 4–6 hero menahan, korban tetap jatuh; 7–9 monster
memotong jalan pulang dan merusak zona aman; 10–11 hero
membalikkan dengan harga; 12 sisa ancaman. Perilaku per arketipe
beda: kecil menyeret/mengeroyok dari bawah, brute menghantam dan
merusak struktur, alpha memimpin/memanggil/memilih korban. Monster
tidak antre: gelombang dua arah, gelombang ketiga memotong kabur.
Kekejaman dibaca lewat dampak, kehancuran, korban
berguguran/terseret/berubah, suara, reaksi saksi — tanpa gore
berdarah detail, tanpa penderitaan berkepanjangan >1 dtk.

### Ledger wajib manifest mode ini
Field per klip: `hero_impacts`, `hero_positions`, `monster_kills`
(nama/ID korban), `destruction` (objek + state keluar),
`casualty_ledger`, `destruction_ledger`, `cruelty_beat`. State
bangunan/zona tidak pulih tanpa sebab tertulis; nasib korban
bernama konsisten lintas klip/episode. Klip horde tanpa
kill/destruction atau hero kilat tanpa angka kontak = checker
merah untuk episode baru mode ini.

### Template beat 10 dtk
0,0–1,0 monster membunuh/merusak (hook dampak); 1,0–3,0 hero masuk
kilat 2–3 kontak kena menyelamatkan 1 orang; 3,0–5,0 pengeroyokan
dua arah + hindaran detik terakhir; 5,0–7,0 jurus bernama +
parkour pindah titik, monster merusak zona; 7,0–8,5 hero nyaris
menang, alpha/brute membalikkan, harga terlihat; 8,5–10 dialog
jeda napas 2–8 kata + posisi akhir + ancaman berikut.

## Pembaruan 2026-12-18 — PELAJARAN EP.7: SKALA HORDE & GIGITAN TERBACA (P0)

Bukti Ep.7: kata jumlah dalam prompt ("thousands" 19×, "hundreds"
12×) menghasilkan kerumunan puluhan siluet + titik mata oranye di
12/12 klip, dan mayoritas dari 9 gigitan leher ledger terbaca
sebagai cengkeraman. Aturan di bawah menggantikan cara lama
mengandalkan kata sifat jumlah dan verba gigitan tunggal.

### Teknik Skala Horde (wajib Mode Monster Kejam / klip horde)

- **Dilarang mengandalkan kata jumlah** ("thousands", "hundreds",
  "ribuan", "ratusan") sebagai satu-satunya penopang skala; kata
  itu boleh ada hanya sebagai label, bukan teknik. Skala dibangun
  dari konstruksi **3 lapis kedalaman berangka per lapis**:
  lapis depan 5–8 figur terbaca penuh, lapis tengah 20–30 siluet,
  lapis belakang ladang titik mata/lampu memenuhi atap, gang, dan
  kejauhan sampai tepi frame tanpa celah kosong.
- Setiap klip horde wajib satu **beat wide skala 1,0–1,5 detik**
  khusus memperlihatkan ketiga lapis sekaligus sebelum/antara
  kontak; beat ini tidak memuat dialog.
- Gambar referensi horde dilampirkan sebagai aset referensi klip
  horde bila tersedia; lapisan suara jeritan/kerumunan adalah
  penopang skala, bukan pengganti bukti visual.
- **Pengecualian Mode Monster Kejam:** aturan "kerumunan terkunci
  jumlahnya di tepi aman" (Bagian 2.5) tidak berlaku pada klip
  horde mode ini; kerumunan justru memenuhi medan. Aturan tepi
  aman tetap berlaku genre/mode lain.
- **Ambang QC skala:** frame beat wide dinilai terukur — titik
  mata/lampu latar ≥60 dan siluet lapis tengah ≥25 terbaca =
  "ratusan terbaca". Di bawah ambang, laporan wajib menyebut skala
  sebenarnya (mis. "puluhan + titik mata"), dan klaim judul/caption
  diturunkan mengikuti bukti (lihat `serial-pahlawan`). Pilot yang
  gagal ambang skala = gagal sistemik: perbaiki teknik dulu,
  jangan lanjut batch (kecuali keputusan pemilik tertulis).

### Tata Bahasa Gigitan (wajib gigitan ledger yang harus terbaca)

- Satu gigitan terbaca = satu **beat restraint tersendiri**
  medium-close dengan rantai 4 langkah dalam beat yang sama:
  (1) kepala penyerang menempel leher korban ditahan 0,6–1,0
  detik, (2) reaksi korban terlihat, (3) urat hitam menjalar dari
  leher, (4) mata berubah oranye lalu korban bangkit/berubah.
  Prompt menulis frasa rantai itu, bukan verba tunggal
  ("bites neck" saja dilarang untuk gigitan ledger).
- **Maks 1 gigitan terbaca per klip.** Gigitan kedua dalam klip
  yang sama hanya boleh berupa suara/bayangan di luar frame dan
  tidak dihitung sebagai gigitan terbaca di ledger visual.
- Beat gigitan **tanpa dialog dan tanpa kontak hero bersamaan**;
  dialog dipindah ke jeda napas sebelum/sesudah beat gigitan.
- QC gigitan dari frame pada jendela beat gigitan (bukan hanya
  contact sheet 1 fps): keempat langkah rantai harus terbaca;
  terbaca cengkeraman saja = gigitan belum terbukti, dicatat jujur
  di laporan dan ledger visual tidak mengklaimnya.

## Pembaruan 2026-12-18 — GERAK HERO SESUAI KONTEKS (anti dipaksakan)

Vonis pemilik: elaborasi "laba-laba" membuat hero tiap klip loncat ke
tembok, berayun, merayap dinding tanpa konteks — kaku dan dipaksakan.
Perbaikan dari bedah repo GitHub (mekanik saja, bukan menyalin isi):
`dgroch/higgsfield-prompt-engineer` fight-scenes, `Yunwuxin-666/Wuxin-Film-Skill`
fight-choreo, `looksawful/awful-motion-skills` disney-animation-principles,
`afirsin/video-prompt-engine` fight-scenes. URL di laporan riset episode.

### Gerbang konteks gerak (wajib sebelum menulis beat hero)

Tiap gerak besar hero harus lolos tiga pertanyaan; gagal satu = ganti
dengan gerak tanah:
1. **Sebab ruang**: apa di lokasi yang memaksa gerak ini (target di
   ketinggian, jalan tanah tertutup lilitan/reruntuhan, korban harus
   dicapai sebelum detik habis)? "Biar terlihat skill" bukan sebab.
2. **Sebab lawan**: serangan/posisi lawan apa yang membuat gerak tanah
   tidak cukup?
3. **Harga**: apa yang dibayar (posisi terbuka, napas, sarung robek,
   jam terekspos)? Gerak tanpa harga = atraksi, bukan tempur.

Kuota vertikal: maks **1 gerak vertikal/ayunan per klip** dan tidak
dua klip berturut-turut kecuali arena memang vertikal (atap/tebing)
dengan sebab perpindahan terlihat. Default hero adalah tanah:
langkah silat diagonal rendah, pola segitiga, berat 70/30, elakan-
tangkisan membelokkan, intercept, nunchaku kanan, kiri jaga jam.

### Satu rantai aksi terbaca per klip

Satu klip = satu rantai aksi utama yang terlihat utuh
(setup tatapan/kaki jangkar/jarak/arah ancaman → gaya → reaksi lawan
dan ruang → pemulihan posisi untuk beat berikut). Beat tambahan hanya
pendukung rantai itu. Jangan menumpuk rayap + ayun + tendang + pukul
rantai dalam 10 detik; tumpukan jurus = pose-to-pose kaku.
Jembatan gerak wajib antar-beat: recoil, ikatan senjata, garis jatuh,
putaran badan, perpindahan benda, pantulan dampak, atau seluncur
mendarat membawa tubuh ke beat berikut. Lompat dari tempur dekat ke
udara/lebar/mendarat tanpa pembawa terlihat = gagal kontinuitas.

### Diam adalah bagian tempur

Gerak terus-menerus tanpa jeda terbaca mengayun-ngayun. Sisipkan
keheningan singkat sebelum serangan penentu dan sesudah dampak agar
pukulan terasa berat; kontak disinkronkan bunyi dampak. Prinsip
animasi dipakai sebagai kendala gerak, bukan preset gaya: jangan
memaksakan semua prinsip ke tiap shot; aksi jernih yang terkendali
lebih baik daripada aksi ramai yang memamerkan prinsip.

### QC konteks (di atas QC anti-kaku)

- Gerak vertikal/ayunan tanpa sebab ruang+lawan tertulis di manifest
  = mayor; dua klip berturut-turut tanpa arena vertikal = mayor.
- Lebih dari satu rantai aksi utama per klip = mayor kaku.
- Beat tanpa jembatan gerak dari beat sebelumnya = mayor.
- Hero tidak pernah diam/jeda napas dalam klip tempur = minor;
  berulang = mayor.

### Pendalaman RE 2026-12-18 — taksonomi kegagalan & pohon keputusan

Hasil bedah reverse-engineering klip redo Ep.9 C01–C07 + repo
pembanding (laporan: BEDAH-RE-GERAK-HERO-EP09.md di folder episode).
[DIGANTI: anggapan "gerak khas wajib tampil tiap klip" — gerak khas
yang terlalu sering tampil berubah jadi rutinitas atraksi.]

Taksonomi kegagalan gerak hero (diagnosis sebelum retake):
- **F1 Rutinitas khas**: jurus tanda tangan >1x per klip atau di
  >2 klip berturut-turut tanpa sebab ruang. Obat: kuota + gerbang.
- **F2 Tumpukan rantai**: >1 rantai aksi utama/10 dtk. Obat: pilih
  satu, sisanya pendukung atau pindah klip.
- **F3 Metronom**: beat sama panjang. Obat: timestamp tidak rata +
  satu jeda diam 0,3–0,5 dtk sebelum serangan penentu.
- **F4 Tanpa jembatan**: beat melompat ruang/ketinggian tanpa
  pembawa (recoil/ikatan/garis jatuh/putaran/seluncur).
- **F5 Pose-to-pose**: hanya pose akhir disebut, perjalanan berat
  hilang. Obat: anatomi lima fase ancang-masuk-kontak-lewat-miring.
- **F6 Reaksi kecil**: lawan bereaksi lebih kecil dari serangan.
  Obat: reaksi lawan >= ayunan hero, hero tetap tenang.

Pohon keputusan gerak hero per beat:
1. Bisakah beat ini diselesaikan di tanah dengan langkah diagonal,
   membelokkan, intercept, atau nunchaku? Ya -> tanah. Selesai.
2. Tidak: sebab ruang apa yang menutup jalan tanah? Tulis di
   manifest. Tidak bisa ditulis -> kembali ke 1.
3. Gerak vertikal/ayunan dipilih satu, dengan jangkar nyata, harga
   terlihat, dan jembatan masuk-keluar. Kuota klip terpakai;
   beat lain wajib tanah.
4. Cek klip sebelumnya: vertikal juga? Arena vertikal berkelanjutan
   dengan sebab perpindahan, atau ganti gerak tanah.

Anggaran beat klip tempur hero 10 dtk (acuan, bukan metronom):
jeda baca situasi 0,8–1,5 dtk; rantai utama 5–7 dtk dalam
pertukaran 0,4–0,8 dtk per pukulan; jeda dampak 0,3–0,5 dtk;
pemulihan + tatapan target berikut 1–2 dtk. Dialog hanya di jeda.

## 12. Standar Film Laga Profesional (2026-12-19)

Preset lengkap siap pakai tersedia di [references/action-choreography-presets.md](references/action-choreography-presets.md) (*Pencak Silat / The Raid*, *Tactical 1vMany / John Wick*, dan *Environmental Brawl / Jackie Chan*). Lima hukum tambahan untuk klip laga kelas layar lebar:

1. **Biomekanika & Anti-Ragdoll:** selalu kunci `grounded weight transfer, core engaged, realistic gravity on impact, NEVER ragdoll, NEVER limp, NEVER teleport` (otomatis disisipkan `tools/compile_prompts.py` bila muat budget).
2. **Camera Around Contact Point & Eye-Trace Lock:** kamera dan latar menyapu mengelilingi **titik benturan** (bukan memutar petarung), dan titik kontak utama dijaga di sepertiga tengah frame antar-klip.
3. **4-Beat Fight Conversation:** susun duel/klimaks dalam empat fase (*Probe → Escalation → Setback → Finisher + Aftermath*), bukan pukulan datar bertubi-tubi.
4. **Rule of Three Properti Lingkungan:** properti yang dipakai bertarung (tiang, meja, lampion) wajib terlihat di `b1` (setup), dipakai di `b2` (eksekusi), dan meninggalkan akibat fisik di `b3` (payoff).
5. **Weapon & Grip Lock:** nyatakan jumlah tepat dan posisi genggaman senjata pada aset dan beat (*"exactly ONE staff gripped firmly with both hands at the middle third"*) agar senjata tidak berubah atau mengganda.


## 13. Grammar Tempur Pahlawan Super (2026-12-20)

Berlaku untuk mode pahlawan super Pertarungan Sang Pahlawan dan adegan
berkekuatan lain. Pola ini hasil sintesis riset repo publik
2026-12-20, ditulis ulang sebagai aturan sendiri: canon set dan
rantai frame, empat beat tempur, timing strike, state keluar, dan
power ledger berbayar.

- **Empat beat wajib per pertukaran berkekuatan:** setup (eye-line,
  stance, foot anchor, jarak), force (sumber gaya terlihat dan arah
  travel), reaction (respons kepala, bahu, pinggul lawan dan hasil
  spasial), recovery (landing, napas, posisi akhir). VFX tidak
  boleh menggantikan mekanik tubuh.
- **Timing strike:** kontak utama 0,4 sampai 0,8 detik per strike,
  dengan anticipation sebelum kontak, impact terbaca, recovery
  sesudahnya, dan stillness 0,3 sampai 0,5 detik sebelum serangan
  penentu. Audio impact sinkron pada tiap kontak yang diklaim.
- **Field manifest tempur berkekuatan:** `foot_anchor`,
  `weight_transfer`, `vfx_source`, `contact_point`,
  `opponent_reaction`, `recovery_landing`, `power_tier`,
  `power_cost`, `destruction_scale`, dan `counter_introduced`.
  Field kosong pada klip berkekuatan diperlakukan merah sampai
  checker menegakkannya.
- **Kekuatan tetap membumi:** terbang bebas, aura api tegak, bola
  energi generik, dan slow-motion seluruh klip bukan bahasa baku
  Sang Pahlawan. Wujud sahnya adalah napas, debu, kain sarung, getar jam,
  garis jalur serangan sesaat, ayunan berjangkar nyata, dan jatuh
  terarah yang tetap tunduk gravitasi. Maks satu gerak vertikal
  atau ayunan per klip.
- **Harga sesudah kontak:** frame harga wajib terbaca dalam dua
  detik sesudah kontak berkekuatan. Reaksi lawan tetap lebih besar
  atau sama dengan ayunan hero, hero tetap tenang, dan state
  kerusakan kostum, senjata, retakan, serta arena terbawa ke klip
  berikutnya melalui Join Contract.
- **Beban klip:** perubahan tier menambah skor beban klip 1 dan
  kehancuran D3 menambah 1, plafon skor beban tetap berlaku.
  Pilot wajib memilih klip naik tier, transformasi senjata, atau
  state permanen baru bila klip itu risiko sistemik tertinggi.

## 14. Senjata Tongkat Terkunci Mode Pahlawan (nama dari bible proyek)

Berlaku untuk mode pahlawan super yang bible proyeknya menetapkan
senjata tongkat terkunci (`project.weapon_lock.name`, placeholder
`"<nama-senjata-proyek>"` wajib diganti nama bible sebelum
generate). Di mode ini senjata baku adalah tepat satu senjata
tongkat terkunci itu — bukan senjata lain dan bukan tema visual
yang dilarang bible proyek. Inti universal tidak membawa nama/
canon senjata serial pemilik mana pun.

- **Grip lock:** manifest dan prompt menyebut tepat satu senjata
  terkunci proyek, genggaman tangan kanan pada sepertiga tengah
  batang, arah mata senjata, dan state inti energi. Tangan kiri
  bebas untuk jaga silat, trapping, dan tangan rapat.
- **Empat mode gerak:** tusuk lurus jarak menengah dengan langkah
  diagonal, sapuan busur rendah untuk keroyokan, tangkis batang
  melawan senjata lawan, dan finisher mata tombak plasma hanya
  pada klimaks. Satu klip 10 detik memuat satu pertukaran utama.
- **Jarak adalah mekanik:** senjata tongkat menang di jarak
  menengah dan kalah di jarak sangat rapat; lawan yang berhasil
  masuk melewati mata senjata memaksa pahlawan memakai batang
  pendek, siku, dan tangan rapat. Kelemahan jarak ini wajib
  terlihat, bukan ditutup efek energi.
- **Energi terukur:** mata senjata menyala penuh hanya saat
  kontak atau finisher, meredup saat jeda napas. Jejak cahaya
  mengikuti jalur mata senjata dan tidak menutupi wajah atau
  titik kontak. Transformasi teleskopik (bila bible
  menetapkannya) maks satu kali per klip di jeda napas.
- **Harga dan state:** retak armor, redup inti energi, robek
  elemen outfit, dan kerusakan arena terbawa antar-klip lewat
  Join Contract. Frame harga terbaca dalam dua detik sesudah
  kontak berkekuatan.

## 15. Jarak Tempur dan Ketegangan Berdekatan (2026-12-20)

Pelajaran pemilik dari episode sebelumnya: duel kadang sangat
cepat dan membabi buta, lalu tiba-tiba dua musuh berdekatan santai
seolah bukan musuh dan tidak ada konflik. Itu dilarang. Setiap
adegan tempur wajib punya jarak tempur yang disengaja, terbaca,
dan berubah hanya karena sebab.

### Lima zona jarak tempur

- **J0 Kontak rapat, 0 sampai 0,5 meter:** hanya trapping, kunci
  lengan, dorongan, dan perebutan senjata. Wajib ada kontak fisik
  atau senjata terarah pada tiap detiknya. Maks 2 detik berturut
  tanpa kontak, lalu wajib pisah atau kontak lagi.
- **J1 Jarak pukul, 0,5 sampai 1,5 meter:** pukulan, tendangan,
  siku, dan tangkisan. Kedua tokoh wajib kuda-kuda, tangan jaga
  naik, tatapan terkunci, dan berat badan siap bergerak.
- **J2 Jarak senjata, 1,5 sampai 3 meter:** zona baku senjata
  tongkat terkunci proyek dan gada rantai. Mata senjata selalu
  mengarah ke lawan, celah
  kosong di antara mereka adalah ruang ancam yang terbaca.
- **J3 Jarak ancam, 3 sampai 6 meter:** jeda napas, dialog pendek,
  membaca lawan, dan persiapan serangan. Senjata tetap terangkat,
  tubuh menyamping, tidak pernah berdiri santai menghadap kamera.
- **J4 Jarak kejar, di atas 6 meter:** pengejaran, serangan jarak
  jauh, dan penyelamatan. Arah lari dan sasaran selalu jelas.

### Hukum anti-berdekatan-santai

- Musuh tidak pernah berada dalam J0 atau J1 tanpa satu dari tiga
  penanda konflik yang terbaca: kontak fisik, senjata terarah ke
  lawan, atau kuda-kuda dan tangan jaga dengan tatapan terkunci.
  Tanpa penanda itu, frame dinyatakan gagal QC.
- Dialog musuh hanya sah pada J3/J4 (koreksi pemilik 2026-12-20
  di bagian DIALOG MUSUH DARI JARAK JAUH di bawah menggantikan
  pengecualian J1 bersenjata yang lama). Dialog tatap muka santai
  antara musuh dilarang.
- Perubahan zona jarak wajib punya sebab terlihat: serangan
  memaksa mundur, tangkisan membuka celah, lompatan masuk, atau
  terpental. Tokoh tidak teleport mendekat atau menjauh antar-beat.
- Sesudah kontak keras, wajib ada pemisahan jarak yang terbaca
  sebelum pertukaran berikutnya, supaya penonton membaca siapa
  menang posisi. Duel membabi buta tanpa pemisahan dilarang.
- Kecepatan duel dibatasi keterbacaan: satu pertukaran utama per
  klip, strike 0,4 sampai 0,8 detik, lalu recoil dan pemulihan
  posisi. Serangan beruntun hanya bila tiap kontak terbaca.
- Sekutu boleh berdekatan santai hanya sesudah konflik klip itu
  selesai terbaca, misalnya musuh tumbang atau mundur. Selama
  musuh masih mengancam, sekutu pun wajib kuda-kuda jaga.
- Kamera menjaga celah jarak tetap terlihat: pada J2 dan J3 kedua
  tokoh dan ruang kosong di antaranya masuk frame. Close-up hanya
  pada J0 dan J1 saat kontak atau reaksi.

### Field manifest wajib

Tiap beat tempur menulis `combat_distance_in`, `combat_distance_out`
(J0 sampai J4), `distance_change_cause`, dan `tension_marker`
(kontak, senjata_terarah, atau kuda_kuda_tatapan). Beat J0 atau J1
tanpa tension_marker diperlakukan merah sampai checker
menegakkannya. QC memeriksa frame 1 fps: jarak terbaca, penanda
konflik ada, dan perubahan jarak punya sebab.

## 16. Ritme Pertukaran dan Efek Kontak (2026-12-20)

Ritme baku satu pertukaran: ancam terbaca, masuk jarak, kontak
0,4 sampai 0,8 detik, recoil lawan, pemisahan jarak, posisi akhir
siap. Kecepatan naik hanya pada klimaks dan tetap satu kontak
utama yang terbaca per beat. Efek kontak wajib menunjukkan sumber
gaya, jalur serangan, titik kena, reaksi tubuh, debu atau
percikan searah gaya, dan landing. Cahaya senjata menerangi
wajah lawan dan tanah pada frame kontak tanpa menutup titik kena.
Suara mengikuti ritme: hening ancam, hentak kontak, napas
pemulihan. Musik tidak menutupi hentak dan dialog jeda napas.

## DIALOG MUSUH DARI JARAK JAUH (2026-12-20)

Dialog dengan musuh hanya dari jarak jauh J3 3 sampai 6 meter
atau J4 di atas 6 meter, shot wide kedua tokoh full-body dengan
celah kosong besar terbaca di antara mereka, senjata terarah dan
tatapan terkunci. Dilarang dialog musuh jarak dekat, close-up
wajah musuh berdekatan lawan, atau dua wajah musuh dalam satu
frame rapat. Musuh hanya mendekat untuk kontak tempur, sesudah
kontak wajib memisah lagi sebelum dialog berikutnya. QC frame
dialog musuh tanpa celah jarak terbaca adalah merah, retake.

## HADAP MUSUH DAN RANTAI KLIP (koreksi pemilik 2026-12-20)

Selama adegan konflik, tokoh utama tidak boleh membelakangi musuh.
Dada, wajah, tatapan, dan senjata selalu menghadap musuh. Mundur
hanya mundur hadap musuh atau menyamping diagonal sambil menatap
musuh, tidak berlari membelakangi musuh, tidak menoleh pergi saat
musuh mengancam. Frame tokoh utama membelakangi musuh adalah QC
merah wajib retake.

Setiap klip adalah lanjutan langsung klip berikutnya: frame akhir,
posisi tokoh, jarak tempur, kostum, luka, senjata, cahaya, dan arah
hadap klip N menjadi frame awal klip N+1 tanpa lompatan. Generate
berurutan memakai frame akhir klip sebelumnya sebagai anchor,
dilarang generate klip lepas yang posisinya tidak nyambung.

## Rhythm ladder + style/action block
Ritme tempur bertangga, bukan seragam: 4,4,3,2,1,jeda,2 detik
(drama) atau 3,2,1.5,1,0.5,2 (klimaks); shot 1-3 detik
cut-on-action, kontras skala close-up/wide/aerial, debu/puing
jembatan antar-klip. Prompt dipisah style block terkunci
(tokoh, kostum, lingkungan, cahaya — identik tiap shot) dan
action block berganti; hanya action + kamera yang berubah.
Parameter optik nyata (lensa mm, Kelvin, shutter) mengganti
kata sifat kosong; "8k/masterpiece/ultra realistic" dilarang.
Potongan mengikuti beat skor (`tools/beat_map.py`), struktur
ramah loop untuk reel.

## Efek tempur realistis + dialog simultan (v1.17.0, vonis pemilik 2026-12-20)

Pilot komedi/anime gagal: efek tempelan game/kartun. Hukum:
manusia asli kulit/pakaian nyata; kekuatan (lengan karet,
energi, aura) wajib interaksi fisik — cahaya memantul
kulit/pakaian/tanah, debu/kerikil/angin, getaran kamera,
motion blur, efek berkedip tidak bersih sempurna. Keyframe
tempur fotorealistik dokumenter, bukan wow bersih. Gate
mesin `vfx_realism` (mode live_action + enam field true);
"cartoon physics"/"fisika kartun" dilarang di jalur
realistis. Dialog dalam 10 detik disampaikan **dengan**
kecepatan tempur: sambil menghindar/menangkis/meluncur di
micro-jeda napas, face-to-face eyeline saat baris terucap,
kontak membingkai baris (di luar ±0,2 dtk), min 4 kontak
per klip berdialog, beat berdialog `action_continues:
true`. Tokoh berhenti bicara = dialog menghentikan tempur
= gagal.
