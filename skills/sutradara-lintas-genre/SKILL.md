---
name: "sutradara-lintas-genre"
description: "SUTRADARA LINTAS GENRE — Skill induk router rumah produksi film AI: membaca brief/goal, memilih genre_primary + genre_secondary + format, lalu memetakan produksi ke genre pack (folklore-epik, komedi-laga, anime-sinematik, superhero-sinematik) dan skill inti per fase 0-10. Pakai di awal setiap proyek film pendek vertikal baru, saat genre belum jelas, saat proyek hibrida dua genre, atau saat brief hanya menyebut goal penonton tanpa menyebut genre. Jangan pakai untuk menulis naskah, koreografi, prompt, atau QC itu sendiri (itu milik genre pack dan skill inti yang dipilih router ini), dan jangan pakai untuk bedah binary/aplikasi (reverse-engineering)."
---

# SUTRADARA LINTAS GENRE — Router, Bukan Skill Raksasa

Jiwa repo ini: rumah produksi film AI sangat profesional + Attention
War etis — viralitas tinggi dari janji jujur, ritme menahan, payoff
membayar, bukan clickbait. Produksi step by step sistematik fase 0-10,
tokoh orisinal melewati gate IP, tiap fase berpemilik dan bergerbang.

Urutan masuk repo: `START-HERE.md` (pintu pertama) →
`contract/CORE.md` utuh → router ini → skill fase. Mode dialog
bukan keputusan router/genre: ditentukan `contract/dialog-mode.md`.

Skill ini **router tipis** di pintu masuk: membaca brief/goal, memilih
genre pack, menyerahkan produksi ke pack + skill inti per fase. Ia tidak
menulis naskah, mengoreografi, merender prompt, atau menilai QC. Router
tipis + pack yang dalam mengalahkan satu skill raksasa: konteks hemat,
aturan genre tidak saling mencemari, pack baru ditambah tanpa membongkar
mesin inti.

## Kontrak pemakaian

**Presedensi global (identik di semua skill, sumber:
[AGENTS.md](../../AGENTS.md)):** (1) keselamatan dan izin pemilik pada
tugas ini; (2) L0 Attention War
([contract/attention-war.md](../../contract/attention-war.md)):
perhatian siapa, hook, friction, distribusi, analytics — produksi melayani
strategi perhatian, bukan sebaliknya; (3) `AGENTS.md` untuk routing,
kuota, izin, berhenti, laporan; (4) skill genre/episode terpilih, dengan
master bible/state episode proyek
sebagai sumber fakta canon; (5) `standar-produksi-video` sebagai standar
umum; (6) contoh dan lampiran bertanggal. Router ini duduk di lapis
routing (butir 3): ia memilih skill butir 4, ia tidak mengalahkan L0,
AGENTS, bible proyek, atau aturan pack terpilih.
Satu aturan hanya ditulis utuh di satu skill; router ini merujuk, tidak
menyalin. Amendemen menandai `[DIGANTI: ...]` atau menghapus aturan lama,
bukan menumpuk.

- **Scope:** keputusan routing awal proyek — genre, format, pack, skill
  inti per fase, dan gate masuk produksi. Di luar scope:
  isi cerita (pack + `narasi-micro-drama`), penyutradaraan shot
(`sutradara-film`), koreografi (`tempur-sinematik`), manifest
(`kompilator-narasi-prompt`), generate dan QC (gerbang +
`standar-produksi-video`).
- Input wajib: brief/goal pemilik apa adanya (goal penonton, janji,
  format/durasi bila disebut, tokoh/referensi bila ada, batasan), status
  IP bahan yang dibawa pemilik, dan jatah generate yang diizinkan. Brief
  yang belum menjawab genre bukan
  kekurangan — itu justru alasan router ini dipakai.
- Keluaran wajib: **keputusan routing tertulis** satu blok —
  `genre_primary`, `genre_secondary` (boleh kosong), `format` (rasio,
  durasi, jumlah klip, satuan klip), pack terpilih, peta skill inti per
  fase 0-10, `ip_status`,
  attention brief ringkas, dan budget generate — beserta alasan tiap
