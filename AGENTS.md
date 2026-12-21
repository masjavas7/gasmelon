# AGENTS.md — Router dan Gerbang

**Pintu pertama repo: `START-HERE.md`**, lalu `contract/CORE.md`
utuh, router genre, baru skill fase. Mode dialog ditentukan
`contract/dialog-mode.md`. Baca file ini utuh sebelum memakai repo. Prinsip: agent tidak
dipercaya mengingat aturan; sistem menegakkannya. Angka ambang
tunggal di `contract/rules.yaml`, skema di
`contract/manifest.schema.json`, versi terkunci di
`skills.lock.json`. Prosa berbeda dengan kontrak = kontrak menang.

## Visi & Misi (jiwa repo)

**Visi:** gasmelon adalah rumah produksi film AI yang sangat
profesional — melahirkan film pendek orisinal lintas genre
(folklore epik, komedi laga, anime, superhero, dan genre lain)
dengan standar sinematografi, penyutradaraan, karakter,
koreografi, VFX, audio, dan finishing setara produksi film
profesional, yang setiap janjinya kepada penonton dirancang,
diperiksa mesin, dan dibayar tuntas.

**Misi:** (1) memproduksi film yang menarik perhatian publik
dan memicu viralitas sangat tinggi lewat Attention War yang
etis — hook, friction, dan distribusi dirancang sejak brief,
tanpa konflik/komentar/janji viral palsu; (2) setiap fase
0–10 dirancang step by step, sistematik, berurutan, dan
ber-gate, tidak ada fase yang dilompati; (3) tokoh selalu
orisinal atau berlisensi sah (`ip_status` ditegakkan checker);
(4) manifest diperiksa mesin sebelum kuota generate terbakar.

## Protokol wajib generate (gerbang sebelum kuota terbakar)

Sebelum generate gambar/video pertama pada tugas apa pun,
agent WAJIB:

1. Membaca ulang aturan repo ini — file ini utuh,
   `contract/rules.yaml`, skill genre terpilih,
   `still-keyframe-storyboard` (character/scene still,
   storyboard panel, keyframe final), `realisme-sinematik`
   (klip fotorealistik), dan
   `standar-produksi-video` bagian relevan — dan mentaatinya.
   Aturan repo banyak; yang gagal bukan aturannya, melainkan
   agent yang tidak membacanya saat generate. Bukti:
   `docs/PELAJARAN-2026-12-20-PILOT-TEXT-ONLY.md`.
2. Menyusun prompting dulu sampai tuntas: manifest lengkap,
   `tools/check_prompts.py` hijau, prompt hasil render
   `tools/compile_prompts.py`. Prompt karangan bebas di luar
   manifest dilarang.
3. Menyiapkan semua bahan dulu lewat
   `still-keyframe-storyboard`: keputusan shot tertulis
   (ukuran, sudut kamera, lensa, skala berbatas tubuh, audit
   foreground), character still + scene still terkunci,
   storyboard panel berurutan, `reference_file` + sha256 +
   `human_design` tiap tokoh termasuk pembanding skala;
   keyframe final per klip tokoh lolos QC mata 8 aspek +
   uji skala terukur (`keyframe_qc`,
   `approved_by`/`approved_at`).
4. Baru generate: klip tokoh fotorealistik hanya
   `generate_mode: image_to_video`, satu shot, satu gerakan
   utama, bahasa kamera nyata.

Gerbang pra-generate (koreksi 2026-12-20, agent sempat melewati
gerbang repo sendiri): sebelum bakar kredit apa pun agent WAJIB
(a) membaca skill relevan tugasnya — narasi/dialog:
`narasi-micro-drama` + `kompilator-narasi-prompt` +
`gerbang-audio-narasi`; still: `still-keyframe-storyboard`;
realisme: `realisme-sinematik` — (b) menyusun manifest dan
menjalankan checker + estimator dialog sampai hijau, (c) prompt
hanya dari compiler/manifest lolos, prosa bebas dilarang untuk
klip berdialog/fotorealistik, (d) mencatat bukti preflight
(perintah checker + hasil) sebelum generate. Checker merah =
generate dilarang. Pelajaran:
`docs/PELAJARAN-2026-12-20-AGENT-TIDAK-MENGIMPLEMENTASIKAN-REPO.md`.

