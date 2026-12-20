#!/usr/bin/env python3
"""QC otomatis satu pintu untuk video final (edukasi / iklan / drama / komedi /
tempur / serial).

Satu perintah memeriksa: probe (durasi/resolusi/fps/codec), detektor ffmpeg
(blackdetect, freezedetect, silencedetect, lonjakan luma/flash), audio
(loudness terintegrasi pyloudnorm, true peak via loudnorm ffmpeg, mean volume
per segmen 10 detik via volumedetect), transkrip faster-whisper dengan word
timestamps (kata/menit, jeda antar-kata terpanjang, sinkron subtitle kasar),
contact sheet frame tiap 5 detik (ffmpeg tile), dan jumlah scene (scenedetect).

Keluaran: laporan-qc.md + laporan-qc.json + contact-sheet.jpg + transkrip.txt
di direktori --out. Status per cek: LULOS / PERINGATAN / GAGAL / DILEWATI.
Exit code 1 bila ada cek GAGAL (fatal), 0 bila lulus (peringatan boleh),
2 bila file/argumen tidak valid.

Contoh:
  ~/workspace/tools/venv/bin/python ~/workspace/tools/qc_video.py video.mp4 \
      --genre iklan --expect-duration 120 --expect-res 1920x1080 \
      --keywords "KanalPemilik, channel, posting" --out qc-out/video

Standar pemilik yang dikodekan:
  - mean volume segmen narasi -18..-13 dB; di bawah -20 dB = GAGAL
    (edukasi/iklan; drama/komedi lebih longgar karena adegan sunyi sah)
  - audio lewat tools/audio_gate.py: --final ketat (loudness
    -16..-12 LUFS, true peak <= -1 dBTP, di luar = GAGAL);
    --klip-mentah (default) pita dekat ambang = PERINGATAN tercatat
  - edukasi: jeda tanpa suara maks ~0,4 dtk, sunyi >= 0,5 dtk = GAGAL
  - --manifest MANIFEST.json --clip ID: QC dialog terkunci tiga
    variasi transkrip (VAD / tanpa VAD / denoise) TANPA initial_prompt
    dialog (bias --keywords membatalkan bukti, pelajaran Ep.7
    "lampion" p=0,08); kecocokan fonetik = AMBIGU wajib vonis
    telinga pemilik, tidak auto-lolos (tools/transcript_diff.py)
"""

from __future__ import annotations

import argparse
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import wave
from dataclasses import dataclass, field
from pathlib import Path

# --------------------------------------------------------------------------
# Bootstrap: bila dijalankan dengan python sistem tanpa dependensi venv,
# lompat sekali ke venv tools milik pemilik.
# --------------------------------------------------------------------------
def _ensure_venv() -> None:
    try:
        import pyloudnorm  # noqa: F401
        return
    except ImportError:
        pass
    if os.environ.get("QC_VIDEO_REEXEC"):
        return
    venv_py = Path.home() / "workspace/tools/venv/bin/python"
    if venv_py.exists() and Path(sys.executable).resolve() != venv_py.resolve():
        os.environ["QC_VIDEO_REEXEC"] = "1"
        os.execv(str(venv_py), [str(venv_py), os.path.abspath(__file__), *sys.argv[1:]])


_ensure_venv()

sys.path.insert(0, str(Path(__file__).resolve().parent))
import audio_gate  # noqa: E402

LULOS, PERINGATAN, GAGAL, DILEWATI = "LULOS", "PERINGATAN", "GAGAL", "DILEWATI"

# Ambang per genre. silence_gagal/peringatan: durasi sunyi interior (detik)
# pada ambang --silence-db. seg_gagal: mean volume segmen di bawah ini = GAGAL.
# gap_*: jeda antar-kata terpanjang. wpm_*: rentang kata/menit lulus.
GENRE = {
    "edukasi": dict(silence_warn=0.4, silence_fail=0.5, seg_fail=-20.0,
                    gap_warn=0.4, gap_fail=1.0, wpm=(125, 150), wpm_fail=(110, 165),
                    words_required=True, avg_shot_warn=15.0),
    "iklan":   dict(silence_warn=0.5, silence_fail=0.8, seg_fail=-20.0,
                    gap_warn=0.8, gap_fail=2.0, wpm=(120, 180), wpm_fail=None,
                    words_required=True, avg_shot_warn=15.0),
    "drama":   dict(silence_warn=1.5, silence_fail=3.0, seg_fail=-26.0,
                    gap_warn=2.5, gap_fail=None, wpm=(60, 170), wpm_fail=None,
                    words_required=True, avg_shot_warn=None),
    "komedi":  dict(silence_warn=1.5, silence_fail=3.0, seg_fail=-26.0,
                    gap_warn=2.5, gap_fail=None, wpm=None, wpm_fail=None,
                    words_required=False, avg_shot_warn=None),
    # Tempur: dialog deadpan pendek di luar kontak, klip boleh tanpa
    # tuturan; shot harus pendek (cut on impact), sunyi panjang sah
    # hanya sebagai jeda napas singkat sebelum dampak berikutnya.
    # Motion index tidak dicek di sini; pakai tools/qc_episode.py
    # (ambang keroyokan >=18, tempur >=15).
    "tempur":  dict(silence_warn=1.0, silence_fail=2.0, seg_fail=-26.0,
                    gap_warn=2.5, gap_fail=None, wpm=None, wpm_fail=None,
                    words_required=False, avg_shot_warn=5.0),
    # Serial bersambung (PAHLAWAN): campuran keroyokan, emosi, dan
    # penutup dalam satu episode; ambang selonggar drama untuk sunyi
    # dan segmen, tetapi tuturan wajib ada (dialog/narasi terkunci).
    "serial":  dict(silence_warn=1.5, silence_fail=3.0, seg_fail=-26.0,
                    gap_warn=2.5, gap_fail=None, wpm=(40, 170), wpm_fail=None,
                    words_required=True, avg_shot_warn=None),
}

_T0 = time.time()


def log(msg: str) -> None:
    print(f"[{time.time() - _T0:6.1f}s] {msg}", file=sys.stderr, flush=True)


