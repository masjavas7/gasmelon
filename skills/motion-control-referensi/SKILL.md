---
name: "motion-control-referensi"
description: "Motion control: tokoh dari foto mengikuti gerak video referensi (driving video) semirip mungkin lewat Viggle/Kling/Wan/Runway/pose-guided, protokol dua tokoh dan irama, QC frame-per-frame. Pakai hanya untuk permintaan gerak sama persis seperti video contoh dan ada driving video yang berhak dipakai. Jangan pakai untuk video orisinal dari prompt teks; prompt tidak pernah sama persis."
---

# MOTION CONTROL REFERENSI — Gerak Sama Persis dari Video Contoh

## Presedensi & status gerbang (identik semua skill)

- Presedensi: keselamatan/izin pemilik > `AGENTS.md` (perilaku) >
  skill genre/episode spesifik > standar umum > lampiran/pelajaran
  bertanggal. Amendemen menandai `[DIGANTI: ...]` atau menghapus
  aturan lama, bukan menumpuk; pelajaran bertanggal di ekor hanya
  catatan sejarah, tidak mengubah badan utama.
- **LOLOS** = semua ambang hijau. **LOLOS DENGAN PERINGATAN** =
  hanya butir yang di skill ini ditandai peringatan, disebut
  satu-satu beserta angkanya; pemilik yang menerima peringatan itu.
  Selain itu **GAGAL** = berhenti di gerbang itu.
- Canon tokoh: state episode/master bible menang atas skill umum;
  tokoh mati tidak dihidupkan tanpa keputusan pemilik tertulis di
  bible.
- Lingkungan/path mesin pemilik adalah lampiran opsional
  khusus-mesin, bukan hukum; di mesin lain verifikasi ulang.

## Kontrak pemakaian

- **Scope:** hanya permintaan "geraknya sama persis seperti video
  ini" dengan driving video. Di luar scope: video orisinal dari
  prompt teks (itu standar/genre), menyalin aset/dialog/audio orang
  tanpa hak.
- **Pemicu:** "geraknya sama persis seperti video ini".
- **Input wajib:** file mp4/mov referensi sebagai driving video,
  foto/gambar tokoh, dan **tiga izin terpisah yang tertulis**:
  (1) hak memakai driving video itu, (2) izin mengunggah bahan
  pemilik ke layanan X yang disebut namanya, (3) izin biaya/akun
  bila rute berbayar/berakun. Link publik bukan izin pakai; video
  viral orang lain tidak boleh diunduh/dipakai hanya karena pemilik
  memberi link — tanpa dasar hak yang dicatat, berhenti di
  analisis/persiapan.
- **Keluaran wajib:** routing mesin + alasannya, hasil replacement,
  QC frame-per-frame melawan referensi dengan status PERSIS/DEKAT/
  TEMA SAJA (definisi Bagian 4), batas jujur kemiripan.
- **Larangan mutlak:** menjanjikan sama persis dari prompt teks;
  unggah bahan pemilik tanpa izin (2); memakai driving video tanpa
  izin (1); memakai demo gratis yang mengganti tokoh sebagai hasil
  final tanpa menyebutnya; mengganti/memakai tokoh anak dari video
  orang lain tanpa hak jelas.
- **Gerbang lolos:** status PERSIS pada QC Bagian 4. DEKAT hanya
  LOLOS DENGAN PERINGATAN bila pemilik menerima celahnya tertulis.
  TEMA SAJA = GAGAL motion control.

> Pelajaran asal: prompt teks saja TIDAK PERNAH menghasilkan gerak
> yang sama persis dengan referensi. Prompt hanya meniru
> *tema/mekanik*. Gerak persis butuh driving video yang dibaca
> mesin motion control frame demi frame.

## 1. Prinsip teknik

Motion control memisahkan tiga input, masing-masing satu tugas:

| Input | Mengendalikan |
|---|---|
| Video referensi (driving video) | Gerak, timing, posisi tubuh, ekspresi, sering juga kamera |
| Gambar tokoh | Identitas: wajah, kostum, proporsi, gaya |
| Prompt teks | Dunia: latar, cahaya, suasana. TIDAK mengendalikan gerak |

Dua keluarga mesin:

1. **End-to-end / performance capture** (Kling Motion Control,
   Runway Act-Two, Wan-Animate-2): model membaca driving video
   langsung, tanpa skeleton eksplisit.
2. **Pose-guided** (Wan2.2 Animate, MimicMotion, MagicAnimate,
   AnimateAnyone, Champ, StableAnimator): pose skeleton diekstrak
   dulu (DWPose/OpenPose/SMPL), lalu menggerakkan gambar tokoh.
   Identitas dijaga modul referensi (ReferenceNet/ID adapter);
   tanpa modul itu hasil bisa merosot jadi render skeleton.

## 2. Routing mesin (pilih sebelum produksi)

Tabel per 2026-12-11. Sebelum berjanji, verifikasi mesin masih
tersedia + syarat akun/biaya hari itu dan laporkan; nama/kemampuan
mesin berubah dan tabel lama bukan janji ketersediaan.

