---
name: "sutradara-film"
description: "SUTRADARA FILM — Menghidupkan episode: progresi lokasi, variasi shot, kurva intensitas, blocking. Pakai sebelum menulis naskah/manifest episode atau film pendek apa pun, saat cerita terasa datar/latar sama terus, dan saat memilih shot per klip. Jangan pakai untuk generate klip itu sendiri (pakai standar-produksi-video) atau naskah serial canon tanpa membaca serial-pahlawan dulu."
---

# SUTRADARA FILM — Episode Hidup, Bukan Latar Sama 12 Klip

Diadaptasi 2026-12-18 dari repo MIT `jethac/open-cinema-skills`
(film-director + cinematography), `ilkaydemiralay/vision_art_creator`
(creator-director/production-designer), dan
`jtydhr88/screenwriting-skills` (series engine/scene craft),
disesuaikan format micro-drama 12 klip × 10 detik vertikal.
Preset kamera: [references/camera-presets.md](references/camera-presets.md).

## Kontrak pemakaian

**Presedensi global (AGENTS.md Bagian 0, identik di semua skill):** (1) keselamatan dan izin pemilik pada tugas ini; (2) `AGENTS.md` untuk perilaku agent; (3) skill genre/episode spesifik, dengan master bible/state episode sebagai sumber fakta canon; (4) `standar-produksi-video` sebagai standar umum; (5) lampiran, contoh, dan pelajaran bertanggal. Amendemen menandai `[DIGANTI: ...]` atau menghapus aturan lama, bukan menumpuk. Canon tokoh: state episode/master bible menang; tokoh mati tidak dihidupkan kembali tanpa keputusan eksplisit pemilik tercatat di bible.

- **Scope:** penyutradaraan episode/film pendek (progresi lokasi,
  shot, blocking, kurva) sebelum naskah/manifest dikunci. Cerita/
  dialog kanonik milik `narasi-micro-drama`/`serial-pahlawan`
  (ringkasan di sini: larangan "Antre. Satu-satu." + 5 pintu +
  tempur bercerita); koreografi milik `tempur-sinematik`;
  manifest/checker milik `kompilator-narasi-prompt`. Contoh tokoh/
  lokasi serial adalah lampiran serial, canon mengikuti master
  bible; lingkungan pemilik lampiran opsional, bukan hukum.
- **Format:** rasio/jumlah klip mengikuti brief dan
  `project.format.aspect_ratio` manifest; contoh 12 klip × 10 dtk
  di skill ini diskalakan proporsional untuk n klip lain, bukan
  dipaksa. Kuota generate maks 6 klip sukses per instruksi pemilik yang mengizinkan generate
  (retake sukses menghitung sama); rantai serial tidak
  diparalelkan; generator menolak 403/kuota = berhenti, jangan
  ulang permintaan sama pada giliran sama, laporkan error persis.
- Input wajib: premis episode, tokoh + janji cerita yang harus
  dibayar, format (durasi, rasio, jumlah klip), lokasi canon
  yang wajib hadir sebagai ikon.
- Keluaran wajib: peta progresi lokasi, kurva intensitas,
  tabel shot per klip (ukuran shot, gerakan kamera, cahaya,
  fungsi dramatis), daftar referensi gambar yang benar-benar
  dibutuhkan.