DILARANG KERAS: text-to-video murni klip tokoh fotorealistik;
generate sebelum prompt+bahan siap; membakar kuota coba-coba
tanpa gate; mengakali penolakan checker/compiler (termasuk
`--force`). Kuota yang terbakar untuk klip yang pasti gagal
adalah kegagalan agent, bukan kegagalan generator.

## Presedensi

1. Keselamatan dan izin pemilik pada tugas ini.
2. L0 Attention War (`contract/attention-war.md`): perhatian
   siapa, hook, friction, A-F-S-D, distribusi, analytics.
   Produksi melayani strategi perhatian, bukan sebaliknya.
3. File ini: routing, kuota, izin, berhenti, laporan.
4. Skill genre/episode terpilih; master bible proyek pemilik
   adalah sumber fakta canon tokoh/cerita.
5. `standar-produksi-video` standar umum.
6. Contoh dan lampiran bertanggal.

Aturan baru menandai aturan lama `[DIGANTI: ...]` atau
menghapusnya. Dua aturan setingkat bertentangan: berhenti pada
keputusan itu, laporkan ke pemilik, jangan memilih sendiri.
Satu aturan hanya ditulis utuh di satu skill; skill lain merujuk.

## Urutan baca

1. `START-HERE.md` (pintu tunggal).
2. `contract/CORE.md` utuh (aturan kritis; peta muat per fase).
3. `skills/sutradara-lintas-genre/SKILL.md` (router; proyek baru
   wajib blok keputusan routing) + `contract/attention-war.md`.
4. Skill fase/utama + pendamping dari tabel routing;
   `contract/dialog-mode.md` sebelum memutuskan mode dialog.
5. `standar-produksi-video`: Kontrak pemakaian + Bagian 0/1 +
   bagian genre relevan saja (anggaran muat CORE §11).
6. Satu contoh relevan di `examples/` bila fase membutuhkannya.
7. `contract/rules.yaml` untuk semua angka.

## Arsitektur 9 lapis (L0–L8)

L0 otak strategi Attention War (`contract/attention-war.md`: hook, friction, A-F-S-D, distribusi, analytics; `hotnews` untuk brief berbasis berita viral) + tata kelola (file ini) → L1 canon `bible-master` → L2
cerita → L3 penyutradaraan/genre → L4 kompilasi (manifest =
bus data antar-lapis) → L5 gerbang → L6 operasi → L7 meta → L8 distribusi (paket posting, thumbnail CTR, analytics loop kembali ke L0).
Skill hanya bergantung ke lapis di bawahnya; registry +
validator DAG: `contract/skills.registry.yaml`,
`tools/cek_orkestrasi.py`.

## Routing kata kerja → skill