def fmt_t(sec: float) -> str:
    m, s = divmod(max(sec, 0.0), 60)
    return f"{int(m):02d}:{s:05.2f}"


def num(x):
    """Float JSON-aman: inf/nan -> None."""
    if x is None:
        return None
    x = float(x)
    return x if math.isfinite(x) else None


def db_str(x) -> str:
    if x is None:
        return "-"
    return "-inf dB" if not math.isfinite(x) else f"{x:.1f} dB"


@dataclass
class Check:
    id: str
    nama: str
    status: str
    terukur: str
    ambang: str
    detail: str = ""

    def as_dict(self):
        return vars(self)


@dataclass
class Report:
    checks: list = field(default_factory=list)
    metrics: dict = field(default_factory=dict)

    def add(self, cid, nama, status, terukur, ambang, detail=""):
        self.checks.append(Check(cid, nama, status, terukur, ambang, detail))
        log(f"  {status:<10} {nama}: {terukur}")
        return status

    @property
    def overall(self) -> str:
        st = {c.status for c in self.checks}
        if GAGAL in st:
            return GAGAL
        if PERINGATAN in st:
            return "LULOS DENGAN PERINGATAN"
        return LULOS


def run(cmd: list[str], timeout: int = 1800) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)


def ffmpeg_stderr(args: list[str], timeout: int = 1800) -> str:
    p = run(["ffmpeg", "-hide_banner", "-nostdin", *args], timeout=timeout)
    return p.stderr + p.stdout


# --------------------------------------------------------------------------
# 1. Probe
# --------------------------------------------------------------------------
def probe(path: Path, args, rep: Report) -> dict:
    p = run(["ffprobe", "-v", "error", "-show_entries",
             "stream=codec_type,codec_name,width,height,avg_frame_rate,"
             "sample_rate,channels", "-show_entries", "format=duration,size,bit_rate",
             "-of", "json", str(path)])
    if p.returncode != 0:
        raise SystemExit(f"ffprobe gagal: {p.stderr.strip()}")
    data = json.loads(p.stdout)
    streams = data.get("streams", [])
    v = next((s for s in streams if s["codec_type"] == "video"), None)
    a = next((s for s in streams if s["codec_type"] == "audio"), None)
    dur = float(data["format"]["duration"])
    info = {"duration_s": round(dur, 3),
            "size_mb": round(int(data["format"].get("size", 0)) / 1e6, 2),
            "video": None, "audio": None}
    if v:
        num_, den = (v.get("avg_frame_rate") or "0/1").split("/")
        fps = float(num_) / float(den) if float(den) else 0.0
        info["video"] = {"codec": v["codec_name"], "width": v["width"],
                         "height": v["height"], "fps": round(fps, 3)}
    if a:
        info["audio"] = {"codec": a["codec_name"],
                         "sample_rate": int(a["sample_rate"]),
                         "channels": a["channels"]}
    rep.metrics["probe"] = info

    rep.add("stream_video", "Stream video ada", LULOS if v else GAGAL,
            f"{v['codec_name']} {v['width']}x{v['height']}" if v else "tidak ada",
            "wajib ada")
    rep.add("stream_audio", "Stream audio ada", LULOS if a else GAGAL,
            f"{a['codec_name']} {a['sample_rate']} Hz {a['channels']}ch" if a else "tidak ada",
            "wajib ada")

    if args.expect_duration:
        diff = abs(dur - args.expect_duration)
        tol_lulus = max(1.0, 0.02 * args.expect_duration)
        tol_warn = max(2.0, 0.05 * args.expect_duration)
        st = LULOS if diff <= tol_lulus else PERINGATAN if diff <= tol_warn else GAGAL
        rep.add("durasi", "Durasi vs ekspektasi", st,
                f"{dur:.2f} dtk (selisih {diff:.2f})",
                f"{args.expect_duration:.0f} dtk ±{tol_lulus:.1f}")
    else:
        rep.add("durasi", "Durasi", LULOS, f"{dur:.2f} dtk", "tanpa ekspektasi")

    if v and args.expect_res:
        m = re.match(r"(\d+)[x×](\d+)$", args.expect_res.strip())
        if not m:
            raise SystemExit("--expect-res harus format 1920x1080")
        ew, eh = int(m.group(1)), int(m.group(2))
        ok = (v["width"], v["height"]) == (ew, eh)
        rep.add("resolusi", "Resolusi vs ekspektasi", LULOS if ok else GAGAL,
                f"{v['width']}x{v['height']}", f"{ew}x{eh}")
    elif v:
        rep.add("resolusi", "Resolusi", LULOS, f"{v['width']}x{v['height']}",
                "tanpa ekspektasi")

    if v:
        fps = info["video"]["fps"]
        if args.expect_fps:
            ok = abs(fps - args.expect_fps) <= 0.5
            rep.add("fps", "FPS vs ekspektasi", LULOS if ok else PERINGATAN,
                    f"{fps:g} fps", f"{args.expect_fps:g} fps")
        else:
            rep.add("fps", "FPS", LULOS, f"{fps:g} fps", "tanpa ekspektasi")
        rep.add("codec_video", "Codec video",
                LULOS if v["codec_name"] in ("h264", "hevc", "vp9", "av1") else PERINGATAN,
                v["codec_name"], "h264/hevc/vp9/av1")
    if a:
        rep.add("codec_audio", "Codec audio",
                LULOS if a["codec_name"] in ("aac", "mp3", "opus") else PERINGATAN,
                a["codec_name"], "aac/mp3/opus")
    return info


