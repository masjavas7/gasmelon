#!/usr/bin/env python3
"""Peta beat dari WAV skor: onset energi -> titik potong.

Implementasi sendiri (stdlib): jendela RMS 50 ms, onset =
lonjakan energi melewati ambang adaptif. Keluaran JSON
{beats:[detik], energy_peak}. Dipakai EDL agar potongan
mengikuti beat musik, bukan durasi klip utuh.
Pakai: python3 tools/beat_map.py SKOR.wav
"""
import argparse
import json
import struct
import wave
from pathlib import Path


def beat_map(path):
    with wave.open(str(path)) as w:
        rate, n, ch, width = (w.getframerate(), w.getnframes(),
                              w.getnchannels(), w.getsampwidth())
        raw = w.readframes(n)
    fmt = {1: "b", 2: "h", 4: "i"}[width]
    samples = struct.unpack(f"<{len(raw)//width}{fmt}", raw)
    if ch > 1:
        samples = samples[::ch]
    win = max(1, int(rate * 0.05))
    rms = []
    for i in range(0, len(samples) - win, win):
        seg = samples[i:i + win]
        rms.append((sum(s * s for s in seg) / win) ** 0.5)
    beats, last = [], -1.0
    for i in range(2, len(rms)):
        local = sum(rms[max(0, i - 10):i]) / max(1, min(i, 10))
        t = i * 0.05
        if rms[i] > local * 1.8 and rms[i] > 500 and t - last >= 0.25:
            beats.append(round(t, 2))
            last = t
    return {"beats": beats, "duration_s": round(len(samples) / rate, 2)}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("wav", type=Path)
    args = ap.parse_args(argv)
    print(json.dumps(beat_map(args.wav), ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
