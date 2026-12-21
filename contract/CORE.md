# CORE — Aturan Kritis Universal

Kontrak inti lintas genre/platform. Wajib termuat utuh di setiap
fase. Aturan yang tak termuat dianggap tidak ada; file ini yang
memastikan aturan pengubah keputusan selalu termuat. Detail genre
tetap milik skill fase; angka ambang milik `contract/rules.yaml`;
mode dialog milik `contract/dialog-mode.md`. Prosa skill bertabrakan
dengan CORE = CORE menang; konflik angka = nilai lebih ketat
sementara + catat, berhenti hanya canon/IP/biaya/izin unggah.

## 1. Dialog pembawa narasi

- Cerita bergerak lewat dialog dan reaksi, bukan narator penjelas.
  Narasi/TTS tidak menceritakan yang sudah terlihat di frame.
- **Uji 5 pintu** tiap baris terkunci: (1) mengubah hubungan/
  keputusan, (2) hanya tokoh ini yang bisa mengucapkannya,
  (3) subteks ≠ teks permukaan untuk baris kunci, (4) memuat
  informasi/janji yang dibayar kemudian, (5) muat jendela timing
  klip tanpa menimpa kontak/aksi. Gagal satu pintu = tulis ulang.
- **Line book terkunci** sebelum generate: tiap baris punya id,
  pembicara, teks persis, jendela detik, lawan bicara terlihat,
  dan daftar non-pembicara. Voice bible membedakan delivery per
  tokoh; register deklarasi seragam = cacat naskah.
- Signature line ditanam → dibantah → dibayar; baris biasa/
  manusiawi mendahului baris besar.
- Dialog kilat di klip aksi: dialog tidak menghentikan tempur dan
  tidak menurunkan tempo (detail: skill tempo/tempur).

## 2. Keyframe-first, bible sebelum naskah

- Master bible + character/scene sheet terkunci sebelum naskah/
  manifest. Tokoh orisinal/berlisensi; `ip_status` belum jelas =
  berhenti sebelum generate.
- Keyframe final per klip tokoh lolos QC mata + persetujuan
  tercatat (file, hash, penyetuju, waktu) sebelum video apa pun.
- Klip tokoh fotorealistik hanya image-to-video dari keyframe
  disetujui; text-to-video murni dilarang. Satu klip, satu shot,
  satu gerakan utama, bahasa kamera nyata.
- Prompt hanya hasil render manifest lolos checker. Prompt karangan
  bebas untuk klip berdialog/fotorealistik dilarang; penolakan
  checker bukan hambatan untuk diakali (termasuk `--force`).

## 3. Pilot risiko terbesar

- Pilot = klip risiko terbesar proyek (dialog tersulit, skala
  tersulit, kontak tersulit), bukan klip termudah/pertama.
- Batch tidak dimulai sebelum pilot lolos gerbangnya: QC teknis
  berangka + bukti dialog (transkrip kata-per-kata bila mode
  native/hybrid) + vonis pemilik. Forced-pass dicatat sebagai
  deviasi berlabel, bukan lolos bersih.
- Gagal pilot = perbaiki di fase pemilik cacat; jangan mengulang
  prompt sama persis; retake mengubah satu variabel.

## 4. Hadap musuh (konflik)

- Selama konflik, pahlawan/pembicara tidak pernah membelakangi
  musuh: dada, wajah, tatapan, dan senjata selalu menghadap musuh.
- Mundur hanya sambil menghadap musuh, atau diagonal sambil tetap
  mengawasi musuh. Satu frame punggung-ke-musuh = QC merah,
  wajib retake/perbaikan; tidak boleh dicatat-lalu-lanjut.

## 5. Face-to-face dan speaker lock

- Dialog diucapkan face-to-face ke lawan bicara yang terlihat:
  wajah, badan, dan eyeline ke target; tidak bicara ke kamera
  kecuali beat secara eksplisit memerintahkannya.
- Hanya mulut pembicara baris itu yang bergerak. Non-pembicara
  terlihat: mulut tertutup dan diam ("mouth closed and still"),
  bereaksi tanpa bicara. Daftar non-pembicara diturunkan dari
  tokoh terlihat dikurangi pembicara, bukan diisi bebas.
