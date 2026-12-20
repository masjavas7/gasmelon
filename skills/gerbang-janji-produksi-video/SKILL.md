---
name: "gerbang-janji-produksi-video"
description: "Gerbang janji produksi video: verifikasi generator dengan pilot klip risiko terbesar sebelum berjanji, definisi kanonis kuota/pilot/approval-hash, laporan tonggak tanpa ditagih, fallback disampaikan begitu diketahui. Pakai sebelum memulai produksi video AI apa pun dan setiap generator menolak/403/kuota habis. Jangan pakai untuk urusan audio atau naskah."
---

# Gerbang Janji Produksi Video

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

## Definisi kanonis (satu-satunya; skill lain merujuk ke sini)

- **Kuota:** maks 6 per instruksi pemilik yang mengizinkan
  generate (`AGENTS.md` Bagian 4 butir 3). Cara hitung tunggal:
  setiap panggilan video yang menghasilkan file = 1 kuota, apa pun
  durasinya (klip 10 dtk maupun take 30 dtk = 1), termasuk pilot
  dan retake. Panggilan ditolak tanpa file = 0 tetapi tidak diulang
  pada giliran yang sama dan wajib dilaporkan dengan teks error
  persis. Gambar diam tidak menghitung kuota video. Instruksi baru
  pemilik yang mengizinkan generate membuka jatah baru; laporan
  agent tidak. `[DIGANTI: frasa "180 detik per pesan" dan hitungan
  detik per pesan — dihapus 2026-12-18.]`
- **Pilot LOLOS** hanya bila ketiganya terpenuhi: (1) file pilot
  terverifikasi ada (durasi/dimensi dicek, bukan klaim worker),
  (2) QC terukur risiko utamanya hijau, DAN (3) pemilik menyatakan
  diterima. QC hijau tanpa vonis pemilik belum membuka batch.
  Still pilot (gambar diam) adalah gerbang terpisah sebelum pilot
  klip bila genre/episode memakai still; dry-run menyebutkan mana
  yang berlaku. Pilot yang LOLOS menjadi klip produksi dan
  terhitung kuota.
- **Approval hash** = sha256 atas `manifest.json` + prompt hasil
  render (`AGENTS.md` Bagian 3; file referensi tercantum di
  manifest sehingga ikut terikat hash). **Idempotency
  key** = sha256(prompt + hash referensi + parameter generate).
  Definisi operasional manifest/checker ada di
  `kompilator-narasi-prompt`; skill ini dan
  `orkestrasi-worker-paralel` memakai definisi di sini, tidak
  membuat varian sendiri. Manifest/prompt/referensi berubah =
  approval gugur untuk turunan terdampak dan checker dijalankan
  ulang.
- **Berhenti saat 403/kuota/wilayah/akun:** berhenti SEMUA generate
  pada giliran itu (`AGENTS.md` Bagian 4 butir 2); jalur
  non-generate (naskah, prompt pack, sheet, script, QC, paket
  posting draf, aset sampai prompt final) lanjut. Jangan mencoba
  rute lain yang mengubah janji/biaya tanpa izin. Generate lagi
  hanya atas instruksi baru pemilik yang mengizinkan generate;
  prompt yang sama persis tidak diulang — staging diubah dulu.
  Token agent bukan kuota video.

## Kontrak pemakaian