pilihan dalam satu kalimat. Tanpa blok ini, fase 1 tidak dimulai.
- Larangan mutlak: mengarang gate atau aturan genre yang tidak ada di
  pack/skill inti; memuat semua pack sekaligus "untuk jaga-jaga"; memilih
  genre dari kata sifat kosong ("epik", "sinematik", "viral") tanpa janji
  penonton yang terukur;
  meneruskan proyek ber-`ip_status` belum jelas ke generate; menjanjikan
viralitas sebagai hasil pasti.
- Gerbang lolos: gate router Bagian 7 hijau sebelum serah-terima ke fase
  1. **LOLOS** = semua butir gate terpenuhi tertulis; **PERINGATAN** =
  butir terpenuhi sebagian dengan alasan dan risiko tertulis, produksi
  boleh jalan sampai fase yang disebut
  peringatan; **GAGAL** = butir inti kosong/bertentangan, berhenti dan
tanya pemilik. Kuota generate maks 6 klip sukses per instruksi pemilik
yang mengizinkan generate (pilot dan retake menghitung sama; angka resmi
di `contract/rules.yaml`);
  generator menolak 403/kuota = berhenti giliran yang sama, laporkan error
persis, jangan ulang permintaan yang sama.

## 1. Membaca brief/goal

Brief pemilik sering berbentuk goal, bukan genre: "penonton penasaran
sampai akhir", "lucu tapi tetap ada berantemnya", "seperti anime tapi
orang asli". Router menerjemahkan goal menjadi keputusan, bukan menebak
selera. Ekstrak enam hal dari brief;
yang tidak disebut ditandai belum diputuskan, bukan diisi diam-diam:

| Yang diekstrak | Pertanyaan penuntun | Bila kosong |
|---|---|---|
| Goal penonton | Penonton berhenti karena apa, bertahan karena apa, berkomentar/meneruskan karena apa? | Turunkan dari janji; bila janji pun kosong, tanya pemilik |
| Janji episode | Satu kalimat: penonton dijanjikan melihat/mengetahui apa, dibayar di mana? | GAGAL — tanpa janji tidak ada genre yang bisa dipilih beralasan |
| Tokoh & dunia | Tokoh orisinal, folklor, atau orang biasa? Dunia nyata, era lampau, atau fantasi? | Default tokoh orisinal orang biasa; catat sebagai asumsi |
| Format | Rasio, durasi total, jumlah klip, satuan klip, serial atau sekali tayang? | Default vertikal 9:16 klip 10 detik mengikuti brief/genre; catat |
| Referensi | Ada video/gambar contoh? Yang ditiru mekaniknya atau temanya? | Tanpa referensi, pack bekerja dari janji |
| Batasan | Budget generate, tenggat, hal yang dilarang pemilik, bahan yang wajib hadir? | Kuota baku AGENTS berlaku |

Dua aturan membaca brief:

- **Goal mengalahkan label.** Bila pemilik menyebut label genre tetapi
  goal-nya bertentangan dengan label itu (mis. "horor" tetapi goal-nya
  penonton tertawa dan membagikan), router menunjuk pertentangan itu dan
  memilih mengikuti goal, dengan
  label pemilik dicatat sebagai genre_secondary atau ditanyakan. Jangan
diam-diam menuruti label yang mengkhianati goal.
- **Referensi adalah mekanik, bukan izin meniru IP.** Referensi dibaca
  untuk beat, ritme, dan staging-nya; tokoh, nama, kostum khas, dan dunia
  karya orang lain tidak ikut pindah. Status IP dicatat di gate (Bagian 7)
  sebelum referensi dipakai lebih jauh.

## 2. Memilih genre_primary, genre_secondary, format

`genre_primary` adalah genre yang menentukan **janji** penonton:
alasan penonton berhenti dan bertahan. `genre_secondary` adalah genre
bumbu: ia mengubah rasa, bukan janji. Maksimal satu primer dan satu
sekunder; tiga genre sekaligus berarti janji belum dipilih.

Sinyal pemilihan pack:

