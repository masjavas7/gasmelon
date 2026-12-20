# Changelog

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
