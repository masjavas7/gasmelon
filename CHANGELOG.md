# Changelog

## 1.31.0 — 2026-12-21

- Pelajaran lapangan HOTNEWS/realisme: host opini wajib
  terlihat berbicara ke kamera, lokasi/bukti memakai foto
  asli ber-kredit, film digenerate AI tetapi tidak boleh
  terasa AI (selfie HP, tanpa teks pakaian/papan raksasa,
  pilot native dialog tersulit sebelum batch).

## 1.30.0 — 2026-12-21

- Semua perbaikan peta HOTNEWS diterapkan: registri hak
  berlisensi/berizin dengan kedaluwarsa ditegakkan checker,
  diff koreksi publik, detektor kontradiksi pada papan
  puzzle, log dan laporan kalibrasi, antrean tinjauan hukum
  untuk risiko kuning yang menyebut pihak nyata, dan paket
  lead magnet otomatis dari brief yang lolos checker.

## 1.29.0 — 2026-12-21

- Audit konsistensi HOTNEWS: ID duplikat ditolak, klaim inti
  wajib source_url, urutan waktu mustahil ditolak, skor bukti
  tinggi wajib topangan S4 atau dua grup independen, hash
  aset bukti wajib SHA-256 penuh.
- Intake aset `tools/hotnews_intake.py` dan graf sumber pada
  papan puzzle. Batas terbuka dicatat jujur di skill Bagian 16.

## 1.28.0 — 2026-12-21

- Mode D Docuvlog dari studi referensi video Ferry Irwandi
  tentang post-truth dan hyperreality: kemasan tiga lapis,
  hook pengakuan personal, konsep dulu contoh menanjak,
  refrain aturan, anekdot berlabel, dan penutup perilaku,
  diperbaiki dengan sumber di layar, disclaimer di depan,
  pemisahan tragedi dari contoh ringan, bab, dan takarir
  yang dapat dipilih. Checker menegakkan `docuvlog_pattern`.

## 1.27.0 — 2026-12-21

- Mode D Live: influencer membuka papan puzzle di depan
  penonton dengan tata layar berlabel status, rundown
  30-60 menit, peran host-moderator-penjaga fakta, jeda
  siaran minimal 30 detik, larangan bukti kejutan, hak jawab,
  kill switch live, koreksi di udara, dan aturan klip turunan
  berlabel utuh. Checker menegakkan `live_session`.

## 1.26.0 — 2026-12-21

- HOTNEWS terintegrasi ke manifest: `project.hotnews_gate`
  dan `project.news_attention` ditegakkan checker manifest
  pada stage preflight, sehingga brief kedaluwarsa atau
  berisiko merah memblokir generate.
- Generator papan puzzle `tools/hotnews_puzzle.py`: matriks
  klaim-aset, garis waktu, kontradiksi, lubang puzzle,
  kesiapan lead magnet, dan tindakan berikutnya.
- Peta perbaikan berikutnya dicatat di skill: intake aset,
  graf sumber, detektor kontradiksi, registri hak, diff
  koreksi, dasbor kalibrasi, antrean hukum, paket lead magnet.

## 1.25.0 — 2026-12-21

- HOTNEWS investigasi visual: papan puzzle peristiwa-waktu-
  tempat-manusia, rantai penguasaan aset foto/video/dokumen,
  verifikasi asal-konteks-tempat-waktu-isi-manipulasi-penguat
  independen, bahasa visual dinding bukti dan belah layar
  klaim lawan bukti, serta gerbang hak cipta dan privasi.
- Checker menegakkan `visual_evidence`: aset belum
  terverifikasi tidak tampil sebagai bukti, hak belum jelas
  tidak disisipkan, rekreasi AI wajib berlabel, aset bukti
  wajib hash arsip asli.

## 1.24.0 — 2026-12-21

