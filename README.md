# gasmelon

Paket skill dan tools produksi film untuk agent (versi 1.31.0,
23 skill). **Pintu pertama: `START-HERE.md`** — lalu
`contract/CORE.md`, router genre, skill fase. Agent yang diberi
URL repo ini mulai dari `START-HERE.md`, lalu memasang skill
dengan satu perintah.

## Visi & Misi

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


## Protokol wajib generate (baca sebelum generate apa pun)

Agent yang akan menggenerate gambar/video dari repo ini WAJIB,
sebelum generate pertama:

1. Membaca ulang aturan repo: `START-HERE.md` + `contract/CORE.md`
   utuh, `AGENTS.md`, `contract/dialog-mode.md` (mode dialog),
   `contract/rules.yaml`, skill genre terpilih,
   `still-keyframe-storyboard` (character/scene still,
   storyboard panel, keyframe final), `realisme-sinematik`
   untuk klip fotorealistik, dan
   `standar-produksi-video` bagian relevan — lalu mentaatinya.
   Repo ini punya banyak aturan; kegagalan pilot 2026-12-20
   terjadi karena agent tidak membacanya saat generate
   (`docs/PELAJARAN-2026-12-20-PILOT-TEXT-ONLY.md`).
2. Menyusun prompting dulu: manifest lengkap lolos
   `tools/check_prompts.py`, prompt hanya hasil render
   `tools/compile_prompts.py` dari manifest itu.
3. Menyiapkan semua bahan dulu lewat
   `still-keyframe-storyboard`: character still + scene still
   terkunci, storyboard panel berurutan, `reference_file` +
   sha256 + `human_design` tiap tokoh (termasuk pembanding
   skala), dan keyframe final per klip tokoh yang lolos QC
   mata + uji skala terukur (`keyframe_qc` 8 aspek,
   `approved_by`/`approved_at` tercatat). Keputusan shot
   (ukuran, sudut kamera, lensa, skala berbatas tubuh, audit
   foreground) tertulis sebelum prompt still apa pun.
4. Baru generate, dan hanya image-to-video
   (`generate_mode: image_to_video`) dengan gerakan kamera
   ringan untuk klip tokoh fotorealistik.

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

DILARANG: text-to-video murni untuk klip tokoh fotorealistik;
generate sebelum prompt dan bahan siap; membakar kuota untuk
coba-coba tanpa gate. Checker dan compiler menolak manifest
yang melanggar — penolakan itu bukan hambatan untuk diakali,
melainkan gerbang yang menyelamatkan kuota.

## Install (3 langkah)

```bash
git clone <url-repo-ini>
cd gasmelon
python3 tools/install_skills.py
```

Installer mendeteksi folder skill agent (`.agents/skills`,
`.claude/skills`, `.gemini/antigravity/skills`, atau
`~/workspace/custom-skills`), mencadangkan salinan lama sebagai
`.bak-<timestamp>`, memverifikasi sha256 terhadap
`skills.lock.json`, menjalankan validator + smoke test, dan
rollback otomatis bila gagal. Tujuan eksplisit:
`python3 tools/install_skills.py --target <folder-skill>`.
Pembungkus: `scripts/install.sh`, `scripts/install.ps1`.
Detail: `INSTALL.md`.

## Skill (arsitektur 9 lapis L0–L8, urutan fase)

Registry navigasi: `contract/skills.registry.yaml`;
divalidasi `tools/cek_orkestrasi.py` (DAG tanpa siklus,
ketergantungan tidak naik lapis, fase 0–10 berpemilik).

