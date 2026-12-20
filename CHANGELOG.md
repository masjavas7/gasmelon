# Changelog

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