| Kebutuhan | Mesin | Catatan keras |
|---|---|---|
| Ganti SATU tokoh di adegan referensi, latar+kamera+tokoh lain tetap | **Viggle Mix** atau **Wan2.2 Animate Mix** (replacement) | Paling dekat ke "sama persis" untuk adegan dua orang |
| Ganti BEBERAPA tokoh sekaligus | **Viggle Multi** | Satu gambar per tokoh yang diganti |
| Tokoh foto melakukan gerak referensi di dunianya sendiri | **Kling Motion Control** (2.6/3.0) / **Wan2.2 Animate Move** / **Runway Act-Two** | SATU performer: referensi multi-orang, yang dipakai yang terbesar di frame — tokoh lain hilang |
| Open-source, GPU sendiri | Wan2.2 Animate (ComfyUI), MagicAnimate, AnimateAnyone, Champ, StableAnimator, MimicMotion | Butuh GPU NVIDIA besar (model 14B/SVD); mesin tanpa GPU tidak bisa (verifikasi mesin yang dipakai, bukan asumsi) |
| Hanya prompt, tanpa file referensi | generator teks-ke-video pemilik | Hasil = pendekatan tema, BUKAN motion control. Labeli apa adanya |

Aturan input terukur (semua mesin):
- Driving video: satu shot kontinu tanpa cut; gerak kamera
  < 10% lebar frame selama klip; tubuh performer utuh terlihat
  ≥ 90% durasi dan tidak tertutup tokoh/properti lain; durasi
  lazim 3–30 detik. Di luar ambang ini nyatakan risikonya di
  dry-run, jangan diam-diam lanjut.
- Gambar tokoh: framing cocok dengan driving video (full-body lawan
  full-body); rasio tinggi badan tokoh dalam gambar selisih
  ≤ 20% dari rasio performer di frame; tangan/kaki yang akan
  bergerak terlihat di gambar.
- Orientasi: mode "matches video" = referensi mengendalikan arah
  hadap+kamera; "matches image" = arah hadap gambar dipertahankan.
  Sebut mode yang dipilih di laporan.
- Properti di tangan performer adalah titik rawan: pose tangan
  terbaca, bendanya sering berubah/hilang. Kunci properti di prompt
  dan periksa di QC frame.

## 3. Protokol produksi

1. **Catat tiga izin** (Kontrak) dan dapatkan file driving video.
   Link halaman (Facebook/YouTube) bukan input mesin dan bukan
   izin. Tanpa file yang berhak dipakai, berhenti di persiapan.
2. **Analisis terukur** dengan tool repo (dari root repo):
   `python3 tools/analisis_referensi.py <referensi.mp4> --out <folder_output>`
   (`--help` untuk opsi; `--skip-whisper` bila hanya visual +
   loudness). `[DIGANTI: rujukan putus scripts/analyze_reference.py
   — folder scripts/ tidak ada di repo.]` Keluaran dipakai untuk
   durasi/resolusi/fps, peta cut, frame kontak, dan timestamp
   ketukan/beat yang dicatat manual dari audio bila tool tidak
   mengeluarkannya.
3. **Peta gerak (motion map)** ditulis sebelum generate: per tokoh
   (posisi di frame, lintasan, aksi per beat), properti, kamera,
   trek irama audio. Contoh terisi di Bagian 5 (contoh analisis
   saja, bukan izin pakai).
4. **Pilih rute** dari tabel Bagian 2 sesudah verifikasi
   ketersediaan hari itu. Multi-tokoh satu diganti: replacement
   (Mix), bukan Move satu performer.
5. **Siapkan gambar tokoh** sesuai framing performer target
   (ambang Bagian 2). Performer berjongkok/duduk: gambar berdiri
   full-body tetap dipakai mesin replacement; untuk Move, samakan
   pose awal sedekat mungkin.
6. **Maks 1 take sebelum vonis pemilik/koordinator.** QC take itu
   (Bagian 4) dulu; take berikutnya butuh persetujuan biaya/kuota
   yang menyebut jumlah take. Jangan batch banyak take sebelum
   take pertama dinilai.
7. **Audio:** trek referensi hanya dipertahankan bila hak atas
   musik/suara di dalamnya jelas; bila tidak, buat audio baru dan
   nyatakan. Audio baru: ketukan mendarat di timestamp beat
   ± 1 frame, bukan sekadar "berirama".
8. **QC sama-persis** (Bagian 4) dan laporkan celahnya jujur:
   beat mana meleset, properti mana berubah, tokoh mana drift.

## 4. QC melawan referensi (gerbang wajib)

Bandingkan output vs referensi pada timestamp yang sama (frame
tiap 0,5 detik dari analisis Bagian 3 langkah 2):

- [ ] Jumlah tokoh tepat; tidak ada tokoh hilang/ganda
- [ ] Posisi pusat tiap tokoh selisih ≤ 5% lebar frame dari
      referensi; skala (tinggi tokoh) selisih ≤ 10%