- Protokol HOTNEWS diperketat: mesin keadaan brief tanpa lompat
  gerbang, tingkat bukti S0-S4 dan independensi sumber, alasan
  skor wajib, matriks bukti-mode, bahasa vonis tanpa klaim
  terbukti S4 dilarang, jendela triase ditegakkan checker,
  daftar periksa jarak alegori, pemisahan verifier/red team
  pada risiko kuning, kill switch tertulis, lead magnet wajib
  siap sebelum CTA, serta monitoring berpemilik dengan tenggat
  koreksi maksimal 24 jam.

## 1.23.0 — 2026-12-21

- HOTNEWS ditetapkan sebagai lead magnet atau pintu depan
  Attention War: corong temukan-percaya-masuk-aktif-lanjut,
  lima aset gratis berbasis ledger, satu CTA per konten,
  izin hubungan eksplisit, segmentasi minat, rangkaian tindak
  lanjut, dan larangan kelangkaan palsu serta CTA komersial
  pada isu berisiko merah.
- Checker menegakkan field `lead_magnet` dan contoh brief
  film serta opini memuatnya.

## 1.22.0 — 2026-12-21

- HOTNEWS Mode D Opini Influencer: persona kreator, struktur
  opini 60-120 detik, rumus kalimat aman, label opini,
  disclosure, hak jawab, label presenter AI, dan lima templat
  opini. Mode D adalah jalur pendamping terpisah dari film
  alegori Mode B, dengan ledger klaim yang sama.
- Checker menegakkan field Mode D dan contoh brief opini
  `examples/contoh-brief-hotnews-opini.json` ditambahkan.

## 1.21.0 — 2026-12-21

- HOTNEWS dikembangkan menjadi protokol operasi
  HOTNEWS-0 sampai HOTNEWS-9: intake, radar, ledger, skor,
  mode, friction, beat, red team, preflight, posting/koreksi.
  Ditambah peran terpisah, triase umur momentum, jangkar skor,
  lima templat alegori baru, tingkat koreksi, kill switch, dan
  kalibrasi skor sesudah rilis.
- Checker mesin `tools/check_hotnews.py` dengan stage
  brief/preflight/posting, contoh
  `examples/contoh-brief-hotnews.json`, dan tes gerbangnya.
  Checker menegakkan ledger, bantahan, risiko, kedaluwarsa,
  alegori, flag keamanan, red team, label, dan monitoring.

## 1.20.0 — 2026-12-21

- Skill baru `hotnews` (**HOTNEWS**, 23 skill): engine L0
  pendamping Attention War hasil reverse engineering Master
  Edition, khusus mengangkat berita viral ke film pendek.
  Ledger klaim berstatus, skor momentum-bukti-adaptasi-risiko,
  mode jurnalistik/alegori folklor/satire jelas, friction etis,
  beat 120 detik, red team, dan protokol koreksi.
- Angka ambang `attention_news` di `contract/rules.yaml`;
  routing AGENTS/README/INSTALL dan registry L0 diperbarui.
  Checker manifest belum menegakkan field `news_attention`
  (artefak brief Fase 0 sampai skema diperbarui).

## 1.19.0 — 2026-12-21

Pelajaran produksi narasi-led nyata (narator pendongeng + dialog
asli): kegagalan bukan aturan kurang, melainkan mode dialog biner,
checker field bukan pengalaman, approval string bebas, dan
finishing/posting tanpa kontrak terukur.

- Mode `narator_dialog_asli` + `clips[].audio_map` lane
  bertimestamp; narator diam selama dialog asli (overlap >0,15 dtk
  error); menghapus dialog asli wajib exception per klip; final
  wajib transkrip terverifikasi + korelasi waveform >=0,90
  (`audio_gate.py --korelasi-ref`).
- Approval hanya `verdict_event` berkutipan+hash; placeholder
  `CONTOH-`. Vonis checker jujur PLAN_VALID/READY_TO_GENERATE/
  READY_TO_RELEASE (`check_prompts.py --stage`); beat duplikat dan
  skala close-up <=45% error pada v1.19.
- `subtitle_profile` + tool satu kata aktif center vertikal,
  timing word-timestamp wajib final. Voice casting gate >=3
  kandidat ber-vonis hash; pitch shift >±5% exception.
