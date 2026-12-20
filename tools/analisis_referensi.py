#!/usr/bin/env python3
"""Analisis referensi terukur baku — bedah video contoh sebelum produksi.

Menghasilkan profil gaya tertulis (JSON + Markdown) dari satu file video:
probe dasar, peta cut (PySceneDetect), contact sheet 1 fps (ffmpeg tile),
palet warna dominan (sampling frame + kuantisasi PIL), dan arsitektur suara
(loudness pyloudnorm + kata/menit & jeda antar-kata via faster-whisper).

Contoh:
    ~/workspace/tools/venv/bin/python ~/workspace/tools/analisis_referensi.py \
        video-referensi.mp4 --keywords "Bu Ratmi, Pak Sukri, sawah" \
        --out ~/workspace/tools/analisis-contoh

Catatan: hanya untuk bahan yang kita miliki / berhak kita analisis.
Tidak ada unggahan ke layanan luar; semua proses lokal.
"""
from __future__ import annotations

import argparse
import json
import math
import shutil
import statistics
import subprocess
import sys
import tempfile
import wave
from pathlib import Path


def run(cmd: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True)


def fmt_ts(sec: float) -> str:
    m, s = divmod(sec, 60)
    return f"{int(m):02d}:{s:05.2f}"


# ---------------------------------------------------------------- probe
def probe(path: Path) -> dict:
    out = run([
        "ffprobe", "-v", "error", "-show_entries",
        "format=duration,size:stream=codec_type,codec_name,width,height,r_frame_rate",
        "-of", "json", str(path),
    ])
    data = json.loads(out.stdout or "{}")
    fmt = data.get("format", {})
    streams = data.get("streams", [])
    video = next((s for s in streams if s.get("codec_type") == "video"), {})
    audio = next((s for s in streams if s.get("codec_type") == "audio"), None)
    fps = None
    if video.get("r_frame_rate") and "/" in video["r_frame_rate"]:
        num, den = video["r_frame_rate"].split("/")
        fps = round(int(num) / int(den), 3) if int(den) else None
    return {
        "file": str(path),
        "durasi_detik": round(float(fmt.get("duration", 0)), 3),
        "ukuran_mb": round(int(fmt.get("size", 0)) / 1e6, 2),
        "lebar": video.get("width"),
        "tinggi": video.get("height"),
        "fps": fps,
        "codec_video": video.get("codec_name"),
        "ada_audio": audio is not None,
        "codec_audio": audio.get("codec_name") if audio else None,
    }


# ---------------------------------------------------------------- cuts
def peta_cut(path: Path, durasi: float, threshold: float) -> dict:
    from scenedetect import ContentDetector, detect

    scenes = detect(str(path), ContentDetector(threshold=threshold))
    daftar = [
        {"mulai": round(s.seconds, 3), "selesai": round(e.seconds, 3),
         "durasi": round(e.seconds - s.seconds, 3)}
        for s, e in scenes
    ]
    if not daftar:  # video tanpa cut terdeteksi = satu shot
        daftar = [{"mulai": 0.0, "selesai": durasi, "durasi": durasi}]
    dur_shot = [d["durasi"] for d in daftar]
    jumlah_cut = max(len(daftar) - 1, 0)
    return {
        "threshold": threshold,
        "jumlah_scene": len(daftar),
        "jumlah_cut": jumlah_cut,
        "cuts_per_menit": round(jumlah_cut / (durasi / 60), 2) if durasi else None,
        "shot_rata_rata_detik": round(statistics.mean(dur_shot), 3),
        "shot_median_detik": round(statistics.median(dur_shot), 3),
        "shot_min_detik": round(min(dur_shot), 3),
        "shot_maks_detik": round(max(dur_shot), 3),
        "timestamp_cut": [d["mulai"] for d in daftar[1:]],
        "scenes": daftar,
    }


# ---------------------------------------------------------------- contact sheet
def contact_sheet(path: Path, durasi: float, out_dir: Path) -> dict:
    n = max(int(durasi), 1)
    fps = 1.0
    if n > 240:  # jaga ukuran sheet tetap terbaca
        fps = 240 / durasi
        n = 240
    cols = 10
    rows = math.ceil(n / cols)
    target = out_dir / "contact-sheet.jpg"
    vf = (f"fps={fps:.4f},scale=120:-1,"
          f"tile={cols}x{rows}:padding=2:margin=2")
    res = run(["ffmpeg", "-y", "-v", "error", "-i", str(path),
               "-vf", vf, "-frames:v", "1", "-q:v", "4", str(target)])
    if res.returncode != 0 or not target.exists():
        raise RuntimeError(f"ffmpeg contact sheet gagal: {res.stderr.strip()[:300]}")
    return {"file": str(target), "fps_sampling": round(fps, 4),
            "grid": f"{cols}x{rows}", "lebar_tile_px": 120}


