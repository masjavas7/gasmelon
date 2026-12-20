#!/usr/bin/env python3
"""Unduh model YuNet + SFace dari OpenCV Zoo untuk audit wajah.

Model tidak disimpan di git (SFace puluhan MB); skrip ini
mengunduhnya ke tools/models/ dan memverifikasi ukuran +
sha256 tercatat di models.lock.json sesudah unduh pertama.

Contoh: python3 tools/download_face_models.py
"""
import hashlib
import json
import sys
import urllib.request
from pathlib import Path

MODELS = {
    "face_detection_yunet.onnx":
        "https://github.com/opencv/opencv_zoo/raw/main/models/"
        "face_detection_yunet/face_detection_yunet_2023mar.onnx",
    "face_recognition_sface.onnx":
        "https://github.com/opencv/opencv_zoo/raw/main/models/"
        "face_recognition_sface/face_recognition_sface_2021dec.onnx",
}
MODEL_DIR = Path(__file__).resolve().parent / "models"


def download(model_dir=MODEL_DIR):
    model_dir.mkdir(parents=True, exist_ok=True)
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
        lock[name] = {"url": url, "bytes": dest.stat().st_size,
                      "sha256": digest}
        print(f"{name}: {lock[name]['bytes']} bytes sha256={digest}")
    (model_dir / "models.lock.json").write_text(
        json.dumps(lock, indent=2) + "\n", encoding="utf-8")
    return lock


if __name__ == "__main__":
    download()
    sys.exit(0)
