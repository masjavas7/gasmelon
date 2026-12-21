# START HERE — Pintu Masuk Tunggal

Agen apa pun, platform apa pun: mulai di sini. File lain tidak
menggantikan urutan ini.

## Urutan baca wajib

1. File ini (utuh).
2. `contract/CORE.md` (utuh) — aturan kritis yang mengubah keputusan.
3. `skills/sutradara-lintas-genre/SKILL.md` — router genre; tulis blok
   keputusan routing sebelum artefak lain apa pun.
4. Skill fase yang sedang dikerjakan saja (peta muat di CORE §11);
   jangan memuat semua pack/skill "untuk jaga-jaga".
5. `contract/dialog-mode.md` sebelum memutuskan mode dialog;
   `contract/rules.yaml` untuk angka; manifest proyek untuk state.

## Routing ringkas

| Brief | Jalur deterministik |
|---|---|
| Proyek/episode baru, genre apa pun | Router wajib → blok routing → fase 0–10 berurutan |
| Superhero fotorealistik | Router → `superhero-sinematik` + `tempur-sinematik` + `realisme-sinematik` + `still-keyframe-storyboard`; mode dialog dari `contract/dialog-mode.md` (default aman voiceover) |
| Micro-drama vertikal dialog-led | Router → `micro-drama-sinematik` + `narasi-micro-drama`; mode dialog dari `contract/dialog-mode.md`, bukan asumsi native |
| Revisi/QC/finishing proyek berjalan | Baca manifest + ledger dulu; masuk di fase pemilik cacat, jangan ulangi fase yang buktinya masih berlaku |
| Satu klip/iklan pendek | Router tetap wajib; artefak dipangkas menurut tier di blok routing, gerbang CORE tidak dipangkas |

## Bertanya vs jalan

| Situasi | Tindakan |
|---|---|
| Ada default di CORE/dialog-mode/router | Pakai default, catat di manifest, jalan — jangan tanya |
| Angka/aturan bertabrakan antarfile | Pakai nilai lebih ketat sementara, catat konflik, jalan |
| Canon/IP belum jelas, biaya/rute berbayar baru, unggah ke layanan luar | Berhenti, tanya pemilik — hanya tiga ini yang memblokir pertanyaan |
| Pemilik diam pada gerbang ber-default | Default berlaku; diam bukan persetujuan label final |

## Larangan label

- Dilarang menyebut hasil "final"/"rilis"/"siap posting" tanpa bukti
  vonis terikat hash file (CORE §6). Tanpa vonis: label jujur
  (draf/deviasi/forced-pass) + ledger deviasi.
- Dilarang label bersih untuk deliverable berdeviasi.

## Sebelum generate apa pun (preflight)

Manifest `PLAN_VALID` saja belum siap generate; batch menunggu
pilot `READY_TO_GENERATE`, rilis menunggu `READY_TO_RELEASE`.
Manifest lolos checker + prompt hasil render + keyframe disetujui +
profil lingkungan/kuota tertulis + alat bukti audio terbukti ada
(CORE §10). Checker merah atau preflight gagal = generate dilarang.

## State

State hidup di manifest (attempts, `audio_ledger`, `audio_map`,
`deliverables`, `registry_selected`, verdict_event, registry klip,
`outputs`, vonis, exception) — bukan di chat/laporan. Sesi baru
melanjutkan dari manifest; laporan hanya merujuknya.