# ---------------------------------------------------------------- palet
def palet_warna(path: Path, tmp: Path, jumlah: int = 8) -> dict:
    import numpy as np
    from PIL import Image

    pola = tmp / "frame-%04d.png"
    res = run(["ffmpeg", "-y", "-v", "error", "-i", str(path),
               "-vf", "fps=1/2,scale=80:-1", str(pola)])
    frames = sorted(tmp.glob("frame-*.png"))
    if res.returncode != 0 or not frames:
        raise RuntimeError(f"sampling frame gagal: {res.stderr.strip()[:300]}")
    piksel = np.vstack([
        np.asarray(Image.open(f).convert("RGB")).reshape(-1, 3) for f in frames
    ])
    img = Image.fromarray(piksel.reshape(1, -1, 3).astype("uint8"))
    q = img.quantize(colors=jumlah, method=Image.Quantize.MEDIANCUT)
    pal = q.getpalette()[: jumlah * 3]
    counts = np.bincount(np.asarray(q).ravel(), minlength=jumlah)
    total = counts.sum()
    warna = []
    for i in np.argsort(-counts):
        r, g, b = pal[i * 3:(i + 1) * 3]
        warna.append({
            "hex": f"#{r:02X}{g:02X}{b:02X}",
            "rgb": [int(r), int(g), int(b)],
            "proporsi_persen": round(float(counts[i]) / total * 100, 2),
        })
    return {"frame_disampling": len(frames), "interval_detik": 2,
            "warna_dominan": warna}


# ---------------------------------------------------------------- audio
def decode_wav(path: Path, tmp: Path, nama: str, rate: int, channels: int) -> Path:
    target = tmp / nama
    res = run(["ffmpeg", "-y", "-v", "error", "-i", str(path), "-vn",
               "-ac", str(channels), "-ar", str(rate),
               "-c:a", "pcm_s16le", str(target)])
    if res.returncode != 0 or not target.exists():
        raise RuntimeError(f"decode audio gagal: {res.stderr.strip()[:300]}")
    return target


def loudness(wav_path: Path) -> dict:
    import numpy as np
    import pyloudnorm as pyln

    with wave.open(str(wav_path), "rb") as w:
        rate, ch, n = w.getframerate(), w.getnchannels(), w.getnframes()
        raw = w.readframes(n)
    data = np.frombuffer(raw, dtype=np.int16).astype(np.float64) / 32768.0
    if ch > 1:
        data = data.reshape(-1, ch)
    meter = pyln.Meter(rate)
    lufs = meter.integrated_loudness(data)
    peak_db = 20 * np.log10(np.max(np.abs(data)) + 1e-12)
    return {"loudness_lufs": round(float(lufs), 2),
            "peak_dbfs": round(float(peak_db), 2),
            "sample_rate": rate, "channels": ch}


def transkrip(wav16k: Path, keywords: str, language: str,
              model_name: str) -> dict:
    from faster_whisper import WhisperModel

    model = WhisperModel(model_name, device="cpu", compute_type="int8")
    segments, info = model.transcribe(
        str(wav16k), language=language or None,
        initial_prompt=keywords or None, word_timestamps=True,
        vad_filter=False,
    )
    kata, teks_segmen = [], []
    for seg in segments:
        teks_segmen.append(seg.text.strip())
        for w in seg.words or []:
            kata.append({"kata": w.word.strip(),
                         "mulai": round(w.start, 3),
                         "selesai": round(w.end, 3)})
    return {"bahasa_terdeteksi": info.language, "kata": kata,
            "transkrip": " ".join(teks_segmen).strip()}