# --------------------------------------------------------------------------
# 2. Detektor video: blackdetect + freezedetect + flash (lonjakan luma)
# --------------------------------------------------------------------------
def video_detectors(path: Path, dur: float, tmp: Path, rep: Report) -> None:
    meta = tmp / "signalstats.txt"
    vf = ("scale=320:-2,"
          "blackdetect=d=0.4:pix_th=0.10:pic_th=0.95,"
          "freezedetect=n=0.001:d=2,"
          "fps=5,signalstats,"
          f"metadata=print:key=lavfi.signalstats.YAVG:file={meta}")
    err = ffmpeg_stderr(["-i", str(path), "-an", "-vf", vf, "-f", "null", "-"])

    blacks = [{"start": float(a), "end": float(b), "duration": float(c)}
              for a, b, c in re.findall(
                  r"black_start:([\d.]+) black_end:([\d.]+) black_duration:([\d.]+)", err)]
    freezes, cur = [], None
    for kind, val in re.findall(r"lavfi\.freezedetect\.freeze_(start|end|duration):\s*([\d.]+)", err):
        if kind == "start":
            cur = {"start": float(val)}
        elif kind == "duration" and cur is not None:
            cur["duration"] = float(val)
        elif kind == "end" and cur is not None:
            cur["end"] = float(val)
            cur.setdefault("duration", cur["end"] - cur["start"])
            freezes.append(cur)
            cur = None
    if cur is not None:  # freeze sampai akhir file, tanpa freeze_end
        cur["end"] = dur
        cur.setdefault("duration", dur - cur["start"])
        freezes.append(cur)

    b_total = sum(b["duration"] for b in blacks)
    b_long = max((b["duration"] for b in blacks), default=0.0)
    rep.metrics["black"] = {"intervals": blacks, "total_s": round(b_total, 2),
                            "longest_s": round(b_long, 2)}
    if b_long >= 2.0 or (dur and b_total / dur > 0.05):
        st = GAGAL
    elif blacks:
        st = PERINGATAN
    else:
        st = LULOS
    rep.add("blackdetect", "Layar hitam (blackdetect)", st,
            f"{len(blacks)} interval, terpanjang {b_long:.2f} dtk, total {b_total:.2f} dtk",
            "gagal bila >=2 dtk atau >5% durasi",
            "; ".join(f"{fmt_t(b['start'])}-{fmt_t(b['end'])}" for b in blacks[:8]))

    f_total = sum(f["duration"] for f in freezes)
    f_long = max((f["duration"] for f in freezes), default=0.0)
    rep.metrics["freeze"] = {"intervals": freezes, "total_s": round(f_total, 2),
                             "longest_s": round(f_long, 2)}
    if dur and f_total / dur > 0.60:
        st = GAGAL
    elif f_long >= 4.0:
        st = PERINGATAN
    else:
        st = LULOS
    rep.add("freezedetect", "Frame beku (freezedetect)", st,
            f"{len(freezes)} interval, terpanjang {f_long:.2f} dtk, total {f_total:.2f} dtk",
            "gagal bila >60% durasi; peringatan bila >=4 dtk",
            "; ".join(f"{fmt_t(f['start'])}-{fmt_t(f['end'])}" for f in freezes[:8]))

    # Flash: lonjakan luma rata-rata (YAVG @5fps) yang langsung berbalik arah.
    yavg = []
    if meta.exists():
        yavg = [float(x) for x in re.findall(r"YAVG=([\d.]+)", meta.read_text())]
    deltas = [yavg[i + 1] - yavg[i] for i in range(len(yavg) - 1)]
    spikes = sum(1 for i in range(len(deltas) - 1)
                 if abs(deltas[i]) > 45 and abs(deltas[i + 1]) > 45
                 and (deltas[i] > 0) != (deltas[i + 1] > 0))
    max_jump = max((abs(d) for d in deltas), default=0.0)
    rep.metrics["flash"] = {"yavg_samples": len(yavg), "spike_pairs": spikes,
                            "max_yavg_jump": round(max_jump, 1)}
    rep.add("flash", "Lonjakan luma / flash (signalstats)",
            PERINGATAN if spikes >= 3 else LULOS,
            f"{spikes} pasangan lonjakan bolak-balik, lompatan YAVG maks {max_jump:.0f}",
            "peringatan bila >=3 (potongan scene juga memicu; cek visual)",
            "heuristik kasar 5 fps, bukan uji fotosensitivitas")


# --------------------------------------------------------------------------
# 3. Audio: silence, loudness, true peak, mean volume per segmen
# --------------------------------------------------------------------------
def extract_wav(path: Path, out: Path, rate: int, channels: int) -> bool:
    p = run(["ffmpeg", "-hide_banner", "-nostdin", "-y", "-i", str(path), "-vn",
             "-ar", str(rate), "-ac", str(channels), "-c:a", "pcm_s16le", str(out)])
    return p.returncode == 0 and out.exists()


def silence_check(path: Path, dur: float, genre: dict, args, rep: Report) -> list:
    err = ffmpeg_stderr(["-i", str(path), "-vn",
                         "-af", f"silencedetect=noise={args.silence_db}dB:d=0.3",
                         "-f", "null", "-"])
    intervals, start = [], None
    for line in err.splitlines():
        m = re.search(r"silence_start:\s*([\d.]+)", line)
        if m:
            start = float(m.group(1))
        m = re.search(r"silence_end:\s*([\d.]+) \| silence_duration:\s*([\d.]+)", line)
        if m and start is not None:
            intervals.append({"start": start, "end": float(m.group(1)),
                              "duration": float(m.group(2))})
            start = None
    if start is not None:
        intervals.append({"start": start, "end": dur, "duration": dur - start})

    total = sum(i["duration"] for i in intervals)
    interior = [i for i in intervals if i["start"] > 0.05 and i["end"] < dur - 0.05]
    lead = next((i["duration"] for i in intervals if i["start"] <= 0.05), 0.0)
    tail = next((i["duration"] for i in intervals if i["end"] >= dur - 0.05
                 and i["start"] > 0.05), 0.0)
    longest_interior = max((i["duration"] for i in interior), default=0.0)
    rep.metrics["silence"] = {"noise_db": args.silence_db, "intervals": intervals,
                              "total_s": round(total, 2),
                              "longest_interior_s": round(longest_interior, 2),
                              "lead_s": round(lead, 2), "tail_s": round(tail, 2)}
    if dur and total / dur > 0.90:
        st, why = GAGAL, "hampir seluruh file sunyi"
    elif longest_interior >= genre["silence_fail"]:
        st, why = GAGAL, f"sunyi interior >= {genre['silence_fail']} dtk"
    elif longest_interior >= genre["silence_warn"] or lead > 1.0 or tail > 1.0:
        st, why = PERINGATAN, "sunyi melewati ambang peringatan / lead-tail >1 dtk"
    else:
        st, why = LULOS, ""
    rep.add("silencedetect", f"Sunyi (silencedetect {args.silence_db} dB)", st,
            f"interior terpanjang {longest_interior:.2f} dtk, total {total:.2f} dtk, "
            f"awal {lead:.2f} dtk, akhir {tail:.2f} dtk",
            f"peringatan >={genre['silence_warn']} dtk, gagal >={genre['silence_fail']} dtk",
            why + ("; " if why and interior else "") +
            "; ".join(f"{fmt_t(i['start'])}-{fmt_t(i['end'])} ({i['duration']:.2f}s)"
                      for i in interior[:8]))
    return intervals