| Permintaan berbunyi seperti | Skill utama | Pendamping wajib |
|---|---|---|
| buatkan video/film/iklan/edukasi (umum) | `standar-produksi-video` | `kompilator-narasi-prompt`, `gerbang-janji-produksi-video`, `gerbang-audio-narasi` |
| cerita/narasi/arc/cliffhanger/dialog | `narasi-micro-drama` | `micro-drama-sinematik`, `kompilator-narasi-prompt` |
| micro-drama/short drama vertikal | `micro-drama-sinematik` | `narasi-micro-drama`, `kompilator-narasi-prompt`, kedua gerbang |
| naskah jadi manifest/prompt pack/perbaiki prompt | `kompilator-narasi-prompt` | skill genre adegannya |
| berkelahi/duel/bela diri/tempur | `tempur-sinematik` | `kompilator-narasi-prompt`, kedua gerbang |
| gerak sama persis seperti video ini | `motion-control-referensi` | `standar-produksi-video` QC adegan |
| tiru kecepatan gerakan/aksi video contoh, tempo aksi terukur | `tempo-gerak-aksi` | `sutradara-film`, `tempur-sinematik`, `kompilator-narasi-prompt` |
| bedah cara kerja X, buat skill sendiri | `reverse-engineering` | `standar-produksi-video` bila hasil skill video |
| berita viral/kasus publik/tokoh nyata diangkat ke film | `hotnews` | `sutradara-lintas-genre`, pack genre terpilih; ledger klaim sebelum routing |
| narator tenggelam/suara tidak jelas | `gerbang-audio-narasi` | `standar-produksi-video` audio |
| generator menolak/403/kuota habis | `gerbang-janji-produksi-video` | — |
| produksi lambat/paralel/worker | `orkestrasi-worker-paralel` | skill domain tugasnya |
| episode hidup/latar jangan sama/shot list | `sutradara-film` | `narasi-micro-drama`; `serial-pahlawan` bila serial |
| episode berikutnya/tokoh serial sama | `serial-pahlawan` | `sutradara-film`, `tempur-sinematik`, `kompilator-narasi-prompt` |
| master bible/character sheet tokoh baru | `bible-master` | `sutradara-film`, `serial-pahlawan` |
| finishing/subtitle berjalan/watermark/kredit/skor/paket posting | `finishing-film` | `gerbang-audio-narasi`, `kompilator-narasi-prompt` |
| proyek/episode baru (genre apa pun) / film lintas genre/genre apa/pilih pack | `sutradara-lintas-genre` | pack terpilih + skill inti per fase; blok routing tertulis sebelum artefak lain |
| folklore/raksasa/makhluk pelindung desa | `folklore-epik` | `bible-master`, `sutradara-film`, `kompilator-narasi-prompt` |
| komedi laga/insert lokal/fisika kartun | `komedi-laga` | `tempur-sinematik`, `tempo-gerak-aksi`, `kompilator-narasi-prompt` |
| anime/anime live-action/energi aura | `anime-sinematik` | `tempur-sinematik`, `sutradara-film`, `kompilator-narasi-prompt` |
| superhero/supervillain/orang biasa melawan | `superhero-sinematik` | `tempur-sinematik`, `kompilator-narasi-prompt`, kedua gerbang |
| realistis/fotorealistik/jangan terlihat AI | `realisme-sinematik` | `still-keyframe-storyboard`, `bible-master`, `kompilator-narasi-prompt`, kedua gerbang |
| character still/scene still/storyboard/keyframe/first frame/skala shot | `still-keyframe-storyboard` | `bible-master`, `sutradara-film`; `realisme-sinematik` bila fotorealistik |
| perbaiki/tambah aturan skill | skill pemilik aturan | perbarui routing + CHANGELOG bersamaan |

Tie-break: `serial-pahlawan` > `motion-control-referensi` >
`tempur-sinematik` > `tempo-gerak-aksi` > `micro-drama-sinematik` >
`sutradara-film` >
`narasi-micro-drama` > `standar-produksi-video`. Pendamping semua
baris cocok tetap wajib.

Daftar skill lengkap (23): `anime-sinematik`, `bible-master`,
`finishing-film`, `folklore-epik`, `gerbang-audio-narasi`,
`gerbang-janji-produksi-video`, `hotnews`, `komedi-laga`,
`kompilator-narasi-prompt`, `micro-drama-sinematik`,
`motion-control-referensi`, `narasi-micro-drama`,
`orkestrasi-worker-paralel`, `realisme-sinematik`,
`reverse-engineering`,
`serial-pahlawan`, `standar-produksi-video`,
`still-keyframe-storyboard`,
`superhero-sinematik`, `sutradara-film`,
`sutradara-lintas-genre`, `tempo-gerak-aksi`,
`tempur-sinematik`.

## Fase 0–10 (tidak dilompati)

0 brief tertulis → 1 master bible + character sheet semua
tokoh/grup/lokasi/properti (`bible-master`, gerbang gaya) →
2 naskah (dialog hidup: pertukaran tanya-jawab, baris biasa
sebelum baris besar, subteks) → 3 shot list/blocking →
4 manifest (`bible_gate` + `story_clarity_gate` +
`dialogue_alive_gate` menyala; episode aksi juga `tempo_gate`
dengan `clip.tempo.segments` per klip aksi) +
`tools/check_prompts.py`
hijau + prompt render + hash → 5 pilot klip risiko terbesar →
vonis pemilik → 6 generate batch dalam kuota, rantai frame
serial → 7 QC mentah per klip (frame, dialog per jendela,
transkrip) → 8 edit/grade/audio gate/subtitle otomatis/motif
musik → 9 QC final berangka + rubrik episode → 10 paket
posting (thumbnail, vertikal teruji) + pembaruan bible.
Kegagalan kembali ke fase pemiliknya; cacat hilir yang lahir
di hulu diperbaiki di hulu, bukan ditambal edit.