| Sinyal di brief/goal | genre_primary | Pack |
|---|---|---|
| Legenda, mitos, raksasa, kerajaan, pusaka, kutukan, skala epik, era lampau | folklore-epik | [folklore-epik](../folklore-epik/SKILL.md) |
| Lucu, slapstick, salah paham, insert lokal keseharian, laga yang payoff-nya tawa | komedi-laga | [komedi-laga](../komedi-laga/SKILL.md) |
| Bahasa visual anime, laga bergaya anime, live-action berjiwa anime, pose/efek khas anime | anime-sinematik | [anime-sinematik](../anime-sinematik/SKILL.md) |
| Orang biasa mendapat kekuatan, kostum/identitas pahlawan, menyelamatkan kota/warga | superhero-sinematik | [superhero-sinematik](../superhero-sinematik/SKILL.md) |
| Micro-drama vertikal umum tanpa sinyal pack di atas | micro-drama | skill inti `micro-drama-sinematik` |
| Duel/tempur murni tanpa janji genre lain | tempur | skill inti `tempur-sinematik` |
| Serial tokoh tetap canon berkelanjutan | serial | skill inti `serial-pahlawan` |
| Edukasi, iklan, horor, drama umum, genre lain | (nama genre itu) | mesin inti, lihat Bagian 5 |

Aturan memilih:

1. **Uji janji.** Tulis janji satu kalimat, lalu tanya: genre apa yang
   bila dicabut membuat janji itu runtuh? Itulah primer. Genre yang bila
   dicabut hanya mengurangi rasa adalah sekunder.
2. **Uji payoff.** Payoff akhir episode (tawa, kagum skala, kemenangan
   pahlawan, lega) harus sejenis dengan primer. Bila payoff dan primer
   berbeda jenis, salah satu harus diganti.
3. **Format mengikuti janji + platform, bukan sebaliknya.** Format dikunci
   di keputusan routing: rasio, durasi, jumlah klip, satuan klip (baku 10
   detik; take panjang hanya pilihan eksplisit pemilik). Jumlah klip
   diturunkan dari durasi dan
   satuan, bukan ditebak per fase.
4. **Label routing bukan enum manifest.** `genre_primary` adalah label
   keputusan router; field `project.genre` di manifest mengikuti enum yang
   diakui checker (`tempur`, `horor_aksi`, `drama`, `micro_drama`,
   `edukasi`, `iklan`, `horor`, `umum`).
   Router memetakan label ke nilai enum terdekat dan mencatat pemetaannya;
mengarang nilai enum baru adalah GAGAL karena checker akan menolaknya.
Penambahan enum adalah keputusan kontrak tersendiri, bukan keputusan
router.
5. **Serial mengunci primer.** Episode lanjutan dari serial yang sama
   mewarisi genre_primary dan format serialnya; router hanya memeriksa
   sekunder episode itu dan gate. Mengganti primer di tengah serial adalah
   keputusan pemilik tercatat di bible.

## 3. Tabel routing fase 0-10

Fase tidak dilompati; kegagalan kembali ke fase pemiliknya. Pack memimpin
rasa genre di fase 1-3 dan memberi kriteria QC genre di fase 7 dan 9;
mesin inti memimpin sisanya. Pemilik fase mengikuti
[contract/skills.registry.yaml](../../contract/skills.registry.yaml).