- `deliverables[]` master primary vs discovery, `music_bible`
  berlisensi + aturan konten sakral, `posting` per platform
  (tautan di caption, kata kunci episode, thumbnail <=3 kata),
  `registry_selected` + `tools/bersih_versi.py`, `retention`
  keyframe. Contoh `examples/contoh-manifest-narasi-led.json`,
  tes `test_v119_narasi_led.py`.

## 1.18.0 — 2026-12-21

P0 universal dari audit bottleneck: repo menegakkan bukti
pasca-produksi, bukan hanya janji pra-produksi, agar agen AI
mana pun yang hanya membaca repo menghasilkan output solid
tanpa ditambal manusia.

- Entrypoint tunggal `START-HERE.md` (53 baris) +
  `contract/CORE.md` (183 baris, peta muat per fase) +
  `contract/dialog-mode.md` (tabel keputusan mode dialog
  realisme×genre×bukti pilot; larangan suara ganda; TTS hanya
  klip dialog terbukti kosong/salah kata + exception pemilik).
- Manifest sebagai state: `environment_profile` (generator,
  kuota nyata, worker, transkripsi), `brand` (null = tanpa
  brand), `attempts` registry, `audio_ledger`, `outputs` +
  vonis rilis, `warning_dispositions`, `exceptions`,
  `plan_hash` terpisah dari ledger. Manifest lama = error
  migrasi jelas, bukan crash.
- Checker bertahap `--stage plan|pilot|final`; stage final =
  final-label blocker (attempt accepted, ledger verdict pass,
  TTS hanya ber-exception, vonis terikat plan_hash).
  UNVERIFIABLE memblokir; transkrip dilewati/ambigu gagal di
  mode rilis (`--release`).
- Gate relevan default menyala manifest v1.18; opt-out hanya
  `not_applicable` beralasan. Margin prompt <100 = error klip
  generate/pilot. Bypass renderer ditutup (`--force` hanya
  diagnostik berpenanda TIDAK LOLOS, exit tetap 1).
- `tools/preflight_audio.py`: ffmpeg + faster-whisper + model
  terbukti sebelum generate; klip native/hybrid tanpa
  preflight = error. Rencana melebihi kuota per request tanpa
  batching = dry-run gagal.
- Rakit hanya dari registry+ledger (`--manifest` = satu-satunya
  mode FINAL, tabel jalur audio tercetak); tanpa manifest
  berlabel BUKAN FINAL. Paket posting menolak vonis rilis
  bukan pass. No-carryover-mix.
- Brand/canon pemilik keluar dari inti: default brand null,
  profil pemilik contoh terpisah
  (`examples/owner-profile.example.json`), checker menolak
  string brand pemilik kecuali profil eksplisit.
- `non_speakers` turunan mesin (hadir minus pembicara);
  contoh manifest dimigrasi ke v1.18; tes
  `test_v118_universal.py`.

## 1.17.0 — 2026-12-20

- Vonis pilot pemilik: komedi-laga dan anime-laga gagal
  realisme (efek tempelan game/kartun); superhero gagal
  kebijakan Flow, kredit refund.
- Gate mesin `vfx_realism`: efek tempur live-action wajib
  interaksi fisik (cahaya memantul kulit/pakaian/tanah,
  debu/kerikil/angin, getaran kamera, motion blur, efek
  tidak bersih, keyframe dokumenter); frasa cartoon
  physics/fisika kartun/game render terlarang jalur
  realistis.
- Dialog-tempur simultan ditegakkan checker:
  `combat_dialogue_continuous`, `action_continues` per beat
  berdialog, min 4 kontak membingkai baris; dialog tidak
  menghentikan aksi tempur 10 detik.
- Contoh komedi/anime/superhero didesain ulang lolos
  checker; tes `test_vfx_realism_gate.py`; pelajaran
  `docs/PELAJARAN-2026-12-20-EFEK-TEMPELAN-GAME-DIALOG-MENGHENTIKAN-TEMPUR.md`.