def loudness_check(path: Path, wav48: Path, rep: Report,
                   mode: str = "klip-mentah") -> None:
    lufs = None
    try:
        import numpy as np
        import pyloudnorm as pyln
        with wave.open(str(wav48)) as w:
            rate, ch, n = w.getframerate(), w.getnchannels(), w.getnframes()
            raw = w.readframes(n)
        data = np.frombuffer(raw, dtype=np.int16).astype(np.float64) / 32768.0
        data = data.reshape(-1, ch)
        sample_peak_db = 20 * math.log10(float(np.max(np.abs(data)))) \
            if data.size and np.max(np.abs(data)) > 0 else -math.inf
        import warnings
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            lufs = float(pyln.Meter(rate).integrated_loudness(data))
    except Exception as e:  # dependensi/file bermasalah: jangan jatuhkan QC
        rep.add("loudness", "Loudness terintegrasi (pyloudnorm)", DILEWATI,
                f"gagal diukur: {e}", "-16..-12 LUFS")
        sample_peak_db = None

    # True peak + loudness pembanding dari filter loudnorm ffmpeg (oversampling).
    err = ffmpeg_stderr(["-i", str(path), "-vn", "-af", "loudnorm=print_format=json",
                         "-f", "null", "-"])
    m = re.search(r'\{\s*"input_i".*?\}', err, re.S)
    ln = json.loads(m.group(0)) if m else {}
    true_peak = float(ln["input_tp"]) if "input_tp" in ln else None
    ln_i = float(ln["input_i"]) if "input_i" in ln else None
    rep.metrics["loudness"] = {"pyloudnorm_lufs": num(lufs),
                               "ffmpeg_loudnorm_lufs": num(ln_i),
                               "true_peak_dbtp": num(true_peak),
                               "sample_peak_dbfs": num(sample_peak_db),
                               "lra_lu": num(float(ln["input_lra"])) if "input_lra" in ln else None}
    gates = {g["gerbang"]: g for g in audio_gate.gate_audio(
        lufs if lufs is not None else ln_i, true_peak, mode=mode)}
    if lufs is not None:
        rep.add("loudness", "Loudness terintegrasi (pyloudnorm)",
                gates["loudness"]["status"],
                f"{lufs:.2f} LUFS" + (f" (ffmpeg loudnorm {ln_i:.2f})" if ln_i is not None else ""),
                gates["loudness"]["ambang"])
    if true_peak is not None:
        rep.add("true_peak", "True peak (loudnorm ffmpeg)",
                gates["true_peak"]["status"],
                f"{true_peak:.2f} dBTP (sample peak {db_str(sample_peak_db)})",
                gates["true_peak"]["ambang"])
    else:
        rep.add("true_peak", "True peak", DILEWATI, "tidak terukur", "<= -1 dBTP")


def segment_volume_check(path: Path, dur: float, genre: dict, args, rep: Report) -> None:
    seg = args.segment_seconds
    segments, t = [], 0.0
    while t < dur - 0.01:
        length = min(seg, dur - t)
        err = ffmpeg_stderr(["-ss", f"{t:.3f}", "-t", f"{length:.3f}", "-i", str(path),
                             "-vn", "-af", "volumedetect", "-f", "null", "-"])
        mm = re.search(r"mean_volume:\s*(-?inf|-?[\d.]+) dB", err)
        mx = re.search(r"max_volume:\s*(-?inf|-?[\d.]+) dB", err)
        mean = float(mm.group(1)) if mm else None
        peak = float(mx.group(1)) if mx else None
        if length < 2.0:
            st = PERINGATAN  # segmen sisa terlalu pendek untuk dinilai keras
        elif mean is None or mean < genre["seg_fail"] or mean > -10.0:
            st = GAGAL
        elif mean < -18.0 or mean > -13.0:
            st = PERINGATAN
        else:
            st = LULOS
        segments.append({"start": round(t, 2), "end": round(t + length, 2),
                         "mean_volume_db": num(mean), "max_volume_db": num(peak),
                         "status": st})
        t += seg
    rep.metrics["segments"] = segments
    worst = min((s["mean_volume_db"] for s in segments
                 if s["mean_volume_db"] is not None), default=None)
    n_fail = sum(1 for s in segments if s["status"] == GAGAL)
    n_warn = sum(1 for s in segments if s["status"] == PERINGATAN)
    st = GAGAL if n_fail else PERINGATAN if n_warn else LULOS
    rep.add("segment_volume", f"Mean volume per segmen {seg:g} dtk (volumedetect)", st,
            f"{len(segments)} segmen, terendah {db_str(worst)}, "
            f"{n_fail} gagal, {n_warn} peringatan",
            f"lulus -18..-13 dB, gagal < {genre['seg_fail']:g} dB atau > -10 dB",
            "; ".join(f"{fmt_t(s['start'])} {db_str(s['mean_volume_db'])}"
                      for s in segments if s["status"] != LULOS))