- **Scope:** semua produksi video AI generate (semua genre),
  sebelum janji diberikan dan setiap generator menolak. Di luar
  scope: audio (itu `gerbang-audio-narasi`), naskah/dialog (itu
  `narasi-micro-drama`; dialog kanonik, larangan "Antre.
  Satu-satu.", 5 pintu dialog, tempur bercerita diatur di sana).
- **Pemicu:** awal produksi video AI; penolakan generator apa pun.
- **Input wajib:** rencana jumlah klip, manifest LOLOS checker,
  dan klip risiko terbesar sebagai pilot (cara memilih di bawah).
- **Keluaran wajib:** status generator terverifikasi (pilot jadi
  atau teks error persis), dry-run tertulis, approval terikat hash
  (definisi di atas), laporan tonggak (format di bawah).
- **Mode fotorealistik:** izin generate video proyek
  `realism_mode: fotorealistik` mensyaratkan **bukti persetujuan
  keyframe pemilik tercatat** sebelum pilot maupun batch: file
  keyframe + sha256 + `approved_by` pemilik + `approved_at` untuk
  klip yang akan digenerate, sesuai `realisme-sinematik` Bagian 3.
  Tanpa bukti itu izin generate **GAGAL** di gerbang ini — dry-run
  menyebut keyframe mana yang belum disetujui, dan yang boleh jalan
  hanya persiapan non-video (brief, sheet, keyframe gambar). Approval
  hash manifest tidak menggantikan persetujuan keyframe; keduanya
  wajib. Text-to-video klip tokoh fotorealistik tidak pernah
  diizinkan gerbang ini.
- **Larangan mutlak:** menjanjikan klip baru/tokoh konsisten
  sebelum pilot LOLOS; mengulang permintaan yang ditolak pada
  pesan yang sama; menyembunyikan fallback sampai pengiriman;
  menjanjikan jam selesai belum terverifikasi; generate dari
  manifest yang belum LOLOS checker atau sudah berubah sesudah
  approval.
- **Gerbang lolos:** pilot LOLOS menurut definisi kanonis, atau
  penolakan dilaporkan + pilihan fallback diajukan ke pemilik dan
  menunggu pilihannya.

## Verifikasi generator sebelum berjanji

- **Memilih pilot:** skor risiko `AGENTS.md` Bagian 3 — dialog
  2 tokoh = 3, entrance = 3, kontak tempur = 3, transformasi = 3,
  state keluar menjadi induk ≥ 3 klip = 2, lokasi baru = 1. Pilot
  = skor tertinggi; seri sama skor, pilih yang paling awal.
  Pilot adegan pertama yang mudah tidak membuktikan arsitektur
  sulit. Untuk serial cerita, rantai klip N→N+1 tidak diparalelkan
  (aturan rantai di `orkestrasi-worker-paralel`).
- **Dry-run tertulis sebelum pilot/batch**, disampaikan ke pemilik:
  N klip (satuan baku 10 dtk; take 30 dtk hanya pilihan eksplisit
  pemilik), plafon retry yang direncanakan per klip (maks 2× per
  scene sebelum eskalasi ke pemilik, `AGENTS.md` Bagian 4 butir 9),
  total panggilan maks N + retry, kuota instruksi ini 6, shot berisiko + staging aman
  penggantinya, dan apakah still pilot berlaku. Approval = pemilik
  menyebut lanjut/setuju sesudah dry-run. Approval master final dan
  otorisasi publish adalah dua gerbang berbeda.
- Sebut rencana klip baru sebagai rencana sampai pilot benar-benar
  jadi dan filenya terverifikasi ada.
- Generator menolak (403/kuota/wilayah/akun): aturan berhenti di
  definisi kanonis berlaku penuh; sampaikan penolakan + dampaknya
  ke pemilik begitu diketahui, sebelum render final, bukan sebagai
  catatan kecil di pesan pengiriman.
- **Fallback:** tawarkan pilihan nyata (plate lama yang diolah,
  menunggu generator pulih, motion graphics pengganti segmen AI)
  beserta konsekuensi tiap pilihan (mis. tokoh tidak konsisten).
  Agent berhenti di pilihan itu dan menunggu pilihan pemilik; jalur
  non-generate boleh jalan. Tanpa jawaban, tidak ada fallback yang
  dipilih sendiri. Fallback bukan hasil generate baru dan wajib
  disebut fallback di laporan pertama, bukan catatan kaki.

## Pilot take panjang 30 detik

Take 30 detik terverifikasi empiris 2026-12-17 (uji 1 tokoh +
pilot dua tokoh dialog-led 6 baris; deviasi terukur sudah jadi
aturan standar Bagian 20.3.3/20.3.5). Pengecualian pilot ulang
HANYA untuk format 2×30 dengan persis: 2 tokoh siluet berbeda,
≤ 6 baris/take, 1 lokasi, genre micro-drama dialog. Satu saja
beda = pilot ulang wajib. `[DIGANTI: frasa "berubah material" dan
"arsitektur baku boleh dijanjikan" tanpa syarat persis.]`

- **Pilot ulang wajib** di luar pengecualian di atas (mis. 3 tokoh,
  > 6 baris/30 dtk, take kontinu harfiah dua tokoh, transformasi
  di dalam take 30, genre lain): pilot = take tersulit proyek itu,
  QC penuh standar Bagian 20.5, vonis menurut definisi pilot LOLOS.
- Retake pilot maks 1 dengan staging disederhanakan, terhitung
  kuota bila sukses. Gagal = speaker-lock/identitas salah pada QC
  frame + transkrip; vonis koordinator dicatat, pemilik diberi
  bukti detiknya. Sesudah retake itu tetap gagal: fallback jujur
  ke 6 klip × 10 detik untuk episode/proyek itu, dilaporkan di
  laporan pertama sesudah kegagalan. Take 30 detik tetap sah untuk
  beat satu tokoh/aksi kontinu.
- Dua episode dalam satu instruksi sah hanya bila total panggilan
  penghasil file ≤ kuota 6 (definisi kanonis) dan arsitekturnya masuk
  pengecualian di atas; cadangan retake minimal 1 per take kunci
  dinyatakan di brief/dry-run.
- Generator menolak pilot: aturan berhenti kanonis berlaku;
  format baru tidak dijanjikan sebelum pilot LOLOS.

## Laporkan tonggak tanpa ditagih

- Laporan dikirim tiap fase selesai DAN bila fase berjalan
  > 30 menit tanpa hasil. Tonggak minimal: sumber selesai
  dipelajari, naskah/narasi terkunci, hasil uji generator, aset
  klip selesai, render pertama selesai, QC berjalan/selesai.
- Format tiap laporan (sama dengan `AGENTS.md` Bagian 7): tahap
  sekarang, selesai terverifikasi beserta angka QC, hambatan nyata
  persisnya (termasuk teks error), kekurangan jujur, berikutnya +
  keputusan yang dibutuhkan pemilik.
- Jangan menjanjikan jam selesai yang belum terverifikasi dan
  jangan mengganti laporan tonggak dengan janji hasil langsung
  dikirim begitu jadi.
- Tulis gerbang ini eksplisit di brief worker/subagent; hambatan
  generator dilaporkan segera, bukan hanya di laporan akhir.

## Bedakan hasil baru dari fallback

- Verifikasi file, durasi, dimensi, dan asal tiap klip sebelum
  melaporkan klip baru selesai; jangan mengandalkan klaim worker.
- Bedakan dengan kata jelas: klip baru digenerate vs plate lama
  diolah ulang vs segmen motion graphics, di laporan progres dan
  pengiriman. Ulangi keterbatasan fallback terang-terangan di
  pesan pengiriman, termasuk bagian yang tokohnya tidak konsisten
  dan apa yang digenerate ulang bila generator pulih.
- Larangan klaim "naik kelas/menyamai referensi/film mahal"
  berlaku ke pemilik/publik sebelum pemilik menilai; laporan
  internal boleh menyebut angka QC tanpa kata setara/mahal.
- Simpan prompt klip yang gagal beserta kunci tokohnya supaya
  generate ulang saat generator pulih tidak mengarang ulang adegan.

## Gerbang janji episode serial/tempur (berlaku bila genre-nya)

Sebelum janji produksi episode serial/tempur diberikan, periksa
dan nyatakan: hook detik 0–2 tertulis, cliffhanger akhir tertulis
(pertanyaan spesifik belum terjawab + potong mendadak di wajah
reaksi; definisi `AGENTS.md` Bagian 3), tiap klip tempur punya
field `hero_counter`/`near_win`/`enemy_cost`/`hero_dignity`
(definisi field di `tempur-sinematik`/`serial-pahlawan`, bukan di
sini), musuh melakukan kekejaman di layar, skala tokoh wide
25–45% tinggi frame terukur, rantai frame berurutan direncanakan,
dialog tanpa memelas kepada musuh dan tanpa "Antre. Satu-satu."
Satu saja kosong = janji ditahan, sebutkan field yang kosong.
Setiap janji cerita baru masuk promise ledger master bible pada
hari yang sama dengan episode pembayarannya. Jadwal episode
berikut hanya dari pemilik; tanpa jadwal paket posting berstatus
DRAF dan tidak diposting — agent tidak mengarang jadwal.

## Tools

Tools repo: `tools/check_prompts.py` (checker manifest),
`tools/qc_video.py`. Connector/layanan luar hanya atas izin pemilik
yang menyebut layanan dan bahannya. `[DIGANTI: blok template
"Available connectors/Alternatives" generik — dihapus.]`

## Catatan sejarah (bukan aturan; aturan di badan utama di atas)

- 2026-12-17 (Ep.2): still pilot disetujui pemilik + checker LOLOS
  sebelum janji; kini definisi pilot LOLOS dan gerbang still
  terpisah di atas. Promise ledger dan jadwal caption kini di
  gerbang episode di atas.
- 2026-12-18 (Ep.5): gerbang tambahan episode kini digeneralisasi
  di gerbang episode serial/tempur di atas, dengan definisi field
  dirujuk ke skill genre.
