# Install

Prasyarat: Python 3.10+, git. ffmpeg/ffprobe hanya untuk tools QC.

## Cara baku

```bash
git clone <url-repo-ini>
cd gasmelon
python3 tools/install_skills.py
```

Tanpa `--target`, installer memilih folder skill agent pertama
yang ada: `~/.agents/skills`, `~/.claude/skills`,
`~/.gemini/antigravity/skills`, `~/workspace/custom-skills`;
bila tidak ada, membuat `~/.agents/skills`.

Tujuan eksplisit (disarankan untuk agent non-standar):

```bash
python3 tools/install_skills.py --target /path/ke/folder/skills
```

Windows: `powershell -ExecutionPolicy Bypass -File scripts/install.ps1`
atau jalankan perintah Python yang sama. Linux/macOS:
`bash scripts/install.sh`. Kedua pembungkus hanya memanggil
installer Python yang sama.

## Yang dilakukan installer

1. Verifikasi sha256 tiap `skills/*/SKILL.md` terhadap
   `skills.lock.json`; tidak cocok = berhenti sebelum menyalin.
2. Cadangkan skill lama ke `.<nama>.bak-<timestamp>` di folder
   tujuan (tidak menghapus).
3. Salin 23 skill: `anime-sinematik`, `bible-master`,
   `finishing-film`, `folklore-epik`,
   `gerbang-audio-narasi`, `gerbang-janji-produksi-video`,
   `hotnews`, `komedi-laga`, `kompilator-narasi-prompt`,
   `micro-drama-sinematik`, `motion-control-referensi`,
   `narasi-micro-drama`, `orkestrasi-worker-paralel`,
   `realisme-sinematik`, `reverse-engineering`,
   `serial-pahlawan`,
   `standar-produksi-video`, `still-keyframe-storyboard`,
   `superhero-sinematik`,
   `sutradara-film`, `sutradara-lintas-genre`,
   `tempo-gerak-aksi`, `tempur-sinematik`.
4. Verifikasi hash hasil salin, jalankan
   `tools/validate_skills.py` dan smoke test
   `tools/check_prompts.py examples/onboarding-smoke-test.json`.
5. Gagal di langkah mana pun sesudah penyalinan = rollback ke
   cadangan, laporan error persis, exit bukan nol.
6. Sukses menulis `<target>/.skill-version` (versi, commit,
   jumlah skill, target, waktu).

## Verifikasi manual

```bash
python3 tools/validate_skills.py
python3 tools/check_prompts.py examples/onboarding-smoke-test.json
cat <folder-skill>/.skill-version
```

Update: `git pull` lalu jalankan installer lagi; cadangan lama
tetap tersimpan untuk rollback manual.