| Fase | Isi | Pemilik | Peran pack terpilih |
|---|---|---|---|
| 0 | Brief tertulis + keputusan routing + attention brief | router ini + L0 | memberi sinyal janji genre |
| 1 | Master bible + character sheet tokoh/grup/lokasi/properti + character/scene still terkunci | `bible-master` + `still-keyframe-storyboard` | dunia, era, siluet, dan aturan genre masuk bible |
| 2 | Naskah: beat, dialog hidup, cliffhanger | `narasi-micro-drama` (serial: `serial-pahlawan`) | struktur beat dan payoff khas genre |
| 3 | Shot list, blocking, koreografi, tempo + storyboard panel + keyframe final per klip | `sutradara-film` + `still-keyframe-storyboard` + `tempur-sinematik`/`tempo-gerak-aksi`/`motion-control-referensi` bila relevan | bahasa kamera dan gerak khas genre |
| 4 | Manifest + checker hijau + prompt render + hash | `kompilator-narasi-prompt` | field genre dan gate genre menyala di manifest |
| 5 | Pilot klip risiko terbesar, vonis pemilik | `gerbang-janji-produksi-video` | pilot membuktikan janji genre, bukan klip termudah |
| 6 | Generate batch dalam kuota, rantai frame serial | `orkestrasi-worker-paralel` | — |
| 7 | QC mentah per klip: frame, dialog, transkrip | `standar-produksi-video` | kriteria rasa genre dari pack ikut dinilai |
| 8 | Edit, grade, audio gate, subtitle, motif musik | `finishing-film` + `gerbang-audio-narasi` | palet, skor, dan bunyi khas genre |
| 9 | QC final berangka + rubrik episode | `standar-produksi-video` | janji primer terbayar atau tidak, dinilai tertulis |
| 10 | Paket posting + pembaruan bible | `finishing-film` | judul/thumbnail menjanjikan genre yang sama dengan isi |

Skill inti yang selalu siap dipanggil router (15): `bible-master`,
`narasi-micro-drama`, `serial-pahlawan`, `sutradara-film`,
`micro-drama-sinematik`, `tempur-sinematik`, `motion-control-referensi`,
`tempo-gerak-aksi`,
`kompilator-narasi-prompt`, `gerbang-janji-produksi-video`,
`gerbang-audio-narasi`, `standar-produksi-video`,
`orkestrasi-worker-paralel`, `finishing-film`, `reverse-engineering`.
Router menyebut skill inti yang benar-benar
dipakai proyek ini di keputusan routing; daftar lengkap di sini adalah
peta, bukan perintah memuat semuanya.

## 4. Hibrida: primer menentukan janji, sekunder menentukan bumbu

Proyek hibrida sah dan sering justru yang terkuat, asal hierarkinya tegas:

- **Primer menang di:** janji dan hook, struktur beat, payoff akhir,
  kriteria QC fase 9, judul/thumbnail paket posting.
- **Sekunder menang di:** bumbu adegan, gaya dialog, insert, palet
  pendukung, dan paling banyak satu beat khas per episode yang tidak
  mengubah payoff.
- **Konflik aturan:** bila aturan pack sekunder bertentangan dengan aturan
  pack primer pada beat yang sama, primer menang dan pertentangan dicatat
  di keputusan routing. Bila konfliknya menyangkut keselamatan, IP, atau
  canon bible, yang menang
  adalah presedensi global, bukan primer.
- **Uji cabut:** cabut sekunder — episode harus tetap utuh janjinya. Cabut
  primer — episode harus runtuh. Bila hasil uji terbalik, tukar primer dan
  sekunder sebelum fase 1.
- Sekunder tidak membawa gate-nya sendiri ke manifest kecuali beat bumbu
  itu benar-benar memakai mekaniknya; gate yang menyala tanpa mekanik
  hanya menambah peringatan kosong.

## 5. Bila pack belum ada

Genre di luar empat pack (horor, edukasi, iklan, drama keluarga, religi,
fiksi ilmiah, dan lain-lain) **tidak** ditolak dan **tidak** dipaksakan
masuk pack terdekat. Jalurnya:

1. `genre_primary` ditulis nama genre sebenarnya; pack terpilih ditulis
   "belum ada — mesin inti".
2. Produksi berjalan dengan mesin inti: L0 attention brief,
   `bible-master`, `narasi-micro-drama`, `sutradara-film`,
   `kompilator-narasi-prompt`, kedua gerbang, dan `standar-produksi-video`
   sebagai standar umum genre itu.
3. Router **tidak mengarang** gate, kuota dialog, atau aturan khas genre
   yang belum punya pack. Aturan yang dipakai hanya yang tertulis di skill
   inti dan kontrak; kekosongan aturan genre dicatat sebagai risiko di
   keputusan routing (PERINGATAN),
   bukan ditambal karangan.