- Mode voiceover: tokoh dalam frame tidak berbicara (mulut
  tertutup); suara datang dari jalur finishing. Mode ditentukan
  `contract/dialog-mode.md`, bukan skill yang terakhir dibaca.

## 6. Bukti sebelum label

- Urutan wajib: ingest klip → vonis QC terikat hash file →
  rakit → posting. Fase berikutnya tidak menerima input bebas
  tanpa memeriksa vonis fase sebelumnya.
- **Final-label blocker:** tanpa vonis rilis terikat hash file
  final, dilarang label "final"/"rilis"/"siap posting". Deliverable
  berdeviasi wajib ledger deviasi dan label jujur
  (draf/deviasi/forced-pass), tidak pernah label bersih.
- Klaim kualitas ("realistis", "setara referensi", "film mahal")
  hanya sesudah pemilik menilainya; agen melaporkan bukti berangka.
- Subtitle mengikuti audio terucap terverifikasi, bukan naskah.

## 7. Default aman

- **Brand default `null`:** tanpa watermark/kredit/brand apa pun
  kecuali profil pemilik proyek ini menyatakannya tertulis.
  Placeholder brand tidak lolos render. Brand/canon proyek lain
  tidak pernah masuk inti repo.
- **DILEWATI/AMBIGU = belum terbukti.** Pemeriksaan wajib yang
  dilewati, alat tak terpasang, atau hasil ambigu berstatus
  UNVERIFIABLE dan memblokir label final — bukan peringatan hijau.
- Mode dialog default aman: lihat `contract/dialog-mode.md`
  (fotorealistik = voiceover kecuali pilot membuktikan native).
- Gate relevan default menyala untuk manifest baru; mematikan gate
  butuh alasan tertulis + tanggal kedaluwarsa di manifest.
  Peringatan pada aspek wajib bukan lolos.

## 8. State di manifest

- Manifest adalah satu-satunya state: rencana, `attempts[]` per
  klip (take_id, hash, salinan kanonis, status), registry klip,
  `audio_ledger`, `outputs` terikat hash, vonis QC, disposisi
  peringatan, exception dan forced-pass pemilik terstruktur.
- Hasil generate/QC/rakit kembali ditulis ke manifest pada giliran
  yang sama; manifest hijau basi (rencana saja) tidak membuktikan
  apa pun tentang hasil.
- Rakit hanya dari registry: file di luar registry, hash tak cocok,
  atau jalur audio tak cocok ditolak. "File terbaru" ditentukan
  registry, bukan nama file/ingatan.
- Sesi baru melanjutkan dari manifest saja; laporan merujuk
  manifest, tidak menggantikannya.

## 9. Audio: satu jalur, tanpa carryover

- Satu jendela, satu jalur suara dialog. Mode
  `narator_dialog_asli`: narator dan dialog asli bergantian per
  `audio_map`, narator diam selama dialog asli. **Suara ganda
  dilarang** dan **dialog asli tidak boleh dihapus/diganti TTS**
  tanpa exception pemilik per klip — dialog asli adalah jiwa film.
- **No-carryover-mix:** rakitan baru dibangun dari jalur audio
  terencana per klip di `audio_ledger`, bukan mewarisi mix rakitan
  sebelumnya. Tabel jalur audio tercetak tiap rakitan.
- TTS/narator tempelan hanya untuk klip yang dialognya terbukti
  kosong/salah kata, dengan exception pemilik tercatat di
  `audio_ledger` (detail: `contract/dialog-mode.md`).
- Loudness/true-peak terukur di file final sesuai `rules.yaml`.

## 10. Profil lingkungan dan kuota

- Sebelum dry-run/generate, nyatakan profil lingkungan tertulis:
  provider/generator, satuan biaya, kuota + waktu reset, durasi/
  rasio klip, dukungan referensi & audio native, konkurensi,
  alat bukti tersedia (transkripsi, ffmpeg, font).