| Lapis/Fase | Skill | Fungsi |
|---|---|---|
| L0 otak · fase 0 | `contract/attention-war.md` | Attention War: hook, friction, A-F-S-D, distribusi, analytics |
| L0 engine · fase 0,10 | `hotnews` | Berita viral ke alegori film: ledger klaim, skor momentum-risiko, friction etis, koreksi |
| L1 canon · fase 1 | `bible-master` | Master bible + character sheet sebelum naskah/manifest |
| L2 cerita · fase 2 | `narasi-micro-drama` | Mesin cerita dan dialog sebelum prompt |
| L2 cerita · fase 2 | `serial-pahlawan` | Serial bersambung, tokoh terkunci antar-episode |
| L3 sutradara · fase 3 | `sutradara-film` | Progresi lokasi, shot, blocking, intensitas |
| L3 sutradara · fase 3 | `micro-drama-sinematik` | Produksi drama vertikal dialog-led |
| L3 sutradara · fase 3 | `tempur-sinematik` | Koreografi duel dan jarak tempur J0–J4 |
| L3 sutradara · fase 3 | `motion-control-referensi` | Gerak mengikuti driving video |
| L3 sutradara · fase 3 | `tempo-gerak-aksi` | Tempo kecepatan gerakan/aksi terukur dari referensi, peta gerak per klip |
| L3 router · fase 0,3 | `sutradara-lintas-genre` | Router genre: memilih genre pack + skill inti per fase, bukan skill raksasa |
| L3 genre · fase 3 | `folklore-epik` | Folklore skala raksasa: makhluk, lanskap, emosi perlindungan |
| L3 genre · fase 3 | `komedi-laga` | Komedi laga insert lokal, fisika kartun sebab-akibat, punchline |
| L3 genre · fase 3 | `anime-sinematik` | Anime murni & anime-ke-live-action: style bible, cadence, energi |
| L3 genre · fase 3 | `superhero-sinematik` | Orang biasa vs supervillain, power system, destruction ledger |
| L3 realisme · fase 1,3,7 | `realisme-sinematik` | Keyframe foto realistis dulu, gate QC "terlihat AI?", larangan text-to-video klip tokoh |
| L3 still · fase 1,3 | `still-keyframe-storyboard` | Character/scene still, storyboard panel, keyframe final: keputusan shot, skala terukur, audit foreground |
| L4 kompilasi · fase 4 | `kompilator-narasi-prompt` | Manifest sumber kebenaran, checker, renderer |
| L5 gerbang · fase 5–6 | `gerbang-janji-produksi-video` | Pilot, kuota, janji, penolakan generator |
| L5 gerbang · fase 8 | `gerbang-audio-narasi` | Audio dialog/narasi, ducking, loudness |
| L6 operasi · fase 0,7–10 | `standar-produksi-video` | Standar umum produksi, routing jalur, QC |
| L6 operasi · fase 6 | `orkestrasi-worker-paralel` | Worker paralel tanpa memutus rantai serial |
| L6 operasi · fase 8–10 | `finishing-film` | Subtitle berjalan, watermark, kredit, skor, paket posting |
| L7 meta | `reverse-engineering` | Bedah cara kerja, susun skill sendiri |
| L8 distribusi · fase 10 | paket posting (`tools/paket_posting.py`) | Caption A/B, thumbnail CTR, komentar pin, analytics loop |

## Anti-drift

- Angka ambang satu tempat: `contract/rules.yaml`.
- Skema manifest enum tertutup: `contract/manifest.schema.json`
  (dialog hanya J3/J4).
- Versi + sha256 terkunci: `skills.lock.json`; installer menolak
  hash tidak cocok.
- Prompt hanya hasil render manifest lolos
  `tools/check_prompts.py`; checker merah = jangan generate.
- Contoh kepatuhan penuh 4 mode goal di `examples/`
  (`contoh-manifest-folklore-epik.json`, `-komedi-laga`,
  `-anime-laga`, `-superhero`) lolos checker (folklore/
  superhero 1 peringatan keyframe placeholder contoh yang
  disengaja — keyframe contoh bukan persetujuan pemilik);
  contoh ilustratif lama boleh berperingatan (gate belum
  menyala di contoh itu; jangan salin mentah sebagai manifest
  episode baru). CI menjalankan validator + smoke test +
  tes gerbang.
- Laporan agent wajib menyebut versi skill yang dipakai.

## Tools

`tools/` berisi installer, validator, checker/compiler manifest,
QC video/audio, subtitle, watermark, dan tes di `tools/tests/`.
Dependensi opsional QC: `requirements.txt` + ffmpeg/ffprobe
sistem. Installer, validator, dan checker hanya stdlib Python 3.

Lisensi: `LICENSE`. Perubahan: `CHANGELOG.md`.