4. Kebutuhan pack baru dicatat satu baris: genre, sinyal brief, aturan
   khas yang terasa hilang, bukti episode. Pack baru dibangun lewat
   `reverse-engineering` + fase rilis repo, bukan di tengah episode.
5. Satu episode berhasil bukan bukti pack layak dibuat; pola berulang
   adalah sinyalnya. Keputusan tetap pemilik.

## 6. Urutan muat skill agar konteks hemat

Konteks adalah budget produksi juga. Muat berurutan, berhenti begitu
keputusan routing bisa ditulis:

1. L0 [contract/attention-war.md](../../contract/attention-war.md) —
   strategi perhatian sebelum genre.
2. [AGENTS.md](../../AGENTS.md) — presedensi, kuota, fase, laporan.
3. Skill router ini — keputusan genre/format.
4. **Satu** pack primer terpilih. Pack sekunder hanya dimuat bagian bumbu
   yang dipakai, dan hanya bila sekunder benar ada.
5. Skill inti pemilik fase yang sedang dikerjakan, satu fase pada satu
   waktu mengikuti tabel Bagian 3 — bukan kelimabelasnya di muka.
6. `standar-produksi-video`: Kontrak pemakaian + Bagian 0/1 + bagian genre
   relevan, bukan seluruh dokumen.
7. Satu contoh relevan di `examples/` dan `contract/rules.yaml` untuk
   angka.

Anti-pola muat: membuka semua pack untuk "membandingkan" padahal sinyal
jelas; memuat skill fase 8 saat masih fase 2; menyalin isi pack ke
keputusan routing (rujuk, jangan salin). Genre ternyata salah di tengah
produksi: panggil ulang router, keputusan baru menggantikan lama secara
tertulis — pack lama dilepas, bukan ditumpuk.

## 7. Gate router

Gate ini dinilai sekali di fase 0 dan dinilai ulang hanya bila brief,
genre, atau budget berubah material.

| Butir gate | LOLOS | PERINGATAN | GAGAL |
|---|---|---|---|
| Genre terpilih beralasan | primer (+sekunder) lulus uji janji, uji payoff, uji cabut; alasan tertulis | alasan ada tetapi sinyal brief lemah; asumsi dicatat, ditinjau sesudah pilot | genre dipilih dari label/kata sifat tanpa janji; atau tiga genre sekaligus |
| `ip_status` | tokoh/dunia orisinal, atau folklor domain publik diolah orisinal, atau bahan pemilik/berlisensi tertulis | motif folklor umum dengan olahan belum terbukti orisinal; wajib lolos cek bible fase 1 sebelum generate | tokoh/nama/kostum/dunia karya orang lain, atau status tidak diketahui dan tetap mau generate |
| Attention brief | audience, promise, hook_type, friction, discussion_question, metric, anchor_line, next_episode_title, binary_choice terisi dan janji hook bisa dibayar isi | terisi sebagian; yang kosong disebut dan fase penutupnya ditentukan | janji kosong, hook menipu isi, atau friction berupa konflik palsu/serangan identitas |
| Budget generate | jumlah klip + pilot + cadangan retake muat dalam jatah instruksi pemilik; batch direncanakan | muat hanya tanpa retake; risiko dan titik berhenti ditulis | rencana melebihi jatah, atau budget tidak dihitung sama sekali |
| Format terkunci | rasio, durasi, jumlah klip, satuan klip tertulis dan konsisten dengan janji | format default asumsi router, dicatat untuk konfirmasi pemilik | format bertentangan antarbrief/bible/manifest |

Catatan gate:

- `ip_status` adalah gerbang tokoh orisinal rumah produksi ini:
  folklore boleh memakai motif dan nama legenda domain publik, tetapi
desain tokoh, kostum khas, dan dunia visualnya wajib olahan sendiri di
bible; adaptasi karya modern berhak cipta bukan folklor. Ragu = PERINGATAN
sampai bible membuktikan,
  bukan LOLOS karena niat baik.