## Gerbang mutlak

- Tidak ada generate sebelum manifest lolos checker dan pilot
  direncanakan. Prompt hanya hasil render manifest.
- Kuota maks 6 generate video sukses per instruksi pemilik,
  termasuk pilot+retake; still tidak terhitung; retake maks
  2×/scene sebelum eskalasi. Angka resmi: `contract/rules.yaml`.
- Dialog per genre (matriks; angka datar hanya serial/tempur):
  serial/tempur maks 2 baris/klip ≤8 kata/baris, dialog penuh
  hanya jarak J3/J4 full-body celah terbaca TETAPI sambil bergerak
  (mengitari/kejar/menyerang/menghindar; aturan 2 dari 3 bergerak:
  pembicara, lawan, kamera — skill `tempo-gerak-aksi`); bark
  kontak ≤3 kata boleh J0-J4 dan menimpa kontak, bukan turn
  dialog; DIALOG KILAT (v1.11.0): dialog tidak menurunkan tempo
  — segmen dialog sangat_cepat ber-impact, min 4 dampak/klip
  aksi, 6–9 kontak/klip tempur, hold tempur maks 1,5 detik,
  delivery cepat, kamera cepat selama dialog (skill
  `tempo-gerak-aksi` Bagian 6); TEMPUR UDARA MANUSIA SUPER
  (v1.12.0): klip tempur fantasi/pahlawan wajib ruang vertikal
  — min 2 segmen `altitude=udara` (terbang/meluncur/benturan
  udara/jatuh-bangkit), mengitari di tanah maks 1 segmen transisi
  dan bukan pola utama dialog, segmen dialog kilat wajib
  udara/jatuh; dua tokoh diam berhadapan hanya
  untuk dialog dilarang
  di klip aksi [DIGANTI: kontak dulu, pisah, baru dialog diam,
  2026-12-20]; micro-drama non-tempur tepat 2 baris 6–9
  kata/klip (kecuali klip reaksi ditandai); Jalur A narasi
  ≤5 kata/baris maks 1 baris/scene. Detail: `narasi-micro-drama`.
- Frame akhir klip N = anchor awal N+1. Rantai serial tidak
  diparalelkan; paralel hanya persiapan independen.
- Subtitle mengikuti audio terucap, bukan naskah.
- Loudness final target −14 LUFS; hijau −15..−13, kuning
  −16..−15 dan −13..−12 (lolos + peringatan berangka/remix
  kecuali pemilik menerima tertulis), merah di luar −16..−12;
  true peak ≤−1 dBTP, terukur di file final.
- Generator menolak 403/kuota: berhenti giliran yang sama,
  laporkan error persis, jangan ganti rute/biaya diam-diam.
- Tidak unggah bahan pemilik ke layanan luar, tidak rute
  berbayar/berakun, tanpa izin eksplisit menyebut layanan+bahan.
- Rahasia tidak ditulis ke repo/laporan/chat.
- QC: hijau lolos; kuning lolos + peringatan berangka; merah
  berhenti. Satu merah = tidak lolos.

## Berhenti dan tanya pemilik

Konsep belum dipilih; rute berbayar/unggah luar diperlukan;
generator menolak dan fallback mengubah janji; canon akan
dilanggar (termasuk menghidupkan tokoh mati); aturan setingkat
bertentangan. Perintah singkat ("lanjut") hanya mengizinkan
langkah berikutnya yang sudah tertulis di laporan terakhir,
kuota sama, tanpa ubah cerita/biaya/layanan.

## Format laporan wajib

Berurutan: (1) tahap fase 0–10, (2) selesai+terverifikasi
berangka QC, (3) hambatan persis termasuk teks error,
(4) kekurangan jujur, (5) langkah berikut + keputusan yang
dibutuhkan, (6) versi skill dari `skills.lock.json`.
Dilarang janji jam selesai tak terverifikasi, klaim setara
referensi/film mahal sebelum pemilik menilai, sembunyikan
fallback.