def arsitektur_suara(kata: list[dict], durasi: float) -> dict:
    if not kata:
        return {"jumlah_kata": 0,
                "perkiraan": "tanpa ucapan terdeteksi (musik/SFX saja, "
                             "atau ucapan terlalu pelan untuk ASR)"}
    jeda = [round(b["mulai"] - a["selesai"], 3)
            for a, b in zip(kata, kata[1:])]
    jeda_positif = [j for j in jeda if j > 0]
    rentang_bicara = kata[-1]["selesai"] - kata[0]["mulai"]
    hasil = {
        "jumlah_kata": len(kata),
        "kata_per_menit_total": round(len(kata) / (durasi / 60), 1) if durasi else None,
        "kata_per_menit_saat_bicara": round(len(kata) / (rentang_bicara / 60), 1)
        if rentang_bicara > 0 else None,
        "bicara_mulai_detik": kata[0]["mulai"],
        "bicara_selesai_detik": kata[-1]["selesai"],
        "jeda_terpanjang_detik": max(jeda) if jeda else 0.0,
        "jeda_median_detik": round(statistics.median(jeda_positif), 3)
        if jeda_positif else 0.0,
        "jeda_di_atas_0_4_detik": sum(1 for j in jeda if j > 0.4),
        "jeda_di_atas_1_detik": sum(1 for j in jeda if j > 1.0),
        "jeda_di_atas_2_detik": sum(1 for j in jeda if j > 2.0),
    }
    # Heuristik kasar dari distribusi jeda antar-kata.
    if hasil["jeda_di_atas_1_detik"] == 0 and hasil["jeda_terpanjang_detik"] <= 1.0:
        hasil["perkiraan"] = ("narasi kontinu — ucapan nyaris tanpa jeda "
                              "panjang; ruang kosong minim")
    elif hasil["jeda_di_atas_2_detik"] >= 3 or (
            hasil["jeda_di_atas_1_detik"] >= 5
            and hasil["jeda_median_detik"] > 0.15):
        hasil["perkiraan"] = ("dialog berjeda / bergantian — banyak jeda "
                              ">1–2 dtk antar-ucapan (giliran bicara, reaksi, "
                              "atau musik mengisi)")
    else:
        hasil["perkiraan"] = ("campuran narasi-dialog — jeda sedang sesekali, "
                              "umumnya pergantian narasi ke dialog per scene")
    return hasil