- [ ] Pose kunci tiap beat sama pada frame beat yang sama
      (lompatan mendarat di ketukan yang sama)
- [ ] Offset gerak-vs-ketukan audio ≤ ±1 frame (±0,04 dtk @24fps)
- [ ] Properti tetap di tangan pemiliknya, bentuk tidak berubah
- [ ] Identitas tokoh pengganti konsisten (wajah, kostum, aksesori)
- [ ] Kamera sama (gerak < 10% lebar frame bila referensi diam),
      latar utuh
- [ ] Tidak ada teks/logo/watermark generator

Status (satu-satunya definisi):
- **PERSIS** = semua butir ya = LOLOS.
- **DEKAT** = ada butir meleset yang dicatat satu-satu + angkanya;
  hanya LOLOS DENGAN PERINGATAN bila pemilik menerima celah itu
  tertulis. Tanpa penerimaan pemilik, DEKAT belum boleh dikirim
  sebagai hasil akhir.
- **TEMA SAJA** = gerak tidak mengikuti referensi = GAGAL motion
  control; labeli pendekatan tema, jangan disebut motion control.

## 5. Contoh peta gerak (analisis saja, BUKAN izin pakai)

Contoh ini mencatat mekanik irama dari sebuah reel publik
(ibu menampi beras, balita menari di belakang; koreksi pemilik
2026-12-11: ketukan tampi adalah beat musiknya, anak mengikuti
irama suara menampi). Contoh analisis saja, bukan izin memakai
video itu; tokoh anak dari video orang tidak diganti/dipakai tanpa
hak jelas. ID/tautan sumber tidak dicantumkan sebagai bahan pakai.

- **Tokoh A (target replacement pada contoh)**: dewasa berjongkok
  di depan, menampi beras dengan tampah anyaman besar, goyangan
  berirama menghasilkan ketukan; tidak menoleh ke kamera/anak.
- **Tokoh B (tetap pada contoh)**: balita di anak tangga belakang;
  melompat/mengayun tangan/berputar, mendarat tepat di tiap
  ketukan tampi.
- **Properti**: tampah anyaman gelap + beras putih, hanya di
  tangan A. **Kamera/latar**: statis, teras rumah siang cerah.
- **Rute yang benar untuk mekanik ini**: replacement satu tokoh
  (Mix) dengan driving video yang berhak dipakai + foto tokoh;
  audio hanya bila haknya jelas (Bagian 3 langkah 7). Move satu
  performer membuang salah satu tokoh. Prompt-only = TEMA SAJA.
- **Syarat eksekusi**: file mp4 yang berhak dipakai + tiga izin
  tertulis + akses mesin hosted (akun/kredit) atau GPU untuk
  open-source, terverifikasi hari itu.

## 6. Sumber riset (diakses 2026-12-11)

Klaim kemampuan mesin hanya dari sumber [resmi] atau uji sendiri;
[blog]/[repo] adalah petunjuk, bukan fakta mesin. Verifikasi ulang
sebelum janji (Bagian 2).

Mesin & panduan:
- [blog] Kling Motion Control: https://www.kapwing.com/resources/how-to-use-kling-motion-control-a-guide-for-video-creators/
- [blog] Kling Motion Control (uji lapangan): https://voyager.so/blog/kling-motion-control
- [resmi] Runway Act-Two: https://help.runwayml.com/hc/en-us/articles/42311337895827-Performance-Capture-with-Act-Two
- [resmi] Wan2.2 Animate ComfyUI: https://github.com/Comfy-Org/docs/blob/main/tutorials/video/wan/wan2-2-animate.mdx
- [blog] Wan2.2 Animate Mix vs Move: https://aireiter.com/blog/wan2-2-animate-guide
- [blog] Viggle Mix/Motion Control/Multi: https://aiforeverytask.com/viggle-ai-motion-control/
- [blog] Perbandingan platform motion transfer: https://www.dreamdrive.ai/learn/cross-platform/copy-motion-from-reference-video-which-platform-for-what/

Repo skill agent yang ditemukan (pelajari polanya; jangan pasang
kode pihak ketiga tanpa memeriksa isinya dan izin pemilik):
- [repo] pose-guided-video-generation: https://github.com/lcyluke/agentark/blob/HEAD/fleet/skills/mlops/pose-guided-video-generation/SKILL.md
- [repo] doany-controlnet-pose: https://github.com/janpereira-dev/skillscurate/blob/HEAD/.agents/agent-hub/runtime/reference-only/doany-controlnet-pose/SKILL.md
- [repo] comfy-wan22-fun-control: https://github.com/danieljaehne/skill-hub/blob/HEAD/content/skills/comfy-wan22-fun-control/SKILL.md
- [repo] control-to-video (ComfyUI Wan VACE/LTX-2): https://affpapa.org/en/nevibecode/skills/control-to-video

Riset pose-guided (2026-12-11): MimicMotion (Tencent, DWPose, maks
72 frame 576×1024), MagicAnimate & AnimateAnyone (ReferenceNet),
Champ (SMPL 3D), StableAnimator (ID-preserving).