- Larangan mutlak: satu latar dipaksa 12 klip; semua klip
  wide shot aksi intensitas sama; referensi latar yang sama
  ditempel ke semua klip; kata sifat kosong ("sinematik,
  epik, dramatis") menggantikan bahasa kamera konkret.
- Gerbang lolos: checklist variasi di bawah hijau sebelum
  naskah/manifest dikunci. **Lolos** = semua kuota/aturan terukur
  terpenuhi; pelanggaran tertulis dengan alasan = lolos dengan
  peringatan; kuota jebol tanpa alasan = gagal, perbaiki tabel
  shot. **Pilot** = klip risiko terbesar, bukan klip pertama.

## Prinsip sutradara

1. **Satu klip = satu bukti dramatis.** Tiap klip membuktikan
   satu hal: hubungan berubah, kekuasaan bergeser, tujuan
   baru, atau akibat terlihat. Klip yang hanya mengulang
   keadaan klip sebelumnya dipotong/digabung.
2. **Prioritas potong Walter Murch:** emosi > cerita > ritme >
   eye-trace > ruang 2D/3D. Cut karena perasaan berubah,
   bukan karena 10 detik habis.
3. **Geografi perjalanan, bukan arena.** Episode adalah
   perjalanan melewati tempat: tokoh bergerak dari zona ke
   zona, tiap zona memberi mekanik aksi dan makna baru.
   Ikon canon (balai desa) hadir sebagai jangkar di latar
   sebagian klip, bukan wallpaper semua klip.
4. **Kurva intensitas bernapas.** Aksi terus-menerus = datar.
   Pola sehat 12 klip: hook dampak, naik, jeda napas pendek
   yang tetap bergerak (reaksi, keputusan, perjalanan),
   naik lebih tinggi, klimaks, ekor cliffhanger. Jangkar
   intensitas: **1** napas/perjalanan, **2** ancaman terlihat,
   **3** kontak tanpa harga, **4** kontak + harga/keputusan,
   **5** klimaks harga permanen/cliffhanger. **Puncak = 5 saja**;
   maks 3 klip intensitas 5 berturut-turut.
5. **Bahasa kamera konkret:** ukuran shot + gerakan termotivasi
   + sudut + cahaya. Contoh: "close-up 85mm push-in lambat,
   cahaya lampu minyak hangat" mengalahkan "sinematik epik".

## Aturan anti-latar-sama (gerbang)

- **Zona** = ruang dengan mekanik aksi + palet cahaya berbeda;
  pindah ruangan dalam bangunan sama bukan zona baru kecuali
  mekaniknya berubah. Minimal **3 zona lokasi** per episode
  2 menit (mis. dalam gudang → halaman pasar → atap/tebing),
  maksimal **4 klip berturut-turut** di zona yang sama; batas 4
  boleh dilampaui hanya klimaks satu lokasi dengan shot/eskalasi
  berubah tiap klip dan alasannya tertulis di tabel shot.
- Referensi gambar latar hanya untuk klip establishing zona
  itu; klip lain memakai referensi tokoh + deskripsi zona
  singkat, agar generator bebas menghidupkan latar dan
  anggaran prompt hemat untuk aksi/performa.
- Tiap zona wajib: mekanik aksi khas (pijakan, ketinggian,
  kerumunan, air, api, ruang sempit), palet cahaya sendiri,
  dan kehidupan latar (warga beraktivitas, hewan, cuaca,
  benda bergerak) yang berubah antar klip.
- **Busur cahaya/waktu:** episode bergerak (sore → senja →
  malam lampu menyala, atau cerah → hujan), bukan satu
  langit beku 2 menit.
- **Kuota ukuran shot 12 klip:** maks 5 wide, min 3 medium,
  min 2 close-up/insert (wajah, tangan, benda janji), min 1
  shot sudut tak biasa (atas, bawah, POV, lewat bahu). Ukuran
  dihitung dari **shot dominan ≥6 dtk per klip**; shot sisipan
  <2 dtk tidak masuk kuota. Dua klip berturut-turut tidak boleh
  ukuran+gerakan sama. Beat kontak medium-wide tempur tidak
  membatalkan kuota ini: beat dialog/geografi memakai ukuran lain.
- Transisi antar zona adalah beat cerita (kejar, jatuh,
  pintu terbuka, portal), bukan cut diam.

## Blocking & performa

- Tulis siapa frame-kiri/kanan, menatap ke mana, tangan
  melakukan apa. Performa = bisnis fisik kecil (mengikat
  sarung, memegang jam, menahan napas), bukan hanya wajah.
- Dialog dimainkan sambil bergerak **tanpa kontak** di jeda
  napas (definisi `tempur-sinematik` Bagian 1) atau dalam
  close-up reaksi; jangan hentikan dunia untuk bicara. Baris
  pendek tempur ≤8 kata/≤2,0 dtk, 1–2 baris per klip tempur.
- Maks **3 petarung terbaca per frame** (terbaca = wajah/badan
  utuh dikenali), maks 2 penyerang kontak dalam jendela 1 dtk
  yang sama; keroyokan bergantian masuk frame, total penyerang
  terkunci di manifest.

## Workflow

1. Kunci janji episode + fungsi tiap babak (hook, komplikasi,
   pilihan, klimaks, cliffhanger).
2. Gambar peta zona: urutan lokasi, mekanik, cahaya, ikon
   canon muncul di zona mana.
3. Tabel 12 klip: zona, bukti dramatis, ukuran shot, gerakan,
   cahaya, intensitas 1–5. Cek kuota variasi.
4. Tentukan referensi gambar: tokoh selalu; latar hanya
   establishing per zona; properti janji bila perlu.
5. Serahkan ke skill narasi/manifest; pilot tetap klip
   risiko terbesar, bukan klip pertama.

## KETEGANGAN — MUSUH MENANG DULU (2026-12-18, arahan pemilik)
Episode monoton karena hero terus menang: penonton berhenti
takut. Aturan wajib tiap episode:
- **Musuh menang di awal:** 3 klip pertama kubu hero kalah
  terlihat (terpental, senjata lepas, tujuan gagal, sekutu
  dibajak/luka), bukan sekadar "diserang lalu menang".
- **Harga nyata yang tidak reset:** tiap episode ada kerugian
  permanen/semi-permanen (senjata putus, stok hancur, sekutu
  rusak, jam berhenti, bayangan masuk tubuh). Kemenangan
  akhir bersifat sebagian/mahal, bukan bersih.
- **Tangga kalah:** keadaan akhir tiap babak lebih buruk dari
  babak sebelumnya sampai titik terendah di klip 9 dari 12
  (75% episode; proporsional untuk n lain); hero hanya
  membalikkan satu hal, bukan semuanya.
- **Pilihan mustahil:** minimal satu beat hero memilih antara
  dua kerugian (selamatkan warga vs kejar musuh) dan pilihan
  itu berakibat terlihat.
- Cliffhanger = musuh memegang keunggulan baru, bukan hero
  berpose menang. **Skor klip:** +1 kubu yang mencapai tujuan
  klipnya, −1 kubu yang kehilangan harga permanen, seri/harga
  dua arah seimbang = 0; ditulis dua arah di tabel shot dari
  manifest final, bukan rencana. Kubu hero tidak boleh menang
  (skor +1) >2 klip berturut-turut.

## KLIMAKS TRAGIS (2026-12-18, arahan pemilik)
Jangan biarkan episode tanpa klimaks tragis. **Kekerasan
terbaca** harus jelas dan berakibat: dicekik/dilempar/diinjak
sesaat lalu dibalas perlawanan, senjata patah, sekutu tewas
melindungi warga — akibatnya tidak reset episode berikut dan
tokoh mati tidak dihidupkan tanpa keputusan pemilik tercatat.
Batasnya: akibat terlihat (jatuh, senjata patah, napas
tersengal, harga permanen di state) tanpa detail luka/gore dan
tanpa penderitaan berkepanjangan >1 dtk; kematian ditunjukkan
keputusan + sunyi + benda peninggalan, bukan tubuh rusak.
Kematian dipakai hemat: korban dipilih yang kehilangannya
mengubah barisan sekutu dan tema. Hero ksatria tidak terkapar
pasif >1 dtk dan harus terlihat nyaris kalah permanen sebelum
klimaks sambil tetap melawan, bukan hanya kalah poin.

## PELAJARAN EP.4 — PENYUTRADARAAN URUTAN (2026-12-18)
Film terasa tidak urut bila tiap klip adalah adegan mandiri.
Sutradara wajib mengunci sebelum generate:

- Tabel sebab-akibat 12 klip: tiap baris "karena itu /
  tetapi", tidak ada klip yang bisa ditukar urutannya tanpa
  cerita rusak. Tes tukar urutan adalah tes kualitas naskah.
- Match on action antar klip, eyeline konsisten, sumbu 180
  derajat rute tidak dilanggar, establishing tiap zona baru.
- Dialog adalah jembatan cerita, bukan hiasan: baris dialog
  menyebut tujuan/keputusan yang menggerakkan klip berikut.
- Transkrip dialog terverifikasi sebelum rakit; dialog yang
  tidak terdengar persis membuat penonton kehilangan urutan.

## PELAJARAN EP.4 — KETEGANGAN DARI PERLAWANAN (2026-12-18)
Musuh menang dulu tetap berlaku, tetapi hero yang hanya
menerima pukulan membunuh ketegangan. Sutradara mengunci
kurva tiap klip kalah: musuh dominan -> hero melawan sengit
dan sempat nyaris membalikkan -> musuh eskalasi -> harga
permanen. Penonton tegang karena hasil belum pasti sampai
detik terakhir klip, bukan karena hero menderita lama.
Skor per klip ditulis dua arah: apa yang dimenangkan musuh
dan apa yang berhasil direbut/dirusak hero dalam kekalahan itu.

## DIALOG NYAMBUNG & ADEGAN PENDUKUNG (2026-12-18, pemilik)
Dialog "Antre. Satu-satu." dan variannya dilarang di episode
selanjutnya, begitu pula one-liner generik tanpa pemicu/sasaran/
akibat. Sutradara mengunci tiap baris dengan uji 5 pintu
(pemicu terlihat, sasaran hadir/eyeline, mengubah keadaan, hanya
tokoh+momen itu, akibat terlihat; detail kanonik skill narasi/
serial). Blocking wajib menyediakan tiga shot logika: pemicu ->
baris -> reaksi/akibat — boleh dalam satu take bila kamera/
eyeline memperlihatkan ketiganya berurutan; cut hanya bila tidak
terbaca dalam satu framing. Dialog di jeda napas
antar-pertukaran, 1–2 baris pendek (≤8 kata) per klip tempur.
Eksposisi misi lewat kartu/subtitle/dialog sebab-akibat;
meter overlay deterministik; state permanen benda besar; pilot
klip state/dialog tersulit; QC sambungan+transkrip sebelum rakit.
Ksatria dibuktikan keputusan dan harga, bukan slogan.

## TEMPUR BERCERITA — SUTRADARA MENJAGA PENONTON PAHAM (2026-12-18)

Pemilik: penonton bingung isi cerita sehingga tidak menarik;
pertempuran harus banyak, diimbangi dialog pembawa narasi.
Sutradara mengunci rasio dan kejelasan sebelum generate.
Rasio n klip (persis checker): klip kontak ≥ceil(2n/3), klip
berdialog ≥ceil(5n/6), total baris n..ceil(4n/3), 1–2 baris
pendek per klip; 12 klip = ≥8 kontak, ≥10 dialog, 12–16 baris,
maks 2 tanpa dialog yang sebab-akibat visualnya tak ambigu.
Klip kontak dihitung dari bukti kontak manifest, bukan label.

Tiap klip tempur membawa satu **info baru** (keinginan, aturan,
harga, pengkhianatan, kelemahan, relasi) yang mengubah keputusan
klip berikut, ditulis "penonton kini tahu X, karena itu tokoh
melakukan Y"; **filler** = info kosong/sama persis klip
sebelumnya, maks 1 berturut-turut. Blocking pola: serangan -> jeda napas
dialog sebab dengan eyeline -> balasan membuktikan/membantah
dialog -> akibat/harga. Dialog adalah senjata tokoh
berkepentingan, bukan ceramah dan bukan slogan; uji 5 pintu
tetap berlaku. Nama + peran disebut saat pertama tampil episode
itu; aturan diulang bervariasi dialog/visual/subtitle/akibat.

Tabel info per klip wajib di shot list: info masuk, dialog/
visual pembawa, akibat. Uji penonton awam sesudah klip 3/6/9/12:
catat 4 jawaban satu kalimat (siapa mau apa, kenapa bertarung,
apa taruhannya, apa berubah); jawaban "tidak tahu" = naskah
belum kunci. Bila gagal, sutradara memindahkan info ke dialog
konflik klip itu — bukan menambah penjelasan di akhir. Contoh arah: C03
aturan tagihan Nyai, C05 kelemahan tanduk, C08 bracer sebagai
rem, C10 Siluet asli melawan dari dalam; tiap baris mengubah
serangan/keputusan berikutnya.

## PELAJARAN EP.7 — ANGGARAN BEBAN KLIP (2026-12-18, P1)

Bukti Ep.7: hook C01 memuat 5 peristiwa dalam 2 detik, C02 memuat
9 kontak + 2 gigitan + evakuasi, dan C11 adalah klip terpadat
(relight, 9 kontak, tendang tali, 2 dialog, dentang, mata retak,
horde mundur) — sebab-akibatnya berisiko tidak terbaca.

- Setiap klip 10 detik dihitung **skor beban** di shot list:
  skor = jumlah kontak terencana + gigitan terbaca + baris dialog
  + perubahan state permanen (properti putus/hancur, tokoh
  berubah, zona berubah permanen).
- **Plafon beban klip tempur/horor-aksi: skor ≤12.** Klip di atas
  plafon wajib dipecah ke klip lain atau dikurangi (kontak,
  gigitan, dialog, atau state dipindah) sebelum manifest dikunci;
  pengecualian hanya keputusan pemilik tertulis di laporan.
- **Hook 2 detik pertama: maks 2 peristiwa terbaca.** Peristiwa
  lain dipindah sesudah detik ke-2; hook yang menumpuk peristiwa
  terbukti mengaburkan janji episode.
- Satu beat tidak memuat dua peristiwa penentu bersamaan
  (gigitan + dialog, kontak penentu + perubahan state besar);
  peristiwa penentu mendapat beat restraint-nya sendiri
  (lihat Tata Bahasa Gigitan `tempur-sinematik`).
- Skor beban tiap klip ditulis di tabel info shot list; klip
  berskor tertinggi adalah kandidat pilot risiko sistemik
  (lihat `serial-pahlawan`).

## Pembaruan 2026-12-18 — LAPISAN CRAFT BLOCKBUSTER (bedah repo GitHub)

Sumber mekanik (dibaca, ditulis ulang bahasa sendiri, bukan disalin):
AustinZ21/cinematic-skills (shot-director), Rylaispirit/cinematic-video-prompt-skill,
aicontentskills/ai-video-storyboard-skill, Adityaraj0421/ai-cinematic-video-director,
atomcut/soundexpert, dungnotnull/sound-design-foley-assistant,
damionrashford/media-os ffmpeg-lut-grade, ChauesPrinciple/Tokyo-in-Film color-grading.
Klaim "setara blockbuster" hanya setelah pemilik menilai hasil.

### Bahasa kamera yang bisa dieksekusi generator
Tiap shot ditulis: kamera mulai di mana, bergerak bagaimana, berhenti
di mana, dan apa yang tidak boleh berubah. Bukan "cinematic premium
camera work". Satu gerakan kamera per klip, satu aksi utama per klip,
maks ±8 kata kunci teknis; cahaya wajib cocok cuaca/waktu; gaya-warna-
mood menunjuk arah yang sama. Progresi shot: establishing lebar ->
medium aksi -> close-up reaksi -> insert/cutaway detail. Aturan 180
derajat: kamera satu sisi garis aksi sepanjang adegan kecuali dilanggar
sengaja dan dicatat; arah gerak tokoh konsisten antar-klip.

### Kunci tema visual episode
Sebelum shot pertama, kunci: palet 60/30/10 (dominan/sekunder/aksen),
gaya cahaya (motivated practical: lampion, obor, senja), karakter
lensa (35mm, depth), look film (grain halus, highlight roll-off lembut,
shadow tint), bahasa gerak kamera. Setiap prompt klip menghormati
kunci ini; konsistensi antar-shot lebih penting daripada satu shot
sempurna. Deskripsi tokoh identik kata-per-kata antar-klip.

### Warna: koreksi dulu, grade kemudian
Urutan tidak bisa dibalik: koreksi (cast, eksposur, konsistensi antar
klip) -> grade kreatif (mood). Teal-orange dipakai halus: shadow ke
teal, highlight ke oranye, intensitas LUT 30-70% bukan 100%. Skin tone
tetap natural; grade ekstrem adalah pilihan gaya, bukan standar pro.

### Suara: lima stem + cue sheet
Rancang per adegan lima stem: dialog, foley, FX, ambience, musik.
Spotting: tandai tiap momen kontak/apex/frame pertama terlihat.
Suara hero moment diberi perlakuan berlapis transient-body-tail;
keheningan adalah cue yang dirancang, bukan kekosongan. Mix: dialog
di depan, musik ducking di bawah dialog, target loudness platform
(LUFS) + true-peak ceiling, cek hasil decode. Dampak tanpa bunyi
sinkron terasa tanpa berat.

### Editing sebagai jembatan
Transisi antar-klip dirancang: sound bridge, match cut posisi tubuh,
perpindahan benda, dampak dinding, tatapan, benturan senjata, garis
jatuh, foreground wipe. Klip tidak berdiri sendiri; akhir klip adalah
awal klip berikut (posisi, arah, napas, kerusakan menumpuk).

### Standar Layar Lebar & Cinema Director Gate (`16:9` / `2.39:1`)
Untuk proyek film layar lebar / serial bergaya Hollywood & Netflix (atau saat `project.cinema_director_gate: true` di `manifest.json`), sutradara wajib mengunci empat elemen ini per klip sebelum manifest masuk kompilator:

1. **3-Layer Depth Staging (`depth_layers`):** Setiap prompt/klip wajib mendefinisikan tiga lapis ruang nyata — `foreground` (elemen bingkai dekat lensa/siluet), `midground` (subjek & aksi utama), dan `background` (arsitektur/kedalaman cahaya/kabut) — agar frame tidak terlihat datar.
2. **Kunci Sumbu 180° (`screen_direction`):** Catat arah gerak/hadapan dominan per klip (`left_to_right`, `right_to_left`, `toward_camera`, `away_from_camera`, `locked_axis`) sehingga adegan dialog/aksi tidak mematahkan orientasi ruang penonton.
3. **Color Script 3 Babak (`color_mood`):** Pilih resep palet & kelvin dari [references/camera-presets.md](references/camera-presets.md) (`act1_cold_mist`, `act2_sodium_tension`, `act3_climax_contrast`, `resolution_golden_dawn`) agar seluruh klip satu episode konsisten saat grading.
4. **Rantai Sebab-Akibat (`causal_link`):** Setiap klip wajib menyatakan hubungan kausal dari klip sebelumnya dalam pola *"Karena X → maka Y, tetapi Z"* — bukan sekadar urutan kejadian terpisah.

### Director's Book & Matriks Pemulihan Kegagalan (*Failure-Mode Recovery*)
Sebelum menyusun `manifest.json`, buat **Director's Book 1 halaman** (lihat contoh [examples/contoh-directors-book.md](../../examples/contoh-directors-book.md)) yang mengunci motif visual, Color Script 3 babak, peta blocking sumbu 180°, dan rencana audio 4 lapis.

Bila hasil generate klip gagal QC, jangan mengulang prompt secara acak — gunakan diagnosa terarah berikut:

| Kegagalan Teramati | Penyebab Akar | Perbaikan Wajib Sebelum Retake |
|---|---|---|
| **Wajah / kostum tokoh berubah (*drift*)** | Kamera terlalu cepat/orbital + referensi tidak dikunci | Pakai `still-first` keyframe, ganti ke `locked tripod` / `slow dolly push-in`, pastikan sheet state episode terlampir |
| **Eyeline / arah serangan terbalik** | Kamera menyeberangi garis aksi 180° | Kunci `screen_direction` identik dengan klip sebelumnya atau sisipkan klip insert properti sebagai jembatan |
| **Frame terlihat datar / murah** | Tidak ada pemisah ruang & cahaya | Tambahkan elemen `foreground` buram + `rim light` terpisah dari `background` kabut/lampu praktis |
| **Gerakan kaku / robotik** | Terlalu banyak aksi dalam 10 detik | Kurangi menjadi 1 aksi utama + 1 gerakan kamera tunggal; turunkan beban skor klip ≤12 |
| **Audio terasa kosong / bentrok** | Tidak ada jeda napas & layer foley | Sisipkan jeda napas `>=0.8s` sebelum/sesudah dialog dan pisahkan 4 stem (*Room Tone, Foley, LFE, Score*) |

### Protokol Anti-Character-Drift (*Keyframe-First, Anti-Identity-Bleed & QC 5 Titik*)
1. **Kunci `character_lock_gate: true`:** setiap tokoh non-crowd di `manifest.json` wajib melampirkan `reference_file` + `sha256` serta `passport` minimal 6 kata jangkar wajah, tutup kepala/rambut, kostum, dan aksesori khas (jam/senjata).
2. **Keyframe-First (`Still-First → I2V`):** klip pembuka zona atau klip dengan ≥2 tokoh wajib menghasilkan 1 gambar keyframe terlebih dahulu, verifikasi wajah & kostum terhadap `reference_file`, barulah jalankan **Image-to-Video (`I2V`)** dengan gerakan kamera ringan (`locked tripod` / `slow dolly push-in`).
3. **Anti-Identity-Bleed (≥2 Tokoh per Frame):** pisahkan posisi kiri vs kanan secara eksplisit pada deskripsi beat serta tambahkan `no face swap, no outfit blending` pada `negative_lock`.
4. **QC 5 Titik Identitas (`tools/contact_sheet.py` pada 0s, 5s, 10s):** periksa (1) wajah/kacamata/jenggot, (2) tutup kepala/rambut, (3) baju/atasan, (4) aksesori kunci, dan (5) palet warna kostum. Jika satu saja meleset, stop dan *retake* klip tersebut sebelum lanjut ke klip berikutnya (`N → N+1`).




## BLOCKING KONTINUITAS (2026-12-19)

Staging per zona diputuskan sekali: set lokasi, posisi
kiri/tengah/kanan tiap tokoh, arah hadap, arah layar. Kalimat
staging disalin verbatim ke prompt keyframe dan video semua klip
di zona itu. Zona layar tokoh terkunci sepanjang episode;
perubahan posisi hanya karena peristiwa terlihat di klip dan
terbawa ke klip berikut lewat Join Contract. Shot size bervariasi:
establishing saat ganti zona, tidak tiga shot seukuran berturut.

## IDENTITAS VISUAL MODE PAHLAWAN SUPER (dari bible proyek)

Siluet, outfit, emblem, palet, dan senjata mode ini adalah canon
bible proyek masing-masing — sutradara menegakkan konsistensinya,
bukan membawa canon serial lain (pintu masuk `START-HERE.md`;
mode dialog `contract/dialog-mode.md`).

- Siluet baku mode pahlawan ditetapkan bible/sheet proyek
  (penutup kepala, emblem, jubah/aksesoris gerak bila ada, dan
  senjata terkunci proyek `project.weapon_lock.name` diagonal).
  Siluet harus terbaca pada frame kecil sebelum detail armor
  dibaca.
- Elemen gerak outfit (jubah/syal/aksesoris bible) adalah penanda
  gerak, bukan hiasan: arah kibas mengikuti arah langkah dan
  angin adegan, tidak menutupi mata senjata atau wajah pada
  frame kontak.
- Mata senjata berenergi (bila bible menetapkannya) adalah titik
  terang utama frame tempur; pencahayaan wajah tetap terbaca dan
  emblem dada tidak mengalahkan ekspresi. Shot pembuka zona
  memperlihatkan outfit utuh, shot kontak menjaga titik benturan
  di sepertiga tengah frame.
- QC identitas mode ini memeriksa wajah, outfit, emblem, palet,
  elemen gerak, dan tepat satu senjata terkunci proyek terhadap
  sheet terkunci; motif/pakaian yang dilarang bible adalah
  kegagalan identitas pada mode ini.

## JARAK TEMPUR DALAM BLOCKING (2026-12-20)

Blocking duel memakai lima zona jarak tempur J0 sampai J4 dari
skill `tempur-sinematik`. Sutradara menentukan zona tiap beat
sebelum shot list: J0 kontak rapat, J1 jarak pukul, J2 jarak
senjata, J3 jarak ancam untuk dialog, J4 jarak kejar. Musuh tidak
pernah diblok berdekatan santai tanpa kontak, senjata terarah,
atau kuda-kuda dan tatapan terkunci. Perubahan zona adalah
peristiwa blocking dengan sebab terlihat dan terbawa antar-klip.
Shot dipilih menjaga celah jarak terbaca pada J2 dan J3, close-up
hanya kontak dan reaksi pada J0 dan J1.

## TEMPO, RITME, DAN PENCAHAYAAN SINEMATIK (2026-12-20)

- **Kurva tempo episode:** hook cepat 0-2 detik, napas pendek,
  eskalasi, titik terendah melambat, klimaks tercepat tetapi
  terbaca, lalu hening cliffhanger. Tempo tidak datar dan tidak
  membabi buta: tiap klip punya tempo bernama, lambat, sedang,
  cepat, atau hening, dan perubahan tempo punya sebab cerita.
- **Ritme dalam klip 10 detik:** ancam, kontak, recoil, pemulihan,
  posisi akhir. Satu pertukaran utama, strike 0,4 sampai 0,8 detik,
  jeda napas sebelum dan sesudah kontak untuk dialog dan reaksi.
  Potong pada dampak atau pada perubahan jarak, bukan acak.
- **Pencahayaan termotivasi:** tiap zona punya satu sumber cahaya
  utama yang terlihat atau masuk akal, misalnya fajar, lampu
  minyak, emblem, atau mata tombak, ditambah rim light pemisah
  tokoh dari latar. Arah cahaya konsisten antar-klip dalam zona.
- **Busur cahaya episode:** warna dan terang berubah mengikuti
  taruhan, misalnya biru pucat ke oranye fajar ke emas klimaks,
  lalu meredup pada harga. Wajah tetap terbaca pada frame kontak.
- **Efek profesional:** VFX punya sumber gaya, arah, titik kontak,
  reaksi, dan landing. Energi tidak menutupi wajah atau titik
  kontak, partikel mengikuti gravitasi dan angin adegan, dan
  cahaya efek menerangi tokoh serta tanah di sekitarnya.

## DIALOG MUSUH DARI JARAK JAUH (2026-12-20)

Dialog dengan musuh hanya dari jarak jauh J3 3 sampai 6 meter
atau J4 di atas 6 meter, shot wide kedua tokoh full-body dengan
celah kosong besar terbaca di antara mereka, senjata terarah dan
tatapan terkunci. Dilarang dialog musuh jarak dekat, close-up
wajah musuh berdekatan lawan, atau dua wajah musuh dalam satu
frame rapat. Musuh hanya mendekat untuk kontak tempur, sesudah
kontak wajib memisah lagi sebelum dialog berikutnya. QC frame
dialog musuh tanpa celah jarak terbaca adalah merah, retake.

## OUTFIT PENDAMPING TERKUNCI (koreksi pemilik 2026-12-20)

Outfit tiap tokoh pendamping terkunci pada sheet referensi dan
passport kostum di bible proyek. Agent dilarang mengubah potongan,
warna, atau aksesori kostum terkunci antar-klip; perubahan hanya sah
bila tertulis sebagai peristiwa cerita di bible. QC kostum wajib
membandingkan frame terhadap sheet, bukan terhadap ingatan agent.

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