- Angka kuota/durasi adalah profil, bukan hukum universal. Rencana
  melebihi kuota tanpa rencana batch/waiver tertulis = belum siap
  generate; fallback visual (mis. gerak-keyframe) tidak boleh
  menyusup berlabel final.
- Preflight sebelum generate pertama: checker hijau, prompt render,
  keyframe disetujui, alat bukti audio terbukti jalan. Alat bukti
  tak terbukti = mode yang membutuhkannya tidak boleh dipilih.
- Generator menolak/kuota habis: berhenti giliran yang sama,
  laporkan error persis, jangan ganti rute/biaya diam-diam.
  Tidak unggah bahan pemilik / rute berbayar tanpa izin eksplisit
  menyebut layanan + bahan. Rahasia tidak ditulis ke repo/laporan.

## 11. Peta muat per fase (anggaran baris)

Wajib-muat per fase ≤1.500 baris: START-HERE + CORE ini +
`contract/dialog-mode.md` (fase berdialog) + satu skill fase +
bagian relevan skill pendamping. Pack genre tak terpilih tidak
dimuat. Lampiran pelajaran/contoh hanya bila fase membutuhkannya.

| Fase | Wajib muat (selain START-HERE + CORE) |
|---|---|
| 0 Brief/routing | router lintas-genre; attention-war |
| 1 Bible/sheet | bible-master; still-keyframe (sheet); realisme bila fotorealistik |
| 2 Naskah/dialog | narasi-micro-drama; dialog-mode; serial-pahlawan bila serial |
| 3 Shot/blocking | sutradara-film atau pack genre terpilih; tempur/tempo bila aksi |
| 4 Manifest/prompt | kompilator-narasi-prompt; rules.yaml; dialog-mode |
| 5 Pilot | gerbang-janji; dialog-mode; skill genre terpilih |
| 6 Generate batch | gerbang-janji; orkestrasi-worker bila paralel |
| 7 QC mentah | standar-produksi (QC); gerbang-audio; realisme bila fotorealistik |
| 8 Edit/audio/finishing | finishing-film; gerbang-audio; dialog-mode |
| 9 QC final | standar-produksi (QC final); finishing-film |
| 10 Posting | finishing-film (paket posting); attention-war |

## 12. Gerbang dan laporan

- Fase 0–10 berurutan, tidak dilompati; kegagalan kembali ke fase
  pemiliknya, cacat hulu diperbaiki di hulu, bukan ditambal edit.
- QC: hijau lolos; kuning lolos + peringatan berangka tercatat;
  merah/UNVERIFIABLE pada aspek wajib = berhenti. Satu merah =
  tidak lolos.
- Tanya pemilik hanya: canon/IP, biaya/rute baru, izin unggah.
  Selebihnya pakai default tertulis, catat, jalan.
- Laporan berurutan: tahap fase; selesai + bukti berangka;
  hambatan persis (teks error); kekurangan/deviasi jujur; langkah
  berikut + keputusan dibutuhkan; versi skill yang dipakai.
  Dilarang janji jam selesai tak terverifikasi dan menyembunyikan
  fallback.

## 13. Vonis jujur, approval, deliverable (v1.19)

- Vonis checker disebut per stage persis: plan=`PLAN_VALID`
  (bukan siap generate), pilot=`READY_TO_GENERATE`,
  final=`READY_TO_RELEASE`. Dilarang "checker hijau" tanpa stage.
- Approval hanya lewat `verdict_event` {by, at, scope,
  hash_yang_disetujui, kutipan_vonis, kanal}; `approved_by`
  string bebas bukan bukti, placeholder contoh berawalan
  `CONTOH-`, diam bukan setuju.
- `project.deliverables[]`: tepat satu master `primary:true`;
  discovery/teaser sekunder. Perubahan durasi master =
  keputusan pemilik tercatat.
- Subtitle `subtitle_profile` + timing word-timestamp untuk
  final (interpolasi = DRAFT); music_bible berlisensi terstruktur;
  konten sakral utuh sesudah CTA, tidak wallpaper/TTS, peninjau
  tercatat; posting per platform dari deliverable primary;
  registry_selected satu terpilih per aset, superseded dipindah
  `_superseded/` giliran yang sama.
