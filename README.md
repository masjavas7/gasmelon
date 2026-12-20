# gasmelon

Paket skill dan tools produksi untuk agent. Agent yang diberi URL
repo ini membaca `AGENTS.md` lebih dulu, lalu memasang skill
dengan satu perintah.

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

## Skill

| Skill | Fungsi |
|---|---|
| `standar-produksi-video` | Standar umum produksi, routing jalur, QC |
| `narasi-micro-drama` | Mesin cerita dan dialog sebelum prompt |
| `micro-drama-sinematik` | Produksi drama vertikal dialog-led |
| `serial-pahlawan` | Serial bersambung, tokoh terkunci antar-episode |
| `bible-master` | Master bible + character sheet sebelum naskah/manifest |
| `sutradara-film` | Progresi lokasi, shot, blocking, intensitas |
| `tempur-sinematik` | Koreografi duel dan jarak tempur J0–J4 |
| `kompilator-narasi-prompt` | Manifest sumber kebenaran, checker, renderer |
| `gerbang-janji-produksi-video` | Pilot, kuota, janji, penolakan generator |
| `gerbang-audio-narasi` | Audio dialog/narasi, ducking, loudness |
| `motion-control-referensi` | Gerak mengikuti driving video |
| `orkestrasi-worker-paralel` | Worker paralel tanpa memutus rantai serial |
| `reverse-engineering` | Bedah cara kerja, susun skill sendiri |

## Anti-drift

- Angka ambang satu tempat: `contract/rules.yaml`.
- Skema manifest enum tertutup: `contract/manifest.schema.json`
  (dialog hanya J3/J4).
- Versi + sha256 terkunci: `skills.lock.json`; installer menolak
  hash tidak cocok.
- Prompt hanya hasil render manifest lolos
  `tools/check_prompts.py`; checker merah = jangan generate.
- Contoh di `examples/` wajib lolos checker (peringatan checker
  pada contoh ilustratif = gate modern belum menyala di contoh
  itu, bukan contoh kepatuhan penuh; jangan salin mentah sebagai
  manifest episode baru); CI menjalankan
  validator + smoke test + tes gerbang.
- Laporan agent wajib menyebut versi skill yang dipakai.

## Tools

`tools/` berisi installer, validator, checker/compiler manifest,
QC video/audio, subtitle, watermark, dan tes di `tools/tests/`.
Dependensi opsional QC: `requirements.txt` + ffmpeg/ffprobe
sistem. Installer, validator, dan checker hanya stdlib Python 3.

Lisensi: `LICENSE`. Perubahan: `CHANGELOG.md`.