## 1.16.0 — 2026-12-20

- Anggaran timing dialog penuh 10 detik menggantikan batas kaku
  2 baris: 3 baris pendek ≤8 kata sah bila estimator+0,3 dtk
  reaksi muat jendela berurutan (kalibrasi pilot folklore Omni
  Flash 10,03 dtk, 19 kata/40 suku kata tersampaikan utuh);
  rate tegas 6,4 dan emosional 5,9 suku kata/detik, jeda elipsis
  satu kesatuan 0,4 dtk; face-to-face wajib checker; dialog
  menimpa kontak dan 3 baris kepanjangan ditolak (tes baru
  `test_dialog_timing_gate.py`).
- Pengecualian dialog native fotorealistik berkeputusan owner
  (`dialogue_native_owner_exception`) + anggaran timing lolos.
- Contoh folklore = adegan pilot Mbah Wiryo/Pak Karso/Bu Karso
  3 baris terkalibrasi lolos checker.
- Pelajaran agent tidak mengimplementasikan repo + gerbang
  pra-generate diperkeras di README/AGENTS.

## 1.15.0 — 2026-12-20

SKILL STILL/KEYFRAME/STORYBOARD (vonis pemilik atas keyframe
folklore v1: lolos realisme, gagal skala — petani foreground
terlalu besar, seharusnya tidak lebih besar dari lengan bawah
raksasa; pematang terlalu besar, raksasa tampak berdiri di
pematang. Keyframe v2: petani/petak kecil, tetapi padi depan
kamera sangat besar sehingga skala terasa tebal/rusak —
foreground framing raksasa bertabrakan dengan skala subjek).
Akar masalah: tidak ada skill pemilik craft still; keputusan
shot (wide/drone/sudut kamera), cara pengambilan, dan skala
tidak diputuskan tertulis sebelum prompt; `scale_anchor` frasa
bebas tanpa batas tubuh; pembanding bukan aset terkunci.
Perbaikan: skill baru (22 total) `still-keyframe-storyboard` —
character still, scene still, storyboard panel per shot,
keyframe final first frame; keputusan shot sebelum prompt;
skala terukur berbatas tubuh (petani utuh <= lengan bawah
raksasa, kaki melintasi beberapa petak, gubuk setinggi mata
kaki); audit foreground dekat kamera (foreground framing besar
dilarang untuk subjek raksasa kecuali disengaja terukur); QC
uji ukur; iterasi satu variabel; serah-terima image-to-video.
Gate mesin: checker menolak `scale_anchor` subjek raksasa
tanpa perbandingan tubuh berbatas + tesnya. Protokol pintu
depan README/AGENTS dan routing menyebut skill still sebagai
langkah wajib; rujukan di realisme, folklore (aturan foreground
diamendemen), kompilator, router lintas genre, bible, standar.
Contoh folklore: petani pembanding aset terkunci, scale_anchor
berbatas tubuh. Catatan skala di
`docs/PELAJARAN-2026-12-20-PILOT-TEXT-ONLY.md`.

## 1.14.0 — 2026-12-20

REALISME + KEYFRAME-FIRST DITEGAKKAN MESIN (vonis pemilik atas
pilot 4 genre: gagal total, sangat terlihat AI; raksasa harus
manusia sangat realistis, yang membedakan hanya ukuran sangat
besar; kata kunci: jangan sampai terlihat AI). Akar masalah:
pilot text-to-video murni tanpa keyframe foto realistis,
melanggar aturan keyframe-first repo sendiri, dan gate-nya
opt-in sehingga bisa dilewati. Perbaikan: protokol wajib
generate di pintu depan README + AGENTS (agent wajib membaca
ulang aturan repo sebelum generate dan mentaatinya; prompting
disusun dulu, semua bahan disiapkan dulu, baru generate;
dilarang membakar kuota coba-coba). Skill baru (21 total):
`realisme-sinematik`. Gate mesin: klip tokoh fotorealistik
wajib `generate_mode: image_to_video` (text-to-video/kosong =
error), `reference_file`+sha256+`human_design`,
`first_frame` approved + `keyframe_file` + `approved_by/at` +
`keyframe_qc` 8 aspek, `motion_utama`, `camera_language`,
`imperfection_set`, `dialogue_mode`, `model_tier`,
`credit_budget`, `scale_anchor`; `character_lock_gate`
default menyala fotorealistik; kata look-AI terlarang = error;
compiler menolak render melanggar bahkan `--force`.
`folklore-epik` didefinisikan ulang: manusia biasa berskala
sangat besar (patung batu/lumut dilarang). Contoh folklore/
superhero gate fotorealistik penuh dengan keyframe placeholder
jujur (1 peringatan disengaja), komedi/anime stilisasi
eksplisit. Catatan pembelajaran:
`docs/PELAJARAN-2026-12-20-PILOT-TEXT-ONLY.md`.

