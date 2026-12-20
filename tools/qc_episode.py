#!/usr/bin/env python3
"""QC episode serial satu pintu: laporan JSON + ringkasan manusia.

Per file (klip 10 detik atau film utuh) mengukur:
  - durasi, resolusi, codec (ffprobe);
  - motion index (tools/motion_index.py: beda-frame 12 fps 160x90
    grayscale, skala 0-255) total dan per segmen 10 detik;
  - loudness terintegrasi + true peak (filter loudnorm ffmpeg,
    satu pass pengukuran) dan mean/max volume (volumedetect);
  - jumlah cut kasar (scene detect ffmpeg, ambang 0,2) dan
    cuts/menit + rata-rata durasi shot.

Ambang serial PAHLAWAN:
  - motion klip keroyokan >= 18, klip tempur biasa >= 15
    (pilih dengan --jenis; klip emosi/penutup pakai --jenis lain
    agar tidak divonis gagal palsu);
  - audio lewat tools/audio_gate.py: mode --final ketat (loudness
    -16..-12 LUFS dan true peak <= -1 dBTP, di luar = GAGAL),
    mode --klip-mentah (default, perilaku lama) memberi PERINGATAN
    pada pita dekat ambang karena masih diperbaiki saat ingest;
  - --expect-duration/--expect-res/--expect-fps memeriksa probe
    terhadap ekspektasi brief.

Hanya stdlib + ffmpeg/ffprobe. Exit 1 bila ada gerbang GAGAL,
0 bila lulus (peringatan boleh), 2 bila argumen/file tidak valid.

Contoh:
  python3 tools/qc_episode.py film.mp4
  python3 tools/qc_episode.py klip2.mp4 --jenis keroyokan
  python3 tools/qc_episode.py batch1/*.mp4 --jenis tempur --json qc.json
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import audio_gate  # noqa: E402
from motion_index import AMBANG_KEROYOKAN, AMBANG_TEMPUR, measure  # noqa: E402

LULOS, PERINGATAN, GAGAL = "LULOS", "PERINGATAN", "GAGAL"
MOTION_MIN = {"keroyokan": AMBANG_KEROYOKAN, "tempur": AMBANG_TEMPUR, "lain": None}


def run(cmd: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True)


def probe(path: Path) -> dict:
    p = run(["ffprobe", "-v", "error", "-show_entries",
             "stream=codec_type,codec_name,width,height,avg_frame_rate",
             "-show_entries", "format=duration,size", "-of", "json", str(path)])
    if p.returncode != 0:
        raise SystemExit(f"ffprobe gagal untuk {path}: {p.stderr.strip()}")
    data = json.loads(p.stdout)
    v = next((s for s in data["streams"] if s["codec_type"] == "video"), None)
    a = next((s for s in data["streams"] if s["codec_type"] == "audio"), None)
    fps = None
    if v:
        num, den = (v.get("avg_frame_rate") or "0/1").split("/")
        fps = round(float(num) / float(den), 3) if float(den) else None
    return {"duration_s": round(float(data["format"]["duration"]), 3),
            "size_mb": round(int(data["format"].get("size", 0)) / 1e6, 2),
            "video": ({"codec": v["codec_name"], "width": v["width"],
                       "height": v["height"], "fps": fps} if v else None),
            "audio_codec": a["codec_name"] if a else None}


def loudness(path: Path) -> dict:
    """Loudness terintegrasi + true peak dari loudnorm; mean/max dari volumedetect."""
    err = run(["ffmpeg", "-hide_banner", "-nostdin", "-i", str(path), "-vn",
               "-af", "loudnorm=print_format=json", "-f", "null", "-"]).stderr
    m = re.search(r'\{\s*"input_i".*?\}', err, re.S)
    ln = json.loads(m.group(0)) if m else {}
    err2 = run(["ffmpeg", "-hide_banner", "-nostdin", "-i", str(path), "-vn",
                "-af", "volumedetect", "-f", "null", "-"]).stderr
    mean = re.search(r"mean_volume:\s*(-?inf|-?[\d.]+) dB", err2)
    peak = re.search(r"max_volume:\s*(-?inf|-?[\d.]+) dB", err2)

    def f(x):
        v = float(x) if x is not None else None
        return v if v is not None and v == v and abs(v) != float("inf") else None

    return {"integrated_lufs": f(ln.get("input_i")),
            "true_peak_dbtp": f(ln.get("input_tp")),
            "lra_lu": f(ln.get("input_lra")),
            "mean_volume_db": f(mean.group(1)) if mean else None,
            "max_volume_db": f(peak.group(1)) if peak else None}


def cuts(path: Path, dur: float, threshold: float = 0.2) -> dict:
    """Cut kasar via select scene ffmpeg.

    Ambang 0,2 dikalibrasi pada film Ep.1 versi transisi smooth:
    29 cut terdeteksi (14,6/menit); ambang 0,4 hanya menangkap 1
    karena xfade menghaluskan skor scene. Angka ini kasar untuk
    membandingkan tempo antar-episode, bukan hitungan shot pasti.
    """
    err = run(["ffmpeg", "-hide_banner", "-nostdin", "-i", str(path), "-an",
               "-vf", f"select='gt(scene,{threshold})',metadata=print:key=lavfi.scene_score",
               "-f", "null", "-"]).stderr
    times = [float(t) for t in re.findall(r"pts_time:([\d.]+)", err)]
    n = len(times)
    return {"threshold": threshold, "cut_count": n, "cut_times_s": times,
            "cuts_per_minute": round(n / dur * 60, 2) if dur else None,
            "avg_shot_s": round(dur / (n + 1), 2) if dur else None}


def gates(motion_mean, jenis: str, loud: dict,
          mode: str = "klip-mentah") -> list[dict]:
    out = []
    minimum = MOTION_MIN[jenis]
    if minimum is None:
        out.append({"gerbang": "motion", "status": LULOS,
                    "terukur": motion_mean, "ambang": "tanpa ambang (jenis lain)"})
    else:
        out.append({"gerbang": "motion",
                    "status": LULOS if (motion_mean or 0) >= minimum else GAGAL,
                    "terukur": motion_mean, "ambang": f">= {minimum:g} ({jenis})"})
    out.extend(audio_gate.gate_audio(loud["integrated_lufs"],
                                     loud["true_peak_dbtp"], mode=mode))
    return out


def expect_gates(info: dict, args) -> list[dict]:
    out = []
    if args.expect_duration is not None:
        diff = abs(info["duration_s"] - args.expect_duration)
        out.append({"gerbang": "durasi",
                    "status": LULOS if diff <= args.duration_tol else GAGAL,
                    "terukur": info["duration_s"],
                    "ambang": f"{args.expect_duration:g} dtk "
                              f"±{args.duration_tol:g}"})
    if args.expect_res:
        m = re.match(r"(\d+)[x×](\d+)$", args.expect_res.strip())
        if not m:
            raise SystemExit("--expect-res harus format 720x900")
        ew, eh = int(m.group(1)), int(m.group(2))
        v = info["video"] or {}
        ok = (v.get("width"), v.get("height")) == (ew, eh)
        out.append({"gerbang": "resolusi",
                    "status": LULOS if ok else GAGAL,
                    "terukur": f"{v.get('width')}x{v.get('height')}",
                    "ambang": f"{ew}x{eh}"})
    if args.expect_fps is not None:
        fps = (info["video"] or {}).get("fps")
        ok = fps is not None and abs(fps - args.expect_fps) <= 0.5
        out.append({"gerbang": "fps",
                    "status": LULOS if ok else PERINGATAN,
                    "terukur": fps, "ambang": f"{args.expect_fps:g} fps"})
    return out


def qc_file(path: Path, jenis: str, args=None) -> dict:
    info = probe(path)
    motion = measure(path, segment=10.0)
    loud = loudness(path) if info["audio_codec"] else {
        "integrated_lufs": None, "true_peak_dbtp": None, "lra_lu": None,
        "mean_volume_db": None, "max_volume_db": None}
    mode = getattr(args, "audio_mode", "klip-mentah")
    g = gates(motion["overall"]["mean"], jenis, loud, mode=mode)
    if args is not None:
        g.extend(expect_gates(info, args))
    overall = GAGAL if any(x["status"] == GAGAL for x in g) else \
        "LULOS DENGAN PERINGATAN" if any(x["status"] == PERINGATAN for x in g) else LULOS
    return {"file": str(path), "jenis": jenis, "audio_mode": mode,
            "overall": overall,
            "probe": info, "motion": motion, "loudness": loud,
            "cuts": cuts(path, info["duration_s"]), "gates": g}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        description="QC episode serial: motion, loudness, true peak, cuts.",
        epilog="Ambang: motion keroyokan >=18 / tempur >=15, loudness -14 LUFS, "
               "true peak <=-1 dBTP.")
    ap.add_argument("video", nargs="+", type=Path)
    ap.add_argument("--jenis", choices=sorted(MOTION_MIN), default="lain",
                    help="jenis klip untuk ambang motion (default lain = tanpa ambang)")
    ap.add_argument("--final", dest="audio_mode", action="store_const",
                    const="final", default="klip-mentah",
                    help="gerbang audio ketat final: LUFS -16..-12 dan "
                         "TP <=-1 dBTP, di luar = GAGAL")
    ap.add_argument("--klip-mentah", dest="audio_mode",
                    action="store_const", const="klip-mentah",
                    help="gerbang audio klip mentah (default): pita dekat "
                         "ambang = PERINGATAN tercatat")
    ap.add_argument("--expect-duration", type=float, default=None)
    ap.add_argument("--duration-tol", type=float, default=0.5,
                    help="toleransi --expect-duration dalam detik")
    ap.add_argument("--expect-res", default=None, help="mis. 720x900")
    ap.add_argument("--expect-fps", type=float, default=None)
    ap.add_argument("--json", type=Path, default=None,
                    help="tulis laporan JSON ke file ini (selain ringkasan stdout)")
    args = ap.parse_args(argv)

    results = []
    for path in args.video:
        if not path.is_file():
            print(f"File tidak ditemukan: {path}", file=sys.stderr)
            return 2
        r = qc_file(path, args.jenis, args)
        results.append(r)
        o, loud, c = r["motion"]["overall"], r["loudness"], r["cuts"]
        print(f"{path.name}: {r['overall']} | durasi {r['probe']['duration_s']:.2f} dtk | "
              f"motion {o['mean']} (median {o['median']}) | "
              f"loudness {loud['integrated_lufs']} LUFS | "
              f"true peak {loud['true_peak_dbtp']} dBTP | "
              f"mean vol {loud['mean_volume_db']} dB | "
              f"cuts {c['cut_count']} ({c['cuts_per_minute']}/menit, "
              f"shot rata-rata {c['avg_shot_s']} dtk)")
        for s in r["motion"]["segments"]:
            print(f"  motion {s['start_s']:6.1f}-{s['end_s']:6.1f} dtk: {s['mean']}")
        for g in r["gates"]:
            print(f"  [{g['status']}] {g['gerbang']}: {g['terukur']} (ambang {g['ambang']})")
    if args.json:
        args.json.write_text(json.dumps(results, indent=2, ensure_ascii=False),
                             encoding="utf-8")
        print(f"Laporan JSON: {args.json}")
    return 1 if any(r["overall"] == GAGAL for r in results) else 0


if __name__ == "__main__":
    sys.exit(main())
