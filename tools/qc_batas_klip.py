#!/usr/bin/env python3
"""QC batas antar klip: skor kemiripan frame akhir N vs awal N+1.

Memakai dHash 64-bit (murah, tanpa model berat). Jarak Hamming
kecil = komposisi/warna kasar mirip. Ambang awal dari kalibrasi
sambungan Episode 10 yang dikeluhkan pemilik; sesuaikan sesudah
ada vonis pemilik lebih banyak.

Pakai: python3 tools/qc_batas_klip.py klip1.mp4 klip2.mp4 [...]
Keluar 1 bila ada sambungan gagal.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image


def extract_frame(video: Path, at_end: bool, out: Path) -> None:
    if at_end:
        cmd = ["ffmpeg", "-y", "-v", "error", "-sseof", "-0.2",
               "-i", str(video), "-frames:v", "1", str(out)]
    else:
        cmd = ["ffmpeg", "-y", "-v", "error", "-ss", "0.1",
               "-i", str(video), "-frames:v", "1", str(out)]
    subprocess.run(cmd, check=True)


def dhash(path: Path) -> int:
    img = Image.open(path).convert("L").resize((9, 8))
    px = list(img.getdata())
    bits = 0
    for row in range(8):
        for col in range(8):
            left = px[row * 9 + col]
            right = px[row * 9 + col + 1]
            bits = (bits << 1) | (1 if left > right else 0)
    return bits


def verdict(distance: int) -> str:
    if distance <= 14:
        return "LOLOS"
    if distance <= 24:
        return "PERINGATAN"
    return "GAGAL"


def main(argv: list[str]) -> int:
    clips = [Path(a) for a in argv]
    if len(clips) < 2:
        print("pakai: qc_batas_klip.py klip1.mp4 klip2.mp4 [...]")
        return 2
    failed = 0
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        for i in range(len(clips) - 1):
            end_f = tmp / f"end{i}.jpg"
            start_f = tmp / f"start{i}.jpg"
            extract_frame(clips[i], True, end_f)
            extract_frame(clips[i + 1], False, start_f)
            dist = bin(dhash(end_f) ^ dhash(start_f)).count("1")
            v = verdict(dist)
            if v == "GAGAL":
                failed += 1
            print(f"{clips[i].name} -> {clips[i+1].name}: "
                  f"dHash Hamming {dist}/64 {v}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