# --------------------------------------------------------------------------
# 4. Transkrip faster-whisper + sinkron subtitle
# --------------------------------------------------------------------------
def whisper_check(wav16: Path, dur: float, genre: dict, args, rep: Report,
                  out_dir: Path) -> list:
    if args.skip_whisper:
        rep.add("transkrip", "Transkrip faster-whisper", DILEWATI,
                "--skip-whisper", "-")
        return []
    try:
        from faster_whisper import WhisperModel
    except ImportError as e:
        rep.add("transkrip", "Transkrip faster-whisper", DILEWATI,
                f"tidak terpasang: {e}", "-")
        return []
    log(f"  memuat faster-whisper '{args.whisper_model}' int8 CPU ...")
    model = WhisperModel(args.whisper_model, device="cpu", compute_type="int8")
    lang = None if args.language == "auto" else args.language
    segments, info = model.transcribe(
        str(wav16), language=lang, beam_size=5, word_timestamps=True,
        vad_filter=not args.no_vad, condition_on_previous_text=False,
        initial_prompt=args.keywords or None)
    words, lines = [], []
    for s in segments:
        lines.append(f"[{fmt_t(s.start)}-{fmt_t(s.end)}] {s.text.strip()}")
        for w in (s.words or []):
            words.append({"word": w.word.strip(), "start": round(w.start, 3),
                          "end": round(w.end, 3), "prob": round(w.probability, 3)})
    words = [w for w in words if w["word"]]
    (out_dir / "transkrip.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")

    gaps = [{"after_word": words[i]["word"], "before_word": words[i + 1]["word"],
             "at_s": words[i]["end"],
             "gap_s": round(words[i + 1]["start"] - words[i]["end"], 3)}
            for i in range(len(words) - 1)]
    gaps_sorted = sorted(gaps, key=lambda g: -g["gap_s"])
    longest_gap = gaps_sorted[0]["gap_s"] if gaps_sorted else 0.0
    span = (words[-1]["end"] - words[0]["start"]) if words else 0.0
    wpm_total = len(words) / dur * 60 if dur else 0.0
    wpm_span = len(words) / span * 60 if span > 0 else 0.0
    rep.metrics["whisper"] = {
        "model": args.whisper_model, "language": info.language,
        "language_probability": round(info.language_probability, 3),
        "word_count": len(words), "wpm_overall": round(wpm_total, 1),
        "wpm_speech_span": round(wpm_span, 1),
        "first_word_s": words[0]["start"] if words else None,
        "last_word_s": words[-1]["end"] if words else None,
        "longest_word_gap_s": round(longest_gap, 3),
        "top_gaps": gaps_sorted[:5], "words": words}

    if not words:
        st = GAGAL if genre["words_required"] else PERINGATAN
        rep.add("transkrip", "Transkrip faster-whisper (word timestamps)", st,
                "0 kata terdeteksi", "ada tuturan" if genre["words_required"]
                else "boleh tanpa tuturan (komedi)")
        return words
    rep.add("transkrip", "Transkrip faster-whisper (word timestamps)", LULOS,
            f"{len(words)} kata, bahasa {info.language} "
            f"({info.language_probability:.0%}), {fmt_t(words[0]['start'])}-"
            f"{fmt_t(words[-1]['end'])}", "ada tuturan")

    if genre["wpm"]:
        lo, hi = genre["wpm"]
        if lo <= wpm_span <= hi:
            st = LULOS
        elif genre["wpm_fail"] and not (genre["wpm_fail"][0] <= wpm_span <= genre["wpm_fail"][1]):
            st = GAGAL
        else:
            st = PERINGATAN
        rep.add("wpm", "Kecepatan bicara", st,
                f"{wpm_span:.0f} kata/menit (rentang tuturan), "
                f"{wpm_total:.0f} kata/menit (seluruh durasi)",
                f"lulus {lo}-{hi} kata/menit")
    else:
        rep.add("wpm", "Kecepatan bicara", LULOS,
                f"{wpm_span:.0f} kata/menit (rentang tuturan)", "tanpa ambang genre ini")

    if genre["gap_fail"] and longest_gap > genre["gap_fail"]:
        st = GAGAL
    elif longest_gap > genre["gap_warn"]:
        st = PERINGATAN
    else:
        st = LULOS
    rep.add("word_gap", "Jeda antar-kata terpanjang", st,
            f"{longest_gap:.2f} dtk" + (
                f" setelah '{gaps_sorted[0]['after_word']}' @ {fmt_t(gaps_sorted[0]['at_s'])}"
                if gaps_sorted else ""),
            f"peringatan >{genre['gap_warn']} dtk" +
            (f", gagal >{genre['gap_fail']} dtk" if genre["gap_fail"] else ""),
            "timestamp kata Whisper kasar (±0,1-0,3 dtk); musik pengisi tidak terhitung sunyi")
    return words



def _transcribe_words(model, wav: Path, args, vad: bool):
    """Satu lintasan faster-whisper -> (words, info, segment_lines).

    Tanpa initial_prompt: pemanggil manifest mode wajib bukti bersih.
    """
    lang = None if args.language == "auto" else args.language
    segments, info = model.transcribe(
        str(wav), language=lang, beam_size=5, word_timestamps=True,
        vad_filter=vad, condition_on_previous_text=False,
        initial_prompt=None)
    words, lines = [], []
    for seg in segments:
        lines.append(f"[{fmt_t(seg.start)}-{fmt_t(seg.end)}] "
                     f"{seg.text.strip()}")
        for w in (seg.words or []):
            words.append({"word": w.word.strip(),
                          "start": round(w.start, 3),
                          "end": round(w.end, 3),
                          "prob": round(w.probability, 3),
                          "no_speech_prob": round(
                              getattr(seg, "no_speech_prob", 0.0) or 0.0, 3)})
    return [w for w in words if w["word"]], info, lines


