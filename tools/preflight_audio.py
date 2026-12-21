#!/usr/bin/env python3
"""Preflight audio/transkripsi: bukti lingkungan SEBELUM generate.

Wajib dijalankan sebelum kuota generate terbakar untuk proyek yang
mengandalkan bukti dialog (mode dialog native/voiceover terverifikasi
transkrip; lihat ``contract/dialog-mode.md`` dan ``START-HERE.md``).
Ketiadaan ffmpeg/ffprobe, faster-whisper, atau model transkripsi
harus diketahui di sini — bukan sesudah klip terlanjur digenerate
dan status transkrip berubah DILEWATI/UNVERIFIABLE.

Yang diperiksa (tanpa mengunduh apa pun diam-diam):
  - ``ffmpeg`` dan ``ffprobe`` ada di PATH (beserta versinya);
  - ``faster_whisper`` bisa diimpor di python ini;
  - model faster-whisper yang diminta sudah tersedia lokal:
    path direktori model eksplisit, atau cache Hugging Face lokal
    (``HF_HOME``/``HUGGINGFACE_HUB_CACHE``/``~/.cache/huggingface``).
    Model TIDAK dimuat dan TIDAK diunduh oleh tool ini; unduhan
    model adalah langkah eksplisit terpisah atas izin pemilik.

Pakai:
  python3 tools/preflight_audio.py [--model small]
  python3 tools/preflight_audio.py --manifest manifest.json
      (model diambil dari project.environment_profile.transcription
       bila --model tidak diberikan)

Keluaran: JSON di stdout ``{"ok": bool, "checks": {...},
"environment_profile": {...}}`` — blok environment_profile siap
disalin ke manifest. Exit 0 bila semua cek lolos, 1 bila ada yang
gagal. Hanya stdlib.
"""
from __future__ import annotations

import argparse
import importlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

DEFAULT_MODEL = "small"  # sama dengan default tools/qc_video.py


def _check_binary(name: str) -> dict:
    path = shutil.which(name)
    if not path:
        return {"ok": False, "path": None, "version": None,
                "error": f"{name} tidak ditemukan di PATH",
                "remediation": f"pasang ffmpeg (menyediakan {name}) "
                               "lalu ulangi preflight"}
    version = None
    try:
        p = subprocess.run([path, "-version"], capture_output=True,
                           text=True, timeout=15)
        first = (p.stdout or p.stderr).strip().splitlines()
        version = first[0] if first else None
    except (OSError, subprocess.TimeoutExpired) as exc:
        return {"ok": False, "path": path, "version": None,
                "error": f"{name} ada tetapi gagal jalan: {exc}",
                "remediation": "perbaiki instalasi ffmpeg lalu ulangi"}
    return {"ok": True, "path": path, "version": version}


def _check_faster_whisper() -> dict:
    try:
        mod = importlib.import_module("faster_whisper")
    except Exception as exc:  # ImportError maupun dependensi rusak
        return {"ok": False, "version": None,
                "error": f"faster_whisper tidak terimpor: {exc}",
                "remediation": "pasang dependensi repo di python ini "
                               "(pip install -r requirements.txt) "
                               "lalu ulangi preflight"}
    return {"ok": True, "version": getattr(mod, "__version__", None),
            "path": getattr(mod, "__file__", None)}


def _hf_cache_dirs() -> list[Path]:
    dirs = []
    for env in ("HUGGINGFACE_HUB_CACHE", "HF_HOME"):
        val = os.environ.get(env)
        if val:
            p = Path(val).expanduser()
            dirs.append(p if env.endswith("CACHE") else p / "hub")
    dirs.append(Path.home() / ".cache" / "huggingface" / "hub")
    seen, out = set(), []
    for d in dirs:
        if str(d) not in seen:
            seen.add(str(d))
            out.append(d)
    return out


def _model_dir_ok(path: Path) -> bool:
    """Direktori model CTranslate2 sah: ada model.bin + config."""
    return (path / "model.bin").is_file() and (
        (path / "config.json").is_file()
        or (path / "tokenizer.json").is_file()
        or (path / "vocabulary.txt").is_file()
        or (path / "vocabulary.json").is_file())


