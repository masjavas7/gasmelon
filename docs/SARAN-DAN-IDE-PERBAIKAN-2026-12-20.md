# Saran dan Ide Perbaikan gasmelon — 2026-12-20

Dokumen ini menyertai rilis 1.13.0. Jiwa yang dipegang: rumah
produksi film AI yang sangat profesional + Attention War yang
menarik perhatian publik dan memicu viralitas sangat tinggi
secara etis; setiap fase 0–10 step by step, sistematik,
berurutan, ber-gate. Tokoh selalu orisinal atau berlisensi sah.

## 1. Yang sudah diimplementasikan di 1.13.0

- Visi-misi resmi di `README.md` + `AGENTS.md`.
- Model genre primer + sekunder + format (26 genre), legacy
  `genre` dan format objek lama tetap diterima.
- Lima skill baru (20 total): router `sutradara-lintas-genre`,
  pack `folklore-epik`, `komedi-laga`, `anime-sinematik`,
  `superhero-sinematik`.
- Gate P0: `ip_status` + `publish_intent`,
  `not_applicable` beralasan, field Attention War baru
  (`curiosity_gap`, `reward_payoff`, `comment_trigger`,
  `distribution_pack`, `multiplication_plan`,
  `measurement_plan`), `generate_budget` dikunci checker.
- `contract/attention-war.md` diperluas (distribusi,
  multiplication, analytics, etika) sinkron dokumen master.
- Empat contoh manifest kepatuhan penuh tokoh orisinal lolos
  checker nol peringatan: folklore epik, komedi laga, anime
  laga, superhero.

## 2. Temuan riset GitHub (read-only, pola saja)

Metode: pencarian + baca halaman repo/README. Tidak ada clone,
install, menjalankan kode, atau menyalin kode/teks/aset.
Lisensi/bintang hanya dicatat bila terlihat; selain itu
"tidak terverifikasi". Banyak repo 2026 berbintang kecil:
polanya boleh diambil, klaim hasilnya jangan dipercaya tanpa
uji internal. Lisensi kode tidak sama dengan lisensi bobot
model.

