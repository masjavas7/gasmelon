#!/usr/bin/env python3
"""Unduh model YuNet + SFace dari OpenCV Zoo untuk audit wajah.

Model tidak disimpan di git (SFace puluhan MB); skrip ini
mengunduhnya ke tools/models/ dan memverifikasi ukuran +
sha256 tercatat di models.lock.json sesudah unduh pertama.

Contoh: python3 tools/download_face_models.py
"""
import argparse
import hashlib
import json
import sys
import urllib.request
from pathlib import Path

# URL ter-pin ke commit opencv_zoo tertentu (bukan raw/main yang
# bergerak): isi model tidak berubah diam-diam di bawah kita.
# Perbarui pin ini secara sadar + catat di CHANGELOG.
OPENCV_ZOO_COMMIT = "48b10fa505aeb51fbd127fc60a5c660040e823b7"
_BASE = (f"https://github.com/opencv/opencv_zoo/raw/"
         f"{OPENCV_ZOO_COMMIT}/models/")
MODELS = {
    "face_detection_yunet.onnx":
        _BASE + "face_detection_yunet/face_detection_yunet_2023mar.onnx",
    "face_recognition_sface.onnx":
        _BASE + "face_recognition_sface/"
                "face_recognition_sface_2021dec.onnx",
}
MODEL_DIR = Path(__file__).resolve().parent / "models"


def download(model_dir=MODEL_DIR):
    model_dir.mkdir(parents=True, exist_ok=True)
    lock_path = model_dir / "models.lock.json"
    old_lock = {}
    if lock_path.is_file():
        try:
            old_lock = json.loads(lock_path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            old_lock = {}
    lock = {}
    for name, url in MODELS.items():
        dest = model_dir / name
        if not dest.exists() or dest.stat().st_size < 100_000:
            print(f"unduh {name} ...")
            request = urllib.request.Request(
                url, headers={"User-Agent": "gasmelon"})
            with urllib.request.urlopen(request, timeout=300) as r, \
                    open(dest, "wb") as fh:
                while chunk := r.read(1 << 20):
                    fh.write(chunk)
        digest = hashlib.sha256(dest.read_bytes()).hexdigest()
        expected = (old_lock.get(name) or {}).get("sha256")
        if expected and expected != digest:
            raise SystemExit(
                f"{name}: sha256 tidak cocok models.lock.json lama "
                f"({digest} != {expected}); berhenti, lock tidak "
                "ditimpa. Periksa sumber model sebelum lanjut.")
        lock[name] = {"url": url, "bytes": dest.stat().st_size,
                      "sha256": digest}
        print(f"{name}: {lock[name]['bytes']} bytes sha256={digest}")
    (model_dir / "models.lock.json").write_text(
        json.dumps(lock, indent=2) + "\n", encoding="utf-8")
    return lock


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--model-dir", default=str(MODEL_DIR),
                    help="folder tujuan model (default tools/models)")
    args = ap.parse_args(argv)
    download(Path(args.model_dir).expanduser())
    return 0


if __name__ == "__main__":
    sys.exit(main())