## 1.13.0 — 2026-12-20

LINTAS GENRE (mandat pemilik: rumah produksi film AI sangat
profesional + Attention War viralitas tinggi; fase step by
step sistematik). Visi-misi resmi masuk README + AGENTS.
Model genre primer + sekunder + format (enum 26 genre;
`project.genre` lama tetap diterima sebagai primer, format
objek lama tetap diterima). Lima skill baru (20 total):
`sutradara-lintas-genre` (router), `folklore-epik`,
`komedi-laga`, `anime-sinematik`, `superhero-sinematik`.
Gate P0: `ip_status` + `publish_intent` (tokoh berlisensi
tanpa hak/tidak diketahui + monetisasi = GAGAL),
`not_applicable` beralasan menekan peringatan gate tak
relevan, field Attention War baru (`curiosity_gap`,
`reward_payoff`, `comment_trigger`, `distribution_pack`
wajib saat attention_gate; `multiplication_plan` +
`measurement_plan` peringatan), `generate_budget` dikunci
checker. `contract/attention-war.md` diperluas sinkron
dokumen master (distribusi, multiplication, analytics,
etika). Empat contoh manifest kepatuhan penuh tokoh
orisinal lolos checker nol peringatan. Dokumen saran:
`docs/SARAN-DAN-IDE-PERBAIKAN-2026-12-20.md`. Tidak breaking
untuk contoh lama (peringatan lama identik baseline).

## 1.12.0 — 2026-12-20

TEMPUR UDARA MANUSIA SUPER (vonis klip 1 pemilik: pertarungan
manusia super, bukan cuma muter-muter seperti anak kecil;
seharusnya bertarung di atas sambil terbang dan meluncur seperti
referensi). Klip tempur `tempo_gate` wajib memakai ruang
vertikal: field segmen `altitude` (tanah|udara|jatuh), min 2
segmen udara per klip tempur, mengitari di tanah maks 1 segmen
transisi, segmen dialog kilat wajib udara/jatuh selain
sangat_cepat ber-impact; renderer mencetak hukum tempur udara
ke baris TEMPO KILAT. [DIGANTI: mengitari di tanah sebagai pola
utama dialog bergerak — v1.10.0/v1.11.0.] Ambang
`aerial_segments_min`, `circling_ground_max_segments`,
`dialogue_segment_requires_air` di `contract/rules.yaml`.

## 1.11.0 — 2026-12-20

DIALOG KILAT (vonis pilot pemilik: pilot dialog-bergerak
diloloskan dengan catatan setiap dialog membuat laga terasa
lambat dibanding referensi pertarungan cepat/kilat). Diagnosis:
segmen dialog speed cepat tanpa impact + hold akhir lambat
membuat dialog menggantikan pertukaran, dan tempo manifest
tidak ter-render ke prompt. Aturan baru ditegakkan checker saat
`tempo_gate=true`: segmen tumpang tindih baris dialog/bark wajib
`sangat_cepat` dan ber-impact, min 4 dampak/klip aksi 10 detik,
6–9 kontak/klip tempur, hold tempur maks 1,5 detik (keheningan
cerita tertulis `silence_story_beat` maks 3), delivery dialog
`cepat`, kamera tidak pelan selama dialog; renderer mencetak
baris `TEMPO KILAT` ke prompt. [DIGANTI: min 2 dampak/klip,
hold maks 3 detik, segmen dialog tanpa impact — v1.10.0.]
Ambang di `contract/rules.yaml` (`tempo_gerak`), skema
`silence_story_beat`, tes `test_tempo_gate.py` diperbarui.