| Repo | Lisensi | Pola | Keputusan + alasan |
|---|---|---|---|
| [teen-boop/AiProductionPipeline](https://github.com/teen-boop/AiProductionPipeline) | MIT, 7★ | 12 tahap, mode manual pack per frame, continuity ledger, keyframe chain, validator skill | Adopsi pola mode-manual + ledger + validator; tolak utuh, 90+ skill tumpang tindih L0–L8 |
| [itsmesujan/universal-ai-filmmaker](https://github.com/itsmesujan/universal-ai-filmmaker/blob/HEAD/SKILL.md) | MIT (frontmatter) | SHOT_SPEC provider-neutral, prompt compiler + lint, ID kanon berversi, attempt budget per risiko, provenance | Adopsi pola, paling selaras manifest+checker; tolak satu skill raksasa |
| [tencent-ailab/IP-Adapter](https://github.com/tencent-ailab/ip-adapter) | Apache-2.0, 6.738★ | Image-prompt/FaceID + ControlNet, skala identity | Referensi teknis saja; tolak dependensi inti, terikat ekosistem SD + bobot terpisah |
| [0xzgbot/hermes-media-skill-pack](https://github.com/0xzgbot/hermes-media-skill-pack/blob/HEAD/consistency-quality/character_consistency/SKILL.md) | MIT (frontmatter) | Anti-drift 4 lapis DNA→anchor pack→keyframe→animasi, wardrobe/prop/handedness lock | Adopsi pola; klaim angka tak terverifikasi, graph Hermes ditolak |
| [stimQQ/ai-animation-consistency-benchmark-2027](https://github.com/stimQQ/ai-animation-consistency-benchmark-2027) | MIT, 0★ | Metrik multi-shot, turnaround/expression sheet, taksonomi kegagalan | Adopsi pola evaluasi saja; repo baru + promosi platform, bukan sumber kebenaran |
| [alvdansen/animating-on-twos](https://github.com/alvdansen/animating-on-twos/blob/HEAD/paper.md) | tidak terverifikasi | Cadence ones/twos/threes, hold-snap, spacing sebagai sumbu kualitas | Adopsi konsep cadence eksplisit; tolak dependensi adapter/model |
| [makevoid/claude-make-an-anime](https://github.com/makevoid/claude-make-an-anime) | MIT, 396★ | Routing model per shot-class, voice-first, style bible + sheet, approval estimasi panggilan berbayar, draft→review→final, receipt hash | Adopsi pola; tolak stack dan API spesifiknya |
| [maosika-ai/reshot](https://github.com/maosika-ai/reshot) | Apache-2.0, 150★ | Video referensi → control depth/pose/canny, transfer gerak+kamera bukan aktor | Adopsi pola + kandidat tool opsional; lisensi bobot pose/depth verifikasi terpisah, hak video sumber tetap wajib |
| [Wan-Video/Wan-Animate-2](https://github.com/Wan-Video/Wan-Animate-2) | Apache-2.0, 406★ | Driving video + reference image, identity preservation | Tolak dependensi, GPU sangat berat; adopsi kontrak input saja |
| [JuneYaooo/fixslop](https://github.com/JuneYaooo/fixslop) | badge CC BY-NC-ND 4.0, 62★ | Scan read-only, taksonomi 7 kategori, repair bertingkat, blind review + rollback | Tolak kode/teks (non-komersial/no-derivatives vs tujuan komersial); adopsi pola QC ditulis ulang mandiri |
| [slhck/ffmpeg-normalize](https://github.com/slhck/ffmpeg-normalize) | tidak terverifikasi, 1.553★ | Loudness EBU R128 dua-pass, skip bila di target, before/after | Adopsi pola via ffmpeg sendiri; verifikasi lisensi sebelum memakai paketnya |
| [archplg/skilltest](https://github.com/archplg/skilltest) | MIT, 1★ | Baseline with-vs-no-skill, trigger positif/negatif, snapshot regresi | Adopsi pola eval; tolak dependensi Node yang sangat baru |
| [evalgate/skills](https://github.com/evalgate/skills/blob/HEAD/README.md) | MIT | Eval 4 lapis murah→mahal, fixture hijau bukan bukti perilaku, skipped bukan pass | Adopsi pola; tolak platform-nya, gasmelon mandiri stdlib |
| [AgriciDaniel/claude-youtube](https://github.com/agricidaniel/claude-youtube/blob/HEAD/skills/claude-youtube/references/retention-scripting-guide.md) | tidak terverifikasi | Hook berjenjang, diagnosis bentuk kurva retensi → perbaikan | Adopsi pola diagnosis saja; angka tanpa sumber primer = hipotesis uji data sendiri, hook diskalakan 0–3 dtk |
| [Joseph19820124/gg-framework](https://github.com/joseph19820124/gg-framework/blob/HEAD/packages/gg-editor/src/skills/viral-hook-patterns.md) | tidak terverifikasi | Pola hook wajib contoh bernama + sumber primer + failure mode | Adopsi standar buktinya; tolak isi sebelum lisensi/sumber terverifikasi |

Sintesis: SHOT_SPEC + mode manual pack untuk arsitektur;
anti-drift 4 lapis untuk identitas; cadence + shot-class
untuk anime; control-video untuk koreografi; taksonomi +
blind review untuk QC; baseline no-skill + eval 4 lapis
untuk eval; diagnosis retensi + standar bukti untuk
Attention War.

## 3. Ide skill video lintas genre (penilaian 10 ide pemilik)

Urutan bangun keseluruhan: 1 dan 2 sudah terwujud di
1.13.0; berikutnya 9 (adapter generator) dan 3 (konsistensi)
sebagai fondasi pilot, lalu 7 dan 10 menutup loop perhatian,
kemudian 4/5/6/8 diperdalam dari bukti pilot — bukan dibangun
semua sekaligus tanpa bukti kebutuhan.

### Ide 1 — Skill induk sutradara-lintas-genre sebagai router

- **Keputusan: ADOPSI, sudah terwujud** (`sutradara-lintas-genre`).
  Router tipis memilih pack, bukan skill raksasa yang
  menduplikasi semua genre.
- Masalah: brief lintas genre tanpa routing membuat agent
  memuat skill salah atau semua skill sekaligus.
- Input/output: brief + goal → keputusan routing tertulis
  (genre primer/sekunder/format, pack, skill inti per fase).
- Gate: genre beralasan, `ip_status`, attention brief,
  budget generate, format terkunci.
- Pilot: routing 4 mode goal ke pack masing-masing.
- Prioritas: P0, selesai.

### Ide 2 — Genre pack tipis per genre di atas mesin inti

- **Keputusan: ADOPSI, sudah terwujud** untuk 4 mode goal
  (`folklore-epik`, `komedi-laga`, `anime-sinematik`,
  `superhero-sinematik`); genre lain menyusul per bukti pilot.
- Masalah: aturan genre menumpuk di skill umum dan saling
  bertabrakan; mesin inti (canon, manifest, checker, gate,
  finishing) sebenarnya universal.
- Input/output: naskah + bible → shot list/koreografi khas
  genre dengan gate khususnya.
- Gate: gate khusus pack + gate mesin inti, LOLOS/PERINGATAN/GAGAL.
- Pilot: satu film 27–45 dtk per pack, tokoh orisinal.
- Prioritas: P0 selesai untuk 4 pack; pack berikutnya P1/P2
  (horor, romansa, sci-fi, sejarah) hanya bila ada pilotnya.

### Ide 3 — Skill konsistensi karakter & insert lokal

- **Keputusan: ADOPSI sebagai skill mandiri berikutnya (P1)**;
  sebagian sudah hidup di pack (identity lock komedi-laga,
  model sheet anime, kostum superhero, makhluk folklore).
- Masalah: wajah/kostum insert lokal dan tokoh berulang
  drift antar klip adalah kegagalan paling terlihat.
- Input/output: foto/sheet tokoh → character DNA + anchor
  pack (front/3-4/profile/expression) + wardrobe/prop lock.
- Gate: anchor pack lengkap sebelum generate; drift check
  frame; metode identity dinyatakan (sheet/IP-Adapter/LoRA
  sebagai field, bukan dependensi wajib).
- Pilot: insert lokal bersarung konsisten 4 klip.
- Prioritas: P1, fondasi pilot komedi-laga dan serial.
  Pola riset: anti-drift 4 lapis hermes + kontrak IP-Adapter.

### Ide 4 — Skill koreografi & fisika kartun

- **Keputusan: ADOPSI bertahap (P1)**; inti jarak tempur dan
  sebab-akibat sudah di `tempur-sinematik` + `komedi-laga`,
  skill mandiri hanya bila fisika kartun terbukti butuh
  aturan sendiri di luar dua pack itu.
- Masalah: elastisitas, dampak, dan reaksi tanpa hukum
  tertulis menghasilkan anatomi cacat dan gag tak terbaca.
- Input/output: beat laga → koreografi berangka (jarak,
  hukum elastis, dampak lingkungan, reaksi).
- Gate: sebab-akibat terbaca, anatomi elastis utuh,
  punchline mendarat, keselamatan visual.
- Pilot: tinju raksasa berbalik ke dinding sendiri.
- Prioritas: P1 sesudah pilot komedi-laga pertama.

### Ide 5 — Skill VFX energi & destruction ledger

- **Keputusan: ADOPSI sebagai modul bersama (P1)**; warna
  energi per tokoh + ledger sudah dituntut pack anime dan
  superhero, skill mandiri menyatukan aturannya.
- Masalah: warna energi bertukar, kerusakan lingkungan
  sembuh sendiri antar klip, aura tanpa harga.
- Input/output: power system tertulis → ledger energi +
  kerusakan monoton per klip.
- Gate: satu warna per tokoh selamanya, ledger tidak
  mundur, klimaks dibayar dan menyisakan akibat.
- Pilot: duel energi oranye-putih vs ungu di kawah.
- Prioritas: P1 bersama pilot anime/superhero.

### Ide 6 — Skill skala & makhluk raksasa

- **Keputusan: ADOPSI di dalam pack folklore (selesai),
  skill mandiri DITOLAK untuk sekarang** — kebutuhan skala
  hanya muncul di folklore/kaiju; memisahkannya sekarang
  menambah permukaan tanpa pilot kedua.
- Masalah: skala raksasa berubah antar shot, kaki menembus
  tanah, rasa takjub hilang.
- Input/output: model sheet makhluk + panel skala →
  shot dengan referensi skala manusia/bangunan wajib.
- Gate: skala terbaca, kontinuitas makhluk dan lanskap,
  emosi perlindungan.
- Pilot: raksasa menahan longsor di pematang.
- Prioritas: P0 di pack; tinjau ulang bila genre kaiju/
  fantasi raksasa kedua lahir.

### Ide 7 — Skill hook visual 3 detik + akhir menggantung

- **Keputusan: ADOPSI sebagai modul Attention War (P1)**;
  field-nya sudah ditegakkan checker (`curiosity_gap`,
  `reward_payoff`, `comment_trigger`), skill-nya menulis
  cara merancangnya per genre.
- Masalah: hook berupa teks/caption, bukan gambar; akhir
  menggantung tanpa pembayaran sebagian terasa menipu.
- Input/output: janji penonton → hook visual 0–3 dtk,
  friction dua kutub, akhir membayar sebagian + membuka
  pertanyaan berikutnya.
- Gate: hook terbaca tanpa suara, payoff jujur, etika
  Attention War (tanpa janji/komentar palsu).
- Pilot: 4 hook mode goal diuji stop rate-nya.
- Prioritas: P1, langsung mengikat metrik viralitas.

### Ide 8 — Skill QC frame-per-frame anatomi/fisika

- **Keputusan: ADOPSI (P1)** sebagai penguat fase 7/9;
  pola taksonomi + blind review dari riset QC, ditulis
  ulang mandiri (lisensi sumber menolak adopsi teks).
- Masalah: cacat anatomi/fisika lolos karena QC hanya
  menonton sekilas, bukan memeriksa frame.
- Input/output: klip mentah → temuan berkategori per rentang
  frame + tingkat repair + biaya.
- Gate: scan read-only dulu, blind review agent segar,
  rollback bila repair merusak, skipped bukan pass.
- Pilot: QC pilot komedi-laga (jari/lengan elastis).
- Prioritas: P1 sesudah pilot pertama menghasilkan klip nyata.

### Ide 9 — Skill adapter generator

- **Keputusan: ADOPSI (P1, fondasi)** — Kling/Higgsfield/
  Flow/Veo berbeda kemampuan, batas durasi, dan dialect
  prompt; manifest harus provider-neutral (pola SHOT_SPEC),
  adapter menerjemahkannya per generator.
- Masalah: prompt ditulis untuk satu generator lalu gagal
  atau boros kuota di generator lain; batas durasi/aspek
  diketahui sesudah generate terbakar.
- Input/output: manifest lolos checker → prompt pack per
  generator + estimasi panggilan berbayar untuk approval.
- Gate: kemampuan/batas dinyatakan sebelum generate,
  attempt budget per risiko, provenance (model, prompt hash,
  referensi) tercatat, berhenti pada 403/kuota.
- Pilot: satu manifest anime-laga dirender ke dua generator,
  dibandingkan hasil dan biayanya.
- Prioritas: P1 tertinggi bersama Ide 3.

### Ide 10 — Skill distribusi & multiplication pasca-rilis

- **Keputusan: ADOPSI (P1)**; field `distribution_pack`,
  `multiplication_plan`, `measurement_plan` sudah wajib/
  diperingatkan checker, skill-nya menjalankan loop-nya.
- Masalah: film selesai tetapi kemasan per platform,
  turunan konten, dan diagnosis retensi tidak dirancang,
  sehingga viralitas berhenti di satu unggahan.
- Input/output: film final + attention brief → paket per
  platform, turunan (teaser, klimaks, teori part 2, poster),
  rencana ukur dan diagnosis kurva retensi.
- Gate: pola hook bersumber + failure mode + etika,
  satu variabel eksperimen per rilis, hasil kembali ke bible.
- Pilot: multiplication satu film folklore menjadi 4 turunan.
- Prioritas: P1 menutup loop L8 → L0.

## 4. Ide perbaikan berikutnya

**P1:** skill konsistensi karakter, adapter generator,
hook visual, distribusi/multiplication, QC frame, modul
VFX ledger; field manifest `shot_spec`, `identity_method`,
`cadence`, `control_video` + deklarasi hak sumber;
eval skill baseline with-vs-no-skill versi stdlib.
**P2:** genre pack berikutnya per pilot (horor, romansa,
sci-fi, sejarah, musikal), worksheets/prompts Attention War
jadi template, checker membaca `rules.yaml` langsung
(menghapus hardcode terduplikasi), hash lock otomatis
(generator lockfile), contoh kepatuhan multi-klip dengan
continuity/ensemble gate menyala penuh.

**Risiko:** pack bertambah tanpa pilot menjadi permukaan
mati; angka viral eksternal diperlakukan fakta; lisensi
bobot model/generator berubah; tokoh orisinal tanpa sheet
kuat kalah menarik dari referensi berlisensi — jawabannya
kualitas desain tokoh, bukan meniru IP.

## 5. Pilot film pertama per mode

Urutan sama untuk semua mode: fase 0 attention brief →
1 bible/sheet → 2 naskah → 3 shot list pack → 4 manifest
contoh kepatuhan sebagai titik awal + checker nol
peringatan → 5 pilot klip risiko terbesar → vonis pemilik →
6 generate dalam `generate_budget` → 7 QC frame → 8 audio/
finishing → 9 QC final berangka → 10 paket posting +
multiplication + ukur. Kriteria lolos pilot: identitas
terkunci, gate genre hijau, hook terbaca tanpa suara,
tidak ada cacat anatomi/fisika merah, tokoh orisinal.

1. Folklore: raksasa menahan longsor, risiko skala/kontinuitas.
2. Komedi laga: insert lokal vs rival elastis, risiko wajah/anatomi.
3. Anime laga: duel energi, risiko cadence/warna energi.
4. Superhero: orang biasa vs supervillain, risiko ledger/VFX.

## 6. Menunggu ACC pemilik

- Push rilis ini ke GitHub (sesudah semua hijau).
- Reinstall skill 1.13.0 ke folder skill aktif agent.
- Pilot generate pertama yang membakar kuota/biaya, per mode.