# ---------------------------------------------------------------- laporan
def tulis_md(profil: dict, out_dir: Path) -> Path:
    p, cut = profil["probe"], profil.get("peta_cut", {})
    pal, aud = profil.get("palet", {}), profil.get("audio", {})
    suara = aud.get("arsitektur_suara", {})
    baris = [
        f"# Profil Gaya — {Path(p['file']).name}",
        "",
        "## Probe dasar",
        f"- Durasi {p['durasi_detik']} dtk · {p['lebar']}×{p['tinggi']} · "
        f"{p['fps']} fps · codec {p['codec_video']} · audio: "
        f"{p['codec_audio'] or 'tidak ada'}",
        "",
        "## Ritme cut",
    ]
    if cut:
        baris += [
            f"- {cut['jumlah_scene']} scene / {cut['jumlah_cut']} cut = "
            f"**{cut['cuts_per_menit']} cuts/menit** (threshold {cut['threshold']})",
            f"- Durasi shot: rata-rata {cut['shot_rata_rata_detik']} dtk · "
            f"median {cut['shot_median_detik']} · min {cut['shot_min_detik']} · "
            f"maks {cut['shot_maks_detik']}",
            "- Timestamp cut: " + (", ".join(fmt_ts(t) for t in cut["timestamp_cut"])
                                   or "—"),
        ]
    if profil.get("contact_sheet"):
        cs = profil["contact_sheet"]
        baris += ["", f"Contact sheet: `{Path(cs['file']).name}` "
                      f"({cs['fps_sampling']} fps, grid {cs['grid']})"]
    if pal:
        baris += ["", "## Palet warna dominan",
                  f"Sampling {pal['frame_disampling']} frame tiap "
                  f"{pal['interval_detik']} dtk:"]
        baris += [f"- `{w['hex']}` — {w['proporsi_persen']}%"
                  for w in pal["warna_dominan"]]
    baris += ["", "## Arsitektur suara"]
    if aud.get("loudness"):
        lo = aud["loudness"]
        baris.append(f"- Loudness {lo['loudness_lufs']} LUFS · "
                     f"peak {lo['peak_dbfs']} dBFS")
    if suara:
        if suara.get("jumlah_kata"):
            baris += [
                f"- {suara['jumlah_kata']} kata · "
                f"**{suara['kata_per_menit_total']} kata/menit** total "
                f"({suara['kata_per_menit_saat_bicara']} saat bicara)",
                f"- Jeda antar-kata: terpanjang {suara['jeda_terpanjang_detik']} dtk · "
                f"median {suara['jeda_median_detik']} dtk · "
                f">0,4 dtk: {suara['jeda_di_atas_0_4_detik']}× · "
                f">1 dtk: {suara['jeda_di_atas_1_detik']}× · "
                f">2 dtk: {suara['jeda_di_atas_2_detik']}×",
            ]
        baris.append(f"- Perkiraan: **{suara['perkiraan']}**")
    if aud.get("transkrip"):
        baris += ["", "## Transkrip (ASR, cek manual untuk nama/istilah)",
                  "", aud["transkrip"]]
    if profil.get("error"):
        baris += ["", "## Tahap yang gagal", ""]
        baris += [f"- {k}: {v}" for k, v in profil["error"].items()]
    baris.append("")
    target = out_dir / "profil-gaya.md"
    target.write_text("\n".join(baris), encoding="utf-8")
    return target


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("video", help="file video referensi")
    ap.add_argument("--keywords", default="",
                    help="initial_prompt whisper: nama tokoh/istilah khas")
    ap.add_argument("--out", default=None,
                    help="folder keluaran (default: ./analisis-<nama-file>)")
    ap.add_argument("--threshold", type=float, default=27.0,
                    help="threshold ContentDetector scenedetect (default 27)")
    ap.add_argument("--language", default="id",
                    help="kode bahasa whisper (default id; kosong = auto)")
    ap.add_argument("--model", default="small",
                    help="model faster-whisper (default small, int8 CPU)")
    ap.add_argument("--skip-whisper", action="store_true",
                    help="lewati transkripsi (hanya visual + loudness)")
    args = ap.parse_args()

    video = Path(args.video).expanduser().resolve()
    if not video.is_file():
        print(f"File tidak ditemukan: {video}", file=sys.stderr)
        return 2
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        print("ffmpeg/ffprobe tidak ditemukan di PATH", file=sys.stderr)
        return 2
    out_dir = (Path(args.out).expanduser().resolve() if args.out
               else Path.cwd() / f"analisis-{video.stem}")
    out_dir.mkdir(parents=True, exist_ok=True)

    profil: dict = {"probe": probe(video), "error": {}}
    durasi = profil["probe"]["durasi_detik"]
    print(f"[1/5] Probe: {durasi} dtk, "
          f"{profil['probe']['lebar']}x{profil['probe']['tinggi']}, "
          f"{profil['probe']['fps']} fps")

    def tahap(nama, fn):
        try:
            profil[nama] = fn()
        except Exception as exc:  # satu tahap gagal != semua gagal
            profil["error"][nama] = str(exc)
            print(f"  ! {nama} gagal: {exc}", file=sys.stderr)

    print("[2/5] Peta cut (scenedetect)…")
    tahap("peta_cut", lambda: peta_cut(video, durasi, args.threshold))
    print("[3/5] Contact sheet 1 fps…")
    tahap("contact_sheet", lambda: contact_sheet(video, durasi, out_dir))

    with tempfile.TemporaryDirectory(prefix="analisis-ref-") as tmp_s:
        tmp = Path(tmp_s)
        print("[4/5] Palet warna dominan…")
        tahap("palet", lambda: palet_warna(video, tmp))
        print("[5/5] Audio (loudness + whisper)…")
        audio: dict = {}
        if profil["probe"]["ada_audio"]:
            try:
                wav48 = decode_wav(video, tmp, "audio48k.wav", 48000, 2)
                audio["loudness"] = loudness(wav48)
            except Exception as exc:
                profil["error"]["loudness"] = str(exc)
            if not args.skip_whisper:
                try:
                    wav16 = decode_wav(video, tmp, "audio16k.wav", 16000, 1)
                    tr = transkrip(wav16, args.keywords, args.language,
                                   args.model)
                    audio["bahasa_terdeteksi"] = tr["bahasa_terdeteksi"]
                    audio["transkrip"] = tr["transkrip"]
                    audio["kata"] = tr["kata"]
                    audio["arsitektur_suara"] = arsitektur_suara(tr["kata"], durasi)
                except Exception as exc:
                    profil["error"]["whisper"] = str(exc)
                    print(f"  ! whisper gagal: {exc}", file=sys.stderr)
        else:
            profil["error"]["audio"] = "video tidak punya stream audio"
        profil["audio"] = audio

    if not profil["error"]:
        del profil["error"]
    json_path = out_dir / "profil-gaya.json"
    json_path.write_text(json.dumps(profil, ensure_ascii=False, indent=2),
                         encoding="utf-8")
    md_path = tulis_md(profil, out_dir)
    print(f"Selesai: {md_path}\n         {json_path}")
    if profil.get("peta_cut"):
        print(f"  cuts/menit: {profil['peta_cut']['cuts_per_menit']}")
    suara = profil.get("audio", {}).get("arsitektur_suara", {})
    if suara.get("kata_per_menit_total"):
        print(f"  kata/menit: {suara['kata_per_menit_total']} — {suara['perkiraan']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