## 1.10.0 — 2026-12-20

Dialog bergerak (keputusan pemilik): adegan aksi tidak berhenti
untuk bicara. Aturan 2 dari 3 bergerak (pembicara, lawan,
kamera); dialog penuh tetap J3/J4 tetapi sambil mengitari/kejar/
menyerang/menghindar; bark kontak <=3 kata boleh J0-J4, menimpa
kontak, dan bukan turn dialog; batin/komunikasi untuk info
panjang. Ditegakkan checker saat `tempo_gate=true` lewat field
baris `kind`, `motion`, `moving_elements`, `camera_motion`,
`distance` (skema + `tools/manifest_lib.py` + tes). Skill
`tempo-gerak-aksi` Bagian 6, amendemen `tempur-sinematik` dan
gerbang mutlak `AGENTS.md` [DIGANTI: pisah lalu dialog diam].

## 1.9.1 — 2026-12-20

Skill `tempo-gerak-aksi` diperbaiki dari prosa menjadi gerbang
teregakkan: `project.tempo_gate` + `clip.tempo.segments[]` di
skema manifest dan checker `tools/manifest_lib.py` (segmen
menutup durasi klip, maks 3,5 detik, hold maks 3 detik, minimal
2 dampak per klip aksi 10 detik, kamera tidak diam; manifest
lama hanya peringatan), tes `tools/tests/test_tempo_gate.py`,
pengecualian klip dialog/reaksi, definisi kategori kecepatan,
sampel rapat <=0,5 detik untuk hold/ramp, dan tie-break +
fase 4 di `AGENTS.md`.

## 1.9.0 — 2026-12-20

Skill baru `tempo-gerak-aksi` (L3, fase 3) dari bedah video aksi
publik ±44 detik tanpa login: peta gerak bertimestamp, dampak
tiap 3-6 detik, perubahan skala kamera maks tiap ±3 detik,
kamera tidak pernah diam, hold maks ±3 detik diapit burst,
template tempo per klip 10 detik, dan QC motion index. Yang
diambil pola tempo/mekaniknya; tokoh, kostum, dialog, musik, dan
aset referensi tidak disalin. Ambang terkunci di
`contract/rules.yaml` (`tempo_gerak`); registry, routing
AGENTS, README, INSTALL, validator (15 skill), dan lockfile
diperbarui.

## 1.8.1 — 2026-12-20

Perbaikan inkonsistensi: kunci `audio:` ganda di
`contract/rules.yaml` digabung jadi satu blok (nilai tidak
berubah); `INSTALL.md` kini menyebut 14 skill; daftar skill
lengkap dan routing `finishing-film` di `AGENTS.md` dilengkapi
(routing reverse-engineering tidak lagi mencantumkan
finishing-film). Ducking musik/ambience disamakan ke duck
lembut 2-6 dB + EQ pocket 1-2 kHz di semua skill aktif
(gerbang-audio-narasi, micro-drama-sinematik,
narasi-micro-drama, standar-produksi-video), contoh
director's book, dan `contract/rules.yaml`
(`audio.music_ducking_db: [2, 6]`); aturan >=12 dB tinggal
sebagai catatan [DIGANTI]. Hash skill diperbarui.

## 1.8.0 — 2026-12-20

Arsitektur 9 lapis L0–L8 di README/registry/AGENTS: L0
Attention War fase 0, L8 distribusi paket posting fase 10;
finishing-film kembali L6 (bukan L7).

## 1.7.0 — 2026-12-20