def _check_model(model: str) -> dict:
    """Model tersedia lokal? Tidak pernah mengunduh/memuat model."""
    explicit = Path(model).expanduser()
    if explicit.is_dir():
        ok = _model_dir_ok(explicit)
        return {"ok": ok, "model": model, "source": "local_path",
                "path": str(explicit),
                **({} if ok else {
                    "error": "direktori model tidak lengkap "
                             "(model.bin/config tidak ditemukan)",
                    "remediation": "tunjuk --model ke direktori model "
                                   "faster-whisper yang lengkap"})}
    # Nama model pendek -> repo cache Hugging Face lokal. faster-whisper
    # memakai Systran/faster-whisper-<nama> untuk nama baku; cocokkan
    # longgar agar varian (distil-*, large-v3-turbo, dst.) ikut terbaca.
    suffixes = (f"faster-whisper-{model}", f"faster-distil-whisper-{model}")
    for hub in _hf_cache_dirs():
        if not hub.is_dir():
            continue
        for entry in sorted(hub.glob("models--*")):
            name = entry.name[len("models--"):].lower()
            if not any(name.endswith(s.lower()) for s in suffixes):
                continue
            snapshots = entry / "snapshots"
            if snapshots.is_dir():
                for snap in sorted(snapshots.iterdir()):
                    if snap.is_dir() and _model_dir_ok(snap):
                        return {"ok": True, "model": model,
                                "source": "hf_cache", "path": str(snap)}
    return {"ok": False, "model": model, "source": None, "path": None,
            "error": f"model faster-whisper {model!r} tidak ditemukan "
                     "di cache lokal; preflight tidak mengunduh diam-diam",
            "remediation": "unduh model sebagai langkah eksplisit "
                           "terpisah atas izin pemilik (mis. muat "
                           "WhisperModel sekali di sesi persiapan), "
                           "atau beri --model PATH direktori model lokal"}


def preflight(model: str = DEFAULT_MODEL) -> dict:
    """Jalankan semua cek; kembalikan laporan JSON-able."""
    checks = {
        "ffmpeg": _check_binary("ffmpeg"),
        "ffprobe": _check_binary("ffprobe"),
        "faster_whisper": _check_faster_whisper(),
        "model": _check_model(model),
    }
    ok = all(c["ok"] for c in checks.values())
    return {
        "ok": ok,
        "checks": checks,
        "environment_profile": {
            "transcription": {
                "engine": "faster-whisper",
                "model": model,
                "preflight_passed": ok,
            },
        },
    }


def _model_from_manifest(path: Path) -> str | None:
    data = json.loads(path.read_text(encoding="utf-8"))
    profile = ((data.get("project") or {}).get("environment_profile")
               or {})
    transcription = profile.get("transcription") or {}
    model = transcription.get("model")
    return str(model) if model else None


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        description="Preflight audio sebelum generate: ffmpeg/ffprobe, "
                    "faster-whisper terimpor, model tersedia lokal "
                    "(tanpa unduh diam-diam). Keluaran JSON; exit 1 "
                    "bila ada cek gagal.")
    ap.add_argument("--model", default=None,
                    help=f"nama model faster-whisper atau path direktori "
                         f"model lokal (default {DEFAULT_MODEL!r}, atau "
                         "dari --manifest)")
    ap.add_argument("--manifest", type=Path, default=None,
                    help="manifest.json; model diambil dari "
                         "project.environment_profile.transcription.model")
    args = ap.parse_args(argv)
    model = args.model
    if model is None and args.manifest is not None:
        try:
            model = _model_from_manifest(args.manifest)
        except (OSError, ValueError) as exc:
            print(json.dumps(
                {"ok": False,
                 "checks": {"manifest": {
                     "ok": False,
                     "error": f"manifest tidak terbaca: {exc}"}}},
                ensure_ascii=False, indent=2))
            return 1
    report = preflight(model or DEFAULT_MODEL)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