- Attention brief mengikuti field L0/checker apa adanya; router memeriksa
  keberadaan dan kejujuran janji, bukan menulis ulang strategi L0.
  Viralitas dirancang, tidak dijanjikan: metrik ditulis sebagai target
  ukur, bukan garansi hasil.
- Budget dihitung dari rencana klip nyata: klip rencana + pilot (pilot
  adalah salah satu klip rencana yang digenerate lebih dulu, tetap
  menghitung kuota) + cadangan retake maks 2 per scene berisiko. Bila
  total melebihi jatah satu instruksi,
  rencana batch per instruksi ditulis di keputusan routing; laporan agent
tidak membuka jatah baru.

## 8. Serah-terima artefak antar fase

Router tidak memegang artefak, tetapi keputusan routing menyebut artefak
yang berpindah agar tidak ada fase mulai dari ingatan:

| Dari → ke | Artefak yang diserahkan |
|---|---|
| Fase 0 → 1 | keputusan routing tertulis + attention brief + `ip_status` |
| Fase 1 → 2 | master bible + character sheet + aturan dunia/genre terkunci |
| Fase 2 → 3 | naskah terkunci: beat, dialog, cliffhanger, payoff primer |
| Fase 3 → 4 | shot list/blocking/koreografi/tempo + storyboard panel + keyframe final lolos QC per klip |
| Fase 4 → 5 | manifest lolos checker + prompt render + hash + rencana pilot |
| Fase 5 → 6 | vonis pilot pemilik + perbaikan hulu bila pilot gagal |
| Fase 6 → 7 | klip mentah terdaftar (file, durasi, rantai frame) |
| Fase 7 → 8 | vonis QC per klip; klip merah tidak ikut rakit |
| Fase 8 → 9 | film terakit + subtitle mengikuti audio + loudness terukur |
| Fase 9 → 10 | vonis final berangka + rubrik; janji primer dinilai terbayar/tidak |
| Fase 10 → episode berikut | paket posting + bible terbarui (canon, harga permanen, janji lanjutan) |

Artefak yang belum ada berarti fase sebelumnya belum selesai, bukan alasan
fase berikutnya mengarang isinya. Cacat hilir yang lahir di hulu
diperbaiki di hulu: janji genre salah diperbaiki di keputusan routing/fase
2, bukan ditambal judul fase 10.

## 9. Contoh routing empat mode goal

Empat mode goal pemilik dan keputusan routernya. Contoh ini pola
keputusan, bukan naskah: isi cerita tetap milik pack dan fase 2.

### 9.1 Folklore raksasa

Goal: penonton kagum dan penasaran pada legenda berskala besar. Keputusan:
`genre_primary: folklore-epik`, sekunder kosong, pack
[folklore-epik](../folklore-epik/SKILL.md). Janji: manusia kecil
menghadapi kekuatan legenda yang jauh lebih besar, dibayar
dengan harga/kecerdikan, bukan kemenangan bersih. `ip_status`:
motif legenda domain publik, desain raksasa dan tokoh olahan orisinal di
bible. Mesin inti menonjol: `bible-master` (skala, era, aturan dunia),
`sutradara-film` (geografi perjalanan, busur cahaya), `tempur-sinematik`
hanya untuk beat kontak. Enum manifest
dipetakan ke nilai terdekat yang diakui checker dan dicatat.

### 9.2 Komedi laga insert lokal

Goal: penonton tertawa, mengenali keseharian lokalnya, dan membagikan ke
teman. Keputusan: `genre_primary: komedi-laga`, pack
[komedi-laga](../komedi-laga/SKILL.md), sekunder kosong (laga adalah
mekanik di dalam primer, bukan genre kedua). Janji:
pertarungan serius yang payoff-nya tawa dari insert lokal — benda,
kebiasaan, dan salah paham keseharian. Uji cabut: cabut laga, komedi
insert tetap berdiri; cabut komedi, janji runtuh. Mesin inti menonjol:
`narasi-micro-drama` (dialog hidup, punchline
terikat sebab-akibat), `tempur-sinematik` (kontak terbaca),
`tempo-gerak-aksi` (tempo tidak mati oleh dialog).

### 9.3 Laga anime live-action