Dari studi Daniskills (MIT), visual-skills (CC-BY-4.0),
beat-synced-edit (MIT) — teknik dipelajari, kode sendiri:
`tools/beat_map.py` onset energi skor untuk titik potong;
rhythm ladder + style/action block di tempur-sinematik;
peringatan anti-slop kata sifat kosong di checker.

## 1.6.0 — 2026-12-20

P0+P1 Attention War: attention_gate mewajibkan anchor_line,
binary_choice a/b/payoff, next_episode_title;
`tools/paket_posting.py` membangkitkan caption/varian/
komentar pin/thumbnail dari manifest; rubrik dimensi
attention; studi kasus reel referensi (potongan 1-3 detik,
cut-on-action, jembatan debu, ramah loop).

## 1.5.0 — 2026-12-20

THE ATTENTION WAR sebagai otak strategi L0
(`contract/attention-war.md`): empat tahap perhatian,
perpustakaan hook, friction sehat, A-F-S-D Loop, content
multiplication, analytics loop; `attention_gate` mewajibkan
attention brief fase 0 sebelum bible.

## 1.4.2 — 2026-12-20

Desain watermark/kredit kelas editor: `tools/brand_overlay.py`
PNG alpha pill kaca + ikon emblem emas + tipografi
ber-letter-spacing; drawtext mentah dilarang.

## 1.4.1 — 2026-12-20

Watermark dan kredit wajib pemilik dua baris:
`https://www.facebook.com/masjavas` dan
`https://lajutube.my.id/` (default watermark.py, skill
finishing-film, rules.yaml).

## 1.4.0 — 2026-12-20

Finishing + skor film (riset ReelCue, Sonilo video-to-music,
MUSICAWORLD, chatmonteur): skill baru `finishing-film` (L6,
fase 8-10) — subtitle berjalan ASS karaoke per kata
(`tools/subtitle_berjalan.py`), watermark safe-zone, kredit
berjalan, backsound digenerate dari music bible + cue sheet
per klip sesuai genre/konteks, gerbang lisensi rute musik,
deliverable bersih/posting/soft-sub. `finishing_gate` di
checker. Aturan ducking >=12 dB [DIGANTI] EQ pocket 1-2 kHz
+ duck lembut 2-6 dB.

## 1.3.0 — 2026-12-20

Arsitektur orkestrasi 7 lapis (L0 tata kelola, L1 canon,
L2 cerita, L3 penyutradaraan, L4 kompilasi, L5 gerbang,
L6 operasi, L7 meta): `contract/skills.registry.yaml` satu
sumber kebenaran navigasi (lapis, fase, input/output,
ketergantungan), `tools/cek_orkestrasi.py` memvalidasi DAG
tanpa siklus/naik lapis dan fase 0-10 berpemilik, tabel
README diurutkan per lapis/fase.

## 1.2.0 — 2026-12-20

Koreksi hulu-ke-hilir dari analisis tajam film 2 menit
(dialog benar tetapi belum hidup 5,5/10), agar film
berikutnya profesional sejak bible, bukan ditambal edit:

- Fase produksi diurutkan ulang: master bible + character
  sheet (fase 1) sebelum naskah (fase 2).
- `dialogue_alive_gate`: episode >=6 klip wajib pertukaran
  dua pembicara + baris biasa/manusiawi; subteks
  diperingatkan. Skill narasi-micro-drama: bagian Dialog Hidup.
- `tools/rubrik_episode.py`: skor kesiapan dramatis 8 dimensi
  dari manifest sebelum generate.

## 1.1.0 — 2026-12-20

Dari evaluasi produksi episode blockbuster 12 klip (58 lolos /
34 sebagian / 8 gagal); tiap kegagalan jadi gerbang:

- Skill baru `bible-master`: master bible + character sheet
  semua tokoh/grup/lokasi/properti sebagai gerbang fase sebelum
  naskah/manifest/generate; QC siluet anti-tertukar.
- Checker: `bible_gate` (master bible + sheet semua aset),
  `story_clarity_gate` (world_rule + antagonist_justice dibawa
  dialog 3 klip pertama, beat keraguan hero, kemenangan
  pendukung), ledger `character_state` injuries/damage monoton,
  `group_lock.headcount_exact`, jembatan zona pada Join
  Contract, peringatan 16:9 tanpa crop_plan. Character-lock
  menerima group_sheet.