def manifest_dialogue_check(wav16: Path, tmp: Path, args, rep: Report,
                            out_dir: Path) -> list:
    """QC dialog terkunci manifest: 3 variasi transkrip, vonis konsensus."""
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        rep.add("dialog_manifest", "Dialog terkunci manifest", GAGAL,
                "faster-whisper tidak terpasang di python ini; pasang "
                "di venv repo (pip install faster-whisper) lalu ulangi",
                "transkrip 3 variasi tanpa initial_prompt")
        return []
    try:
        from manifest_lib import load_manifest, manifest_dialogue
        from transcript_diff import (classify_dialogue,
                                     combine_variation_reports)
        manifest = load_manifest(args.manifest)
    except (OSError, ValueError, ImportError) as exc:
        rep.add("dialog_manifest", "Dialog terkunci manifest", GAGAL,
                f"manifest tidak terbaca: {exc}", "manifest.json sah")
        return []
    lines = manifest_dialogue(manifest, args.clip)
    if not lines:
        rep.add("dialog_manifest", "Dialog terkunci manifest", GAGAL,
                f"tidak ada dialog terkunci untuk klip {args.clip!r}",
                ">=1 baris dialog")
        return []
    clip_extra = []
    for clip in manifest.get("clips", []):
        if args.clip and clip.get("clip_id") != args.clip:
            continue
        clip_extra.extend(clip.get("accepted_extra") or [])
    accepted = [*args.accepted_extra, *clip_extra]
    if args.keywords:
        log("  PERINGATAN: --keywords diabaikan di mode manifest "
            "(initial_prompt membias bukti dialog)")

    wav_denoise = tmp / "audio16-denoise.wav"
    p = run(["ffmpeg", "-hide_banner", "-nostdin", "-y", "-i", str(wav16),
             "-af", "highpass=f=80,lowpass=f=8000,afftdn=nf=-25",
             "-ar", "16000", "-ac", "1", str(wav_denoise)])
    variations = [("vad", wav16, True), ("tanpa_vad", wav16, False)]
    if p.returncode == 0 and wav_denoise.exists():
        variations.append(("denoise", wav_denoise, True))
    try:
        log(f"  memuat faster-whisper '{args.whisper_model}' int8 CPU ...")
        model = WhisperModel(args.whisper_model, device="cpu",
                             compute_type="int8")
        reports, words_by_var, lines_by_var = {}, {}, {}
        for name, wav, vad in variations:
            words, _info, seg_lines = _transcribe_words(model, wav, args, vad)
            words_by_var[name] = words
            lines_by_var[name] = seg_lines
            reports[name] = classify_dialogue(lines, words,
                                              accepted_extra=accepted)
    except Exception as exc:  # model gagal muat/unduh: pesan jelas
        rep.add("dialog_manifest", "Dialog terkunci manifest", GAGAL,
                f"faster-whisper gagal jalan: {exc}",
                "transkrip 3 variasi tanpa initial_prompt")
        return []
    consensus = combine_variation_reports(reports)
    (out_dir / "dialog-qc.json").write_text(json.dumps(
        {"clip": args.clip, "consensus": consensus,
         "variations": reports}, indent=2, ensure_ascii=False),
        encoding="utf-8")
    (out_dir / "transkrip.txt").write_text(
        "\n".join(f"[{name}] " + " | ".join(lines_by_var[name])
                  for name in lines_by_var) + "\n", encoding="utf-8")
    rep.metrics["dialog_manifest"] = {
        "clip": args.clip, "consensus": consensus,
        "variation_status": {k: v["status"] for k, v in reports.items()},
        "lines": reports["vad"]["lines"]}
    status_map = {"LULOS": LULOS, "AMBIGU": PERINGATAN, "GAGAL": GAGAL}
    detail = "; ".join(
        f"{r['line_id']} {r['status']}"
        + (f" delta {r['delta_sec']:+.2f} dtk"
           if r["delta_sec"] is not None else "")
        for r in reports["vad"]["lines"])
    rep.add("dialog_manifest",
            f"Dialog terkunci manifest klip {args.clip} (3 variasi, "
            "tanpa initial_prompt)",
            status_map[consensus],
            f"konsensus {consensus} ("
            + ", ".join(f"{k}={v['status']}" for k, v in reports.items())
            + ")",
            "LULOS kata-per-kata mayoritas variasi; AMBIGU = wajib "
            "vonis telinga pemilik",
            detail + " | rincian: dialog-qc.json")
    return words_by_var.get("vad", [])


def _tokens(text: str) -> set:
    return set(re.findall(r"[a-z0-9]+", text.lower()))