Goal: penonton merasakan bahasa laga anime pada tokoh orang asli.
Keputusan: `genre_primary: anime-sinematik`, sekunder `tempur` sebagai
bumbu mekanik, pack [anime-sinematik](../anime-sinematik/SKILL.md). Janji:
pose, ritme,
dan efek khas anime diterjemahkan ke live-action tanpa meniru tokoh/kostum
karya anime mana pun — `ip_status` orisinal adalah syarat LOLOS, bukan
catatan kaki. Mesin inti menonjol:
`motion-control-referensi` bila ada driving video gerak,
`tempo-gerak-aksi` untuk tempo terukur, `sutradara-film` untuk blocking
agar efek tidak menutupi wajah dan titik kontak.

### 9.4 Superhero orang biasa

Goal: penonton merasa "orang seperti saya bisa jadi pahlawan". Keputusan:
`genre_primary: superhero-sinematik`, sekunder `drama` (kehidupan biasa
tokoh) sebagai bumbu, pack
[superhero-sinematik](../superhero-sinematik/SKILL.md). Janji:
orang biasa dengan harga nyata memilih melindungi orang lain; kekuatan
adalah alat, pilihan adalah payoff. `ip_status`:
identitas, kostum, emblem, dan kekuatan orisinal — kemiripan dengan
pahlawan karya lain adalah GAGAL. Mesin inti menonjol:
`bible-master` (identitas visual terkunci), `serial-pahlawan` bila
berkelanjutan, `tempur-sinematik` + `tempo-gerak-aksi` untuk laga dan
ruang vertikal.

## 10. Anti-pola skill raksasa

Router ini gagal bila ia tumbuh menjadi skill raksasa. Tanda dan lawannya:

- **Menyalin aturan pack ke router** "agar lengkap" → aturan yang sama
  hidup di dua tempat lalu menyimpang. Router merujuk pack; aturan utuh
  hanya di pack pemiliknya.
- **Menambah bab genre baru di router** setiap ada genre baru → genre baru
  adalah pack baru atau catatan kebutuhan pack (Bagian 5), bukan bab baru
  di sini.
- **Router mulai menilai QC/naskah** → vonis milik gerbang dan skill fase;
  router hanya menilai keputusan routing.
- **Semua pack dimuat selalu** → konteks habis untuk aturan yang tidak
  dipakai episode ini; muat mengikuti Bagian 6.
- **Keputusan routing tidak tertulis** karena "sudah jelas" → fase
  berikutnya bekerja dari ingatan dan genre bergeser diam-diam; blok
  keputusan selalu ditulis, sesingkat apa pun proyeknya.
- **Primer diganti di tengah produksi tanpa keputusan baru** → janji,
  payoff, dan paket posting tidak lagi sejenis; panggil ulang router,
  tulis keputusan pengganti, nilai ulang gate.

Pack baru layak diusulkan ke pemilik bila: brief genre yang sama berulang,
aturan khas genre itu mulai dikarang berulang di produksi mesin inti, dan
ada bukti episode yang menanggung risikonya. Usulan berisi catatan
kebutuhan Bagian 5; pembangunan
pack mengikuti `reverse-engineering` dan fase rilis repo (registry,
lockfile, validator, dokumen routing) — bukan edit sambil jalan di tengah
episode.

## 11. Batas verifikasi dan berhenti

Router memverifikasi keputusan, bukan hasil film: genre/format/pack
beralasan tertulis, gate LOLOS/PERINGATAN/GAGAL berbukti field, peta fase
berpemilik. Router tidak menyatakan episode akan viral, setara referensi,
atau lolos QC — itu vonis fase 7/9 dan penilaian pemilik.

Berhenti dan tanya pemilik bila: janji episode kosong; goal dan label
genre bertentangan dan pemilik belum memilih; `ip_status` GAGAL tetapi
pemilik ingin lanjut; budget rencana melebihi jatah dan pemotongan klip
mengubah janji; primer serial akan diganti.
Di luar itu, router memutuskan, menulis alasannya, dan produksi jalan fase
demi fase tanpa pertanyaan di tengah.