- Audio: limiter ceiling -2,5 dBTP (rakit sebelumnya tembus
  true peak), `measure_dialogue_windows` mendeteksi dialog
  tenggelam >6 LU di bawah integrated.
- Rakit: `--subtitle-auto MANIFEST` membangkitkan SRT dari
  dialog manifest. Safe-zone: pratinjau crop916 dari master
  16:9. Voice report: sebaran level per pembicara.

## 1.0.1 — 2026-12-20

Audit konsistensi + perbaikan gerbang (keputusan kanonis tercatat
di `contract/rules.yaml`):

- Jarak tempur J0–J2 mengikuti definisi rinci tempur-sinematik
  Bagian 15 (J0 0–0,5 m, J1 0,5–1,5 m, J2 1,5–3 m); dialog musuh
  hanya J3/J4 di semua skill (pengecualian J1 lama dicabut).
- Loudness: target −14 LUFS, hijau −15..−13, kuning sisa rentang
  −16..−12, merah di luarnya.
- Dialog adalah matriks per genre di AGENTS.md + rules.yaml
  (serial/tempur ≤8 kata, micro-drama 6–9 kata tepat 2 baris,
  narasi ≤5 kata); baris pendek tempur estimasi ≤2,0 dtk;
  checker memberi plafon 2n baris untuk genre micro_drama.
- Ensemble (2 berbicara/4 wajah terbaca/6 terlihat) mengalahkan
  sisa aturan maks 2 tokoh terlihat; batas face-to-face 2 tokoh
  hanya untuk klip non-ensemble. Prompt disebut 10 label [0]–[9].
  Kuota dihitung per instruksi pemilik yang mengizinkan generate,
  bukan per pesan. Narasi selesai ≥0,5 dtk sebelum dialog berikut.
- `contract/rules.yaml` kini memuat ambang prompt (≤3800 episode
  baru), ensemble, jeda narasi, dan matriks dialog;
  `manifest.schema.json` menegakkan genre, gate, mode klip,
  tension_marker, dan max_prompt_chars ≤3800; `$id` skema
  diperbaiki ke URN (relatif lama merusak resolusi `$ref`). Contoh manifest
  episode/tempur diselaraskan ke 3800.
- Bug checker: gerbang jarak tempur kini berlaku semua mode
  tempur resmi (bukan hanya mode "tempur"), klip/manifest bukan
  objek menghasilkan error bukan traceback. Test gerbang jarak
  diubah ke unittest.TestCase agar benar-benar jalan di CI.
- `download_face_models.py`: argparse (--help tidak mengunduh),
  URL ter-pin commit opencv_zoo, lock lama diverifikasi dan tidak
  ditimpa bila hash berubah. Pillow ditambah ke requirements.txt.
  `--help` ditangani dry_run.py dan validate_skills.py; blok
  `__main__` test_maturity dipindah ke akhir file.
- `sync_skills.py --check` tidak lagi melaporkan folder
  cadangan installer (`.<nama>.bak-<timestamp>`) sebagai extra.

## 1.0.0 — 2026-12-20

Rilis publik pertama paket skill generik:

- 12 skill: 11 skill produksi generik + `serial-pahlawan`
  (generalisasi serial bersambung tanpa canon series tertentu).
- Kontrak anti-drift: `contract/manifest.schema.json` (enum jarak
  J0–J4, dialog hanya J3/J4), `contract/rules.yaml` (kuota batch
  6, dialog maks 2 baris/klip ≤8 kata, loudness −14 LUFS rentang
  −16..−12, true peak ≤−1 dBTP, retake maks 2), `skills.lock.json`
  versi 1.0.0 dengan sha256 tiap SKILL.md.
- Installer terverifikasi hash dengan backup dan rollback
  otomatis; validator dan contoh manifest lolos checker; CI
  validasi + smoke test.