def subtitle_check(sub_path: Path, words: list, rep: Report) -> None:
    try:
        import pysubs2
        subs = pysubs2.load(str(sub_path))
    except Exception as e:
        rep.add("subtitle_sync", "Sinkron subtitle", GAGAL,
                f"gagal membaca {sub_path.name}: {e}", "file subtitle terbaca")
        return
    events = [{"start": e.start / 1000, "end": e.end / 1000, "text": e.plaintext}
              for e in subs.events if e.plaintext.strip()]
    if not events:
        rep.add("subtitle_sync", "Sinkron subtitle", GAGAL,
                "0 event subtitle", "ada event")
        return
    sub_tokens = _tokens(" ".join(e["text"] for e in events))
    wh_tokens = _tokens(" ".join(w["word"] for w in words))
    coverage = len(sub_tokens & wh_tokens) / len(sub_tokens) if sub_tokens else 0.0

    offsets = []
    for e in events:
        inside = [w for w in words if e["start"] - 1.0 <= w["start"] <= e["end"] + 1.0]
        if inside:
            offsets.append(inside[0]["start"] - e["start"])
    offsets_sorted = sorted(offsets)
    median_off = offsets_sorted[len(offsets_sorted) // 2] if offsets_sorted else None
    med_abs = sorted(abs(o) for o in offsets)[len(offsets) // 2] if offsets else None
    rep.metrics["subtitle"] = {"file": str(sub_path), "events": len(events),
                               "first_s": round(events[0]["start"], 2),
                               "last_s": round(events[-1]["end"], 2),
                               "median_offset_s": num(median_off),
                               "median_abs_offset_s": num(med_abs),
                               "token_coverage": round(coverage, 3)}
    if not words:
        rep.add("subtitle_sync", "Sinkron subtitle vs transkrip", PERINGATAN,
                f"{len(events)} event, transkrip kosong", "tidak bisa dibandingkan")
        return
    if med_abs is not None and med_abs > 2.0:
        st = GAGAL
    elif (med_abs is not None and med_abs > 0.5) or coverage < 0.5:
        st = PERINGATAN
    else:
        st = LULOS
    rep.add("subtitle_sync", "Sinkron subtitle vs transkrip (kasar)", st,
            f"{len(events)} event, offset median {median_off:+.2f} dtk, "
            f"|offset| median {med_abs:.2f} dtk, cakupan token {coverage:.0%}",
            "lulus |offset| median <=0,5 dtk; gagal >2 dtk",
            "perbandingan kasar per event, bukan alignment kata-per-kata")


# --------------------------------------------------------------------------
# 5. Contact sheet + scene count
# --------------------------------------------------------------------------
def contact_sheet(path: Path, dur: float, info: dict, out_dir: Path, rep: Report) -> None:
    n = max(1, math.ceil(dur / 5))
    portrait = info["video"] and info["video"]["height"] > info["video"]["width"]
    cols = 6
    rows = math.ceil(n / cols)
    thumb_w = 180 if portrait else 320
    out = out_dir / "contact-sheet.jpg"
    vf = (f"fps=1/5,scale={thumb_w}:-2,"
          f"tile={cols}x{rows}:nb_frames={n}:margin=6:padding=4:color=0x222222")
    p = run(["ffmpeg", "-hide_banner", "-nostdin", "-y", "-i", str(path), "-an",
             "-vf", vf, "-frames:v", "1", "-q:v", "3", str(out)])
    if p.returncode != 0 or not out.exists():
        rep.add("contact_sheet", "Contact sheet (frame tiap 5 dtk)", PERINGATAN,
                f"gagal dibuat: {p.stderr.strip()[-200:]}", "file jpg terbuat")
        return
    rep.metrics["contact_sheet"] = {"file": out.name, "frames": n,
                                    "grid": f"{cols}x{rows}"}
    rep.add("contact_sheet", "Contact sheet (frame tiap 5 dtk)", LULOS,
            f"{out.name}: {n} frame, grid {cols}x{rows}", "file jpg terbuat",
            "periksa visual: drift karakter, teks terpotong, frame rusak")


def scene_check(path: Path, dur: float, genre: dict, args, rep: Report) -> None:
    if args.skip_scenes:
        rep.add("scenes", "Jumlah scene (scenedetect)", DILEWATI, "--skip-scenes", "-")
        return
    try:
        from scenedetect import ContentDetector, detect
        scenes = detect(str(path), ContentDetector(threshold=27.0),
                        show_progress=False)
    except Exception as e:
        rep.add("scenes", "Jumlah scene (scenedetect)", DILEWATI,
                f"gagal: {e}", "-")
        return
    bounds = [{"start": round(s[0].seconds, 2), "end": round(s[1].seconds, 2)}
              for s in scenes]
    if not bounds:  # tanpa potongan terdeteksi = satu scene utuh
        bounds = [{"start": 0.0, "end": round(dur, 2)}]
    count = len(bounds)
    avg = dur / count if count else dur
    rep.metrics["scenes"] = {"count": count, "avg_shot_s": round(avg, 2),
                             "boundaries": bounds}
    warn = genre["avg_shot_warn"]
    st = PERINGATAN if (warn and avg > warn and dur > 30) else LULOS
    rep.add("scenes", "Jumlah scene (scenedetect)", st,
            f"{count} scene, rata-rata shot {avg:.1f} dtk",
            f"peringatan bila rata-rata shot >{warn} dtk" if warn else "tanpa ambang",
            "ContentDetector threshold 27; dissolve/zoom pelan bisa terlewat")


# --------------------------------------------------------------------------
# 6. Laporan
# --------------------------------------------------------------------------
def write_reports(path: Path, args, rep: Report, out_dir: Path) -> None:
    icon = {LULOS: "✅", PERINGATAN: "⚠️", GAGAL: "❌", DILEWATI: "⏭️"}
    lines = [f"# Laporan QC — {path.name}", "",
             f"- **Hasil akhir: {rep.overall}**",
             f"- Genre: {args.genre} | File: `{path}`",
             f"- Dicek dengan qc_video.py; exit code "
             f"{1 if rep.overall == GAGAL else 0}", "",
             "| Cek | Status | Terukur | Ambang |",
             "|---|---|---|---|"]
    for c in rep.checks:
        lines.append(f"| {c.nama} | {icon[c.status]} {c.status} | "
                     f"{c.terukur} | {c.ambang} |")
    details = [c for c in rep.checks if c.detail]
    if details:
        lines += ["", "## Catatan per cek", ""]
        lines += [f"- **{c.nama}**: {c.detail}" for c in details]

    segs = rep.metrics.get("segments")
    if segs:
        lines += ["", "## Mean volume per segmen", "",
                  "| Segmen | Mean | Max | Status |", "|---|---|---|---|"]
        for s in segs:
            lines.append(f"| {fmt_t(s['start'])}-{fmt_t(s['end'])} | "
                         f"{db_str(s['mean_volume_db'])} | "
                         f"{db_str(s['max_volume_db'])} | {s['status']} |")

    wh = rep.metrics.get("whisper")
    if wh and wh.get("top_gaps"):
        lines += ["", "## Jeda antar-kata terpanjang", ""]
        lines += [f"- {g['gap_s']:.2f} dtk @ {fmt_t(g['at_s'])}: "
                  f"'{g['after_word']}' → '{g['before_word']}'"
                  for g in wh["top_gaps"]]

    if (out_dir / "contact-sheet.jpg").exists():
        lines += ["", "## Contact sheet (frame tiap 5 detik)", "",
                  "![contact sheet](contact-sheet.jpg)"]
    if (out_dir / "transkrip.txt").exists():
        lines += ["", "Transkrip lengkap: `transkrip.txt` "
                  "(word timestamps ada di laporan-qc.json)."]
    lines += ["", "## Keterbatasan", "",
              "- Detektor visual bekerja pada salinan 320px; artefak kecil "
              "(tangan, teks kecil) tidak tertangkap — contact sheet tetap "
              "wajib dilihat manusia.",
              "- Flash adalah heuristik lonjakan luma 5 fps; potongan scene "
              "kontras tinggi ikut terhitung, bukan uji fotosensitivitas.",
              "- Timestamp kata Whisper kasar (±0,1-0,3 dtk) dan akurasi "
              "transkrip Indonesia model small ~84% kata; nama brand bisa "
              "salah dengar meski --keywords diberikan.",
              "- Mean volume segmen mencampur narasi+musik; segmen musik-saja "
              "atau jeda dramatis sah bisa memicu peringatan/gagal palsu.",
              "- Sinkron subtitle dibandingkan kasar per event, bukan "
              "alignment kata-per-kata.", ""]
    (out_dir / "laporan-qc.md").write_text("\n".join(lines), encoding="utf-8")

    payload = {"file": str(path), "genre": args.genre, "overall": rep.overall,
               "exit_code": 1 if rep.overall == GAGAL else 0,
               "args": {k: (str(v) if isinstance(v, Path) else v)
                        for k, v in vars(args).items()},
               "checks": [c.as_dict() for c in rep.checks],
               "metrics": rep.metrics}
    (out_dir / "laporan-qc.json").write_text(
        json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        description="QC otomatis satu pintu untuk video final.",
        epilog="Contoh: qc_video.py video.mp4 --genre iklan "
               "--expect-duration 120 --expect-res 1920x1080 "
               "--keywords 'KanalPemilik, channel' --out qc-out/video")
    ap.add_argument("video", type=Path)
    ap.add_argument("--genre", choices=sorted(GENRE), default="edukasi")
    ap.add_argument("--expect-duration", type=float, default=None,
                    help="durasi harapan dalam detik")
    ap.add_argument("--expect-res", default=None, help="mis. 1920x1080 / 720x1280")
    ap.add_argument("--expect-fps", type=float, default=None)
    ap.add_argument("--subtitle", type=Path, default=None,
                    help="file .srt/.ass/.vtt untuk cek sinkron kasar")
    ap.add_argument("--keywords", default=None,
                    help="initial_prompt Whisper, mis. nama brand/tokoh")
    ap.add_argument("--out", type=Path, default=None,
                    help="direktori laporan (default: qc-out/<nama-video>)")
    ap.add_argument("--language", default="id", help="bahasa Whisper ('auto' = deteksi)")
    ap.add_argument("--whisper-model", default="small")
    ap.add_argument("--segment-seconds", type=float, default=10.0)
    ap.add_argument("--silence-db", type=float, default=-45.0,
                    help="ambang silencedetect dalam dB")
    ap.add_argument("--skip-whisper", action="store_true")
    ap.add_argument("--skip-scenes", action="store_true")
    ap.add_argument("--no-vad", action="store_true",
                    help="matikan VAD Whisper (dialog sangat pelan)")
    ap.add_argument("--final", dest="audio_mode", action="store_const",
                    const="final", default="klip-mentah",
                    help="gerbang audio ketat final (LUFS -16..-12, "
                         "TP <=-1 dBTP, di luar = GAGAL)")
    ap.add_argument("--klip-mentah", dest="audio_mode",
                    action="store_const", const="klip-mentah",
                    help="gerbang audio klip mentah (default): pita dekat "
                         "ambang = PERINGATAN tercatat")
    ap.add_argument("--manifest", type=Path, default=None,
                    help="manifest.json untuk QC dialog terkunci "
                         "(3 variasi transkrip tanpa initial_prompt)")
    ap.add_argument("--clip", default=None,
                    help="clip_id dialog yang diperiksa (dengan --manifest)")
    ap.add_argument("--accepted-extra", action="append", default=[],
                    metavar="FRASA",
                    help="kata tambahan diterima pemilik; boleh diulang")
    ap.add_argument("--quick", action="store_true",
                    help="lewati Whisper + scenedetect (cek teknis saja)")
    args = ap.parse_args(argv)
    if args.quick:
        args.skip_whisper = args.skip_scenes = True

    if not args.video.is_file():
        print(f"File tidak ditemukan: {args.video}", file=sys.stderr)
        return 2
    for tool in ("ffmpeg", "ffprobe"):
        if not shutil.which(tool):
            print(f"{tool} tidak ada di PATH", file=sys.stderr)
            return 2
    out_dir = args.out or Path("qc-out") / args.video.stem
    out_dir.mkdir(parents=True, exist_ok=True)
    genre = GENRE[args.genre]
    rep = Report()

    log(f"QC {args.video.name} (genre {args.genre}) -> {out_dir}")
    info = probe(args.video, args, rep)
    dur = info["duration_s"]

    if info["video"]:
        log("detektor video (black/freeze/flash) ...")
        video_detectors(args.video, dur, out_dir, rep)
        log("contact sheet ...")
        contact_sheet(args.video, dur, info, out_dir, rep)
        log("scenedetect ...")
        scene_check(args.video, dur, genre, args, rep)

    words = []
    if info["audio"]:
        with tempfile.TemporaryDirectory(prefix="qc-video-") as td:
            tmp = Path(td)
            log("silencedetect ...")
            silence_check(args.video, dur, genre, args, rep)
            wav48, wav16 = tmp / "audio48.wav", tmp / "audio16.wav"
            if extract_wav(args.video, wav48, 48000, 2):
                log("loudness pyloudnorm + true peak ...")
                loudness_check(args.video, wav48, rep, args.audio_mode)
            else:
                rep.add("loudness", "Loudness terintegrasi (pyloudnorm)", GAGAL,
                        "ekstraksi wav gagal", "-16..-12 LUFS")
            log(f"mean volume per segmen {args.segment_seconds:g} dtk ...")
            segment_volume_check(args.video, dur, genre, args, rep)
            if extract_wav(args.video, wav16, 16000, 1):
                if args.manifest:
                    log("QC dialog manifest 3 variasi ...")
                    words = manifest_dialogue_check(wav16, tmp, args, rep,
                                                    out_dir)
                else:
                    log("transkrip faster-whisper ...")
                    words = whisper_check(wav16, dur, genre, args, rep,
                                          out_dir)
            elif not args.skip_whisper:
                rep.add("transkrip", "Transkrip faster-whisper", GAGAL,
                        "ekstraksi wav 16k gagal", "ada tuturan")
    if args.subtitle:
        subtitle_check(args.subtitle, words, rep)

    # signalstats mentah tidak perlu disimpan
    (out_dir / "signalstats.txt").unlink(missing_ok=True)
    write_reports(args.video, args, rep, out_dir)
    log(f"SELESAI: {rep.overall} — laporan di {out_dir}/laporan-qc.md")
    print(f"{rep.overall}: {out_dir}/laporan-qc.md")
    return 1 if rep.overall == GAGAL else 0


if __name__ == "__main__":
    sys.exit(main())
