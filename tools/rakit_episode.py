#!/usr/bin/env python3
"""Rakit episode serial dari klip-klip: format, loudnorm, watermark.

Satu perintah menggantikan rangkaian ffmpeg ad-hoc per episode:
  - format keluaran --format 4:5 (720x900, serial Sang Pahlawan) /
    9:16 (720x1280) / 16:9 (1280x720), atau --res WxH eksplisit;
    klip diskalakan memenuhi frame lalu crop tengah (tidak pernah
    distorsi rasio). Tanpa --format: perilaku lama (16:9, atau
    --vertikal 9:16);
  - sambungan xfade+acrossfade --transisi detik (default 0,3);
    --transisi 0 = potong keras cut-on-impact, durasi total persis
    jumlah klip (format 12x10 dtk = 120,000 dtk);
  - loudnorm dua tahap terukur (ukur -> terapkan -> limiter ->
    ukur ulang file hasil): target -14 LUFS, gerbang final
    -16..-12 LUFS dan true peak <= -1 dBTP (tools/audio_gate.py);
    hasil di luar ambang = exit 1 dengan angka terukur, bukan
    diam-diam lolos. Matikan hanya dengan --tanpa-loudnorm;
  - watermark dua baris terkunci kanan bawah sepanjang film:
    "gasmelon" bold alpha 0,75 + kredit "https://situs-pemilik.example/"
    lebih kecil alpha 0,58, proporsional lebar frame
    (tools/watermark.py). --watermark/--kredit mengubah teksnya
    (--kredit berupa URL = baris kredit; berupa path file = kartu
    kredit akhir, perilaku lama), --tanpa-watermark mematikan;
  - --subtitle file.srt membakar subtitle safe-zone di atas blok
    watermark; --out-bersih PATH menulis versi tanpa watermark
    dalam perintah yang sama (--out = versi watermark), atau
    --out-watermark PATH bila --out ingin versi bersih;
  - --expect-duration DETIK menggagalkan (exit 1) bila durasi hasil
    meleset > 0,05 dtk;
  - kartu kredit akhir opsional (--kredit FILE / --kredit-teks),
    volume segmen dialog kunci dari suara ASLI generate tanpa
    dubbing (--dialog-keras MULAI:SELESAI:GAIN, boleh diulang),
    teks hook detik pertama (--hook-teks), keluaran ringan
    faststart (CRF 27) atau --kualitas penuh (CRF 20).

Hanya stdlib + ffmpeg/ffprobe. Contoh:
  python3 tools/rakit_episode.py klip01.mp4 ... klip12.mp4 \
      --format 4:5 --transisi 0 --expect-duration 120 \
      --subtitle subtitle-ep07.srt \
      --out film-watermark.mp4 --out-bersih film-bersih.mp4
  python3 tools/rakit_episode.py --folder batch2 --out ep.mp4 \
      --kredit-teks "PAHLAWAN|situs-pemilik.example|facebook.com/gasmelon"
"""
from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import audio_gate  # noqa: E402
import watermark as wm  # noqa: E402

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FORMAT_RES = {"4:5": (720, 900), "9:16": (720, 1280), "16:9": (1280, 720)}


def probe_duration(path: Path) -> float:
    p = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                        "format=duration", "-of", "csv=p=0", str(path)],
                       capture_output=True, text=True)
    if p.returncode != 0:
        raise SystemExit(f"ffprobe gagal untuk {path}: {p.stderr.strip()}")
    return float(p.stdout.strip())


def has_audio(path: Path) -> bool:
    p = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a",
                        "-show_entries", "stream=index", "-of", "csv=p=0",
                        str(path)], capture_output=True, text=True)
    return bool(p.stdout.strip())


def output_res(args) -> tuple[int, int]:
    if args.res:
        w, _, h = args.res.lower().partition("x")
        return int(w), int(h)
    if args.format:
        return FORMAT_RES[args.format]
    return (720, 1280) if args.vertikal else (1280, 720)


def drawtext(textfile: Path, size: int, color: str, x: str, y: str,
             extra: str = "") -> str:
    font = f"fontfile={FONT}:" if Path(FONT).exists() else ""
    return (f"drawtext={font}textfile={textfile}:fontsize={size}:"
            f"fontcolor={color}:shadowcolor=black@0.6:shadowx=2:shadowy=2:"
            f"x={x}:y={y}{extra}")


def subtitle_filter(srt_copy: Path, width: int, height: int,
                    with_watermark: bool) -> str:
    """Burn SRT safe-zone: di atas blok watermark, font proporsional."""
    # MarginV dalam satuan ASS (PlayRes bawaan libass 384x288 diskalakan
    # ke frame); blok watermark ~11% tinggi frame, tanpa watermark 4%.
    margin_v = round(288 * (0.13 if with_watermark else 0.05))
    font_size = max(12, round(20 * width / 720))
    style = (f"FontName=Noto Sans,FontSize={font_size},Bold=1,"
             f"PrimaryColour=&H00FFFFFF,OutlineColour=&H80000000,"
             f"BorderStyle=1,Outline=2,Shadow=1,Alignment=2,"
             f"MarginV={margin_v},MarginL=24,MarginR=24")
    path = str(srt_copy).replace("\\", "/").replace(":", "\\:")
    return f"subtitles=filename='{path}':force_style='{style}'"


def build_join(clips: list[Path], args, kredit_file: Path | None,
               tmp: Path, include_video: bool = True) -> tuple[list[str], float, int, int]:
    """Filter gabung klip -> [vjoin]/[ajoin] (belum watermark/loudnorm).

    Mengembalikan (potongan filter_complex, durasi perkiraan, w, h)
    beserta daftar input ffmpeg lewat args._inputs.
    """
    w, h = output_res(args)
    durs = [probe_duration(c) for c in clips]
    inputs: list[str] = []
    for c in clips:
        inputs += ["-i", str(c)]
    n = len(clips)
    kredit_idx = None
    if kredit_file:
        inputs += ["-i", str(kredit_file)]
        durs.append(probe_duration(kredit_file))
        kredit_idx = n
        n += 1
    elif args.kredit_teks:
        inputs += ["-f", "lavfi", "-t", f"{args.kredit_detik:g}",
                   "-i", f"color=c=black:s={w}x{h}:r=24",
                   "-f", "lavfi", "-t", f"{args.kredit_detik:g}",
                   "-i", "anullsrc=channel_layout=stereo:sample_rate=48000"]
        durs.append(args.kredit_detik)
        kredit_idx = n  # video di n, audio di n+1
        n += 1
    args._inputs = inputs

    fc: list[str] = []
    for i in range(n):
        if i == kredit_idx and args.kredit_teks and not kredit_file:
            tf = tmp / "kredit.txt"
            tf.write_text("\n".join(args.kredit_teks.split("|")),
                          encoding="utf-8")
            size = max(20, round(44 * w / 1280))
            if include_video:
                fc.append(f"[{i}:v]fps=24,scale={w}:{h},format=yuv420p,"
                          f"settb=AVTB,"
                          f"{drawtext(tf, size, 'white', '(w-text_w)/2', '(h-text_h)/2')},"
                          f"fade=t=in:st=0:d=0.5,"
                          f"fade=t=out:st={max(0.0, args.kredit_detik - 0.5):g}:d=0.5[v{i}]")
            fc.append(f"[{i + 1}:a]aresample=48000,"
                      f"aformat=sample_fmts=fltp:channel_layouts=stereo[a{i}]")
            continue
        # Skala memenuhi frame + crop tengah: rasio tidak pernah distorsi.
        if include_video:
            fc.append(f"[{i}:v]fps=24,scale={w}:{h}:"
                      f"force_original_aspect_ratio=increase,crop={w}:{h},"
                      f"format=yuv420p,settb=AVTB[v{i}]")
        src = clips[i] if i < len(clips) else kredit_file
        if src and has_audio(src):
            fc.append(f"[{i}:a]aresample=48000,"
                      f"aformat=sample_fmts=fltp:channel_layouts=stereo[a{i}]")
        else:
            fc.append(f"anullsrc=channel_layout=stereo:sample_rate=48000,"
                      f"atrim=0:{durs[i]:.3f},"
                      f"aformat=sample_fmts=fltp:channel_layouts=stereo[a{i}]")

    x = args.transisi
    if n == 1:
        if include_video:
            fc.append("[v0]null[vjoin]")
        fc.append("[a0]anull[ajoin]")
        total = durs[0]
    elif x <= 0:
        # Potong keras cut-on-impact: concat persis, tanpa overlap.
        if include_video:
            fc.append("".join(f"[v{i}]" for i in range(n))
                      + f"concat=n={n}:v=1:a=0[vjoin]")
        fc.append("".join(f"[a{i}]" for i in range(n))
                  + f"concat=n={n}:v=0:a=1[ajoin]")
        total = sum(durs)
    else:
        offset = durs[0] - x
        if include_video:
            prev = "v0"
            for i in range(1, n):
                out = "vjoin" if i == n - 1 else f"vx{i}"
                fc.append(f"[{prev}][v{i}]xfade=transition=fade:duration={x:g}:"
                          f"offset={offset:.3f}[{out}]")
                prev = out
                offset += durs[i] - x
        preva = "a0"
        for i in range(1, n):
            out = "ajoin" if i == n - 1 else f"ax{i}"
            fc.append(f"[{preva}][a{i}]acrossfade=d={x:g}:c1=tri:c2=tri[{out}]")
            preva = out
        total = sum(durs) - x * (n - 1)

    # Volume dialog kunci (suara asli) sebelum loudnorm.
    achain = "[ajoin]"
    for spec in args.dialog_keras or []:
        try:
            mulai, selesai, gain = (float(v) for v in spec.split(":"))
        except ValueError:
            raise SystemExit(
                f"--dialog-keras harus MULAI:SELESAI:GAIN, dapat: {spec}")
        achain += (f"volume='if(between(t,{mulai:g},{selesai:g}),"
                   f"{gain:g},1)':eval=frame,")
    if args.dialog_keras:
        achain += "alimiter=limit=0.89,"
    fc.append((achain.rstrip(",") if achain != "[ajoin]"
               else "[ajoin]anull") + "[aedit]")
    return fc, total, w, h


def render(clips, args, kredit_file, out: Path, with_watermark: bool,
           audio_filter: str | None, tmp: Path) -> float:
    fc, total, w, h = build_join(clips, args, kredit_file, tmp)
    vchain = "[vjoin]"
    parts = []
    if args.hook_teks:
        tf = tmp / "hook.txt"
        tf.write_text(args.hook_teks, encoding="utf-8")
        size = max(28, round((64 if h > w else 72) * w / 720))
        parts.append(drawtext(tf, size, "yellow", "(w-text_w)/2", "h*0.08",
                              extra=f":borderw=3:bordercolor=black:"
                                    f"enable='lt(t\\,{args.hook_detik:g})'"))
    if args.subtitle:
        srt_copy = tmp / "subtitle.srt"
        shutil.copyfile(args.subtitle, srt_copy)
        parts.append(subtitle_filter(srt_copy, w, h, with_watermark))
    if with_watermark:
        parts.extend(wm.watermark_filters(tmp, w, args.watermark,
                                          args.kredit_url))
    fc.append(vchain + (",".join(parts) if parts else "null") + "[vout]")
    fc.append("[aedit]" + (audio_filter or "anull") + "[aout]")

    cmd = ["ffmpeg", "-y", "-v", "error", "-nostdin", *args._inputs,
           "-filter_complex", ";".join(fc),
           "-map", "[vout]", "-map", "[aout]",
           "-c:v", "libx264", "-preset", "veryfast"]
    if args.kualitas == "penuh":
        cmd += ["-crf", "20"]
    else:
        cmd += ["-crf", "27", "-maxrate", "1800k", "-bufsize", "3600k"]
    cmd += ["-c:a", "aac", "-b:a", "192k", "-ar", "48000",
            "-movflags", "+faststart", str(out)]
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode != 0:
        raise SystemExit(f"ffmpeg gagal merakit {out}:\n{p.stderr[-2000:]}")
    return total


def measure_joined_audio(clips, args, kredit_file, tmp: Path) -> dict:
    """Tahap-1 loudnorm: ukur audio gabungan (tanpa render video)."""
    fc, _, _, _ = build_join(clips, args, kredit_file, tmp,
                             include_video=False)
    cmd = ["ffmpeg", "-hide_banner", "-nostdin", *args._inputs,
           "-filter_complex", ";".join(fc) + ";[aedit]loudnorm=print_format=json[aout]",
           "-map", "[aout]", "-f", "null", "-"]
    p = subprocess.run(cmd, capture_output=True, text=True)
    import json as _json
    import re as _re
    m = _re.search(r'\{\s*"input_i".*?\}', p.stderr, _re.S)
    return _json.loads(m.group(0)) if m else {}


def verify_output(out: Path, args, check_audio: bool) -> list[str]:
    """Verifikasi pasca-encode; kembalikan daftar kegagalan."""
    fails = []
    dur = probe_duration(out)
    if args.expect_duration is not None:
        diff = abs(dur - args.expect_duration)
        print(f"  durasi {out.name}: {dur:.3f} dtk "
              f"(ekspektasi {args.expect_duration:g}, selisih {diff:.3f})")
        if diff > 0.05:
            fails.append(f"{out.name}: durasi {dur:.3f} meleset "
                         f"{diff:.3f} dtk dari {args.expect_duration:g}")
    else:
        print(f"  durasi {out.name}: {dur:.3f} dtk")
    if check_audio:
        m = audio_gate.measure_loudness(out)
        gates = audio_gate.gate_audio(m["integrated_lufs"],
                                      m["true_peak_dbtp"], mode="final")
        print(f"  audio {out.name}: {m['integrated_lufs']} LUFS, "
              f"true peak {m['true_peak_dbtp']} dBTP")
        for g in gates:
            if g["status"] == audio_gate.GAGAL:
                fails.append(f"{out.name}: gerbang {g['gerbang']} GAGAL "
                             f"terukur {g['terukur']} (ambang {g['ambang']})")
    return fails


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        description="Rakit episode: format 4:5/9:16/16:9, transisi "
                    "(0=cut keras), loudnorm dua tahap, watermark dua "
                    "baris, subtitle burn, keluaran bersih+watermark.")
    ap.add_argument("klip", nargs="*", type=Path, help="file klip berurutan")
    ap.add_argument("--folder", type=Path, default=None,
                    help="folder berisi klip*.mp4 (diurutkan nama file)")
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--out-bersih", type=Path, default=None,
                    help="tulis juga versi tanpa watermark ke path ini "
                         "(--out = versi watermark)")
    ap.add_argument("--out-watermark", type=Path, default=None,
                    help="tulis versi watermark ke path ini "
                         "(--out = versi bersih)")
    ap.add_argument("--format", choices=sorted(FORMAT_RES), default=None,
                    help="4:5=720x900, 9:16=720x1280, 16:9=1280x720")
    ap.add_argument("--res", default=None, help="resolusi eksplisit WxH")
    ap.add_argument("--transisi", type=float, default=0.3,
                    help="durasi xfade/acrossfade antar-klip (default 0,3; "
                         "0 = potong keras cut-on-impact)")
    ap.add_argument("--expect-duration", type=float, default=None,
                    help="gagal bila durasi hasil meleset >0,05 dtk")
    ap.add_argument("--target-lufs", type=float,
                    default=audio_gate.TARGET_LUFS)
    ap.add_argument("--tanpa-loudnorm", action="store_true",
                    help="lewati loudnorm dua tahap + verifikasi audio final")
    ap.add_argument("--subtitle", type=Path, default=None,
                    help="file .srt dibakar safe-zone di atas watermark")
    ap.add_argument("--subtitle-auto", type=Path, default=None,
                    metavar="MANIFEST",
                    help="bangkitkan SRT dari dialog manifest (offset "
                         "10 dtk/klip) lalu bakar seperti --subtitle")
    ap.add_argument("--watermark", default=wm.MAIN_TEXT,
                    help=f"teks watermark bold (default {wm.MAIN_TEXT!r})")
    ap.add_argument("--kredit", default=None,
                    help="URL = baris kredit watermark; path file = kartu "
                         "kredit akhir (perilaku lama)")
    ap.add_argument("--kredit-url", default=None,
                    help=f"baris kredit watermark (default {wm.CREDIT_TEXT!r})")
    ap.add_argument("--kredit-teks", default=None,
                    help="buat kartu kredit teks, baris dipisah |")
    ap.add_argument("--kredit-detik", type=float, default=3.0)
    ap.add_argument("--dialog-keras", action="append", default=None,
                    metavar="MULAI:SELESAI:GAIN",
                    help="naikkan volume suara asli segmen dialog kunci "
                         "(timeline hasil akhir); boleh diulang")
    ap.add_argument("--tanpa-watermark", action="store_true")
    ap.add_argument("--vertikal", action="store_true",
                    help="keluaran 9:16 720x1280 crop tengah (lama)")
    ap.add_argument("--hook-teks", default=None, help="teks hook besar di awal")
    ap.add_argument("--hook-detik", type=float, default=2.0)
    ap.add_argument("--kualitas", choices=["ringan", "penuh"], default="ringan")
    args = ap.parse_args(argv)

    # --kredit URL vs file kartu kredit (kompatibilitas CLI lama).
    kredit_file = None
    if args.kredit_url is None:
        args.kredit_url = wm.CREDIT_TEXT
    if args.kredit:
        if args.kredit.startswith(("http://", "https://")):
            args.kredit_url = args.kredit
        else:
            kredit_file = Path(args.kredit)
    if args.tanpa_watermark:
        args.kredit_url = None

    if args.subtitle_auto and not args.subtitle:
        import json as _j
        _m = _j.loads(args.subtitle_auto.read_text(encoding="utf-8"))
        def _ts(t):
            return (f"{int(t//3600):02d}:{int(t%3600//60):02d}:"
                    f"{t%60:06.3f}").replace(".", ",")
        _lines, _n = [], 0
        for _ci, _clip in enumerate(_m.get("clips", [])):
            for _beat in _clip.get("beats", []) or []:
                for _l in _beat.get("dialogue", []) or []:
                    _n += 1
                    _off = _ci * 10.0
                    _lines.append(f"{_n}\n{_ts(_off+float(_l.get('start_sec',0)))}"
                                  f" --> {_ts(_off+float(_l.get('end_sec',0)))}\n"
                                  f"{_l.get('text','')}\n")
        args.subtitle = args.out.with_suffix(".auto.srt")
        args.subtitle.parent.mkdir(parents=True, exist_ok=True)
        args.subtitle.write_text("\n".join(_lines), encoding="utf-8")
        print(f"Subtitle otomatis: {args.subtitle} ({_n} baris)")
    clips = list(args.klip)
    if args.folder:
        clips += sorted(args.folder.glob("klip*.mp4"))
    if not clips:
        print("Tidak ada klip: beri file klip atau --folder.", file=sys.stderr)
        return 2
    for c in clips + ([kredit_file] if kredit_file else []) \
            + ([args.subtitle] if args.subtitle else []):
        if not c.is_file():
            print(f"File tidak ditemukan: {c}", file=sys.stderr)
            return 2
    if kredit_file and args.kredit_teks:
        print("Pilih --kredit FILE atau --kredit-teks, bukan keduanya.",
              file=sys.stderr)
        return 2
    if args.transisi < 0:
        print("--transisi tidak boleh negatif.", file=sys.stderr)
        return 2

    # Rencana keluaran: (path, pakai_watermark).
    outputs: list[tuple[Path, bool]] = []
    if args.out_watermark:
        outputs.append((args.out, False))
        outputs.append((args.out_watermark, True))
    elif args.out_bersih:
        outputs.append((args.out, not args.tanpa_watermark))
        outputs.append((args.out_bersih, False))
    else:
        outputs.append((args.out, not args.tanpa_watermark))

    with tempfile.TemporaryDirectory(prefix="rakit-episode-") as td:
        tmp = Path(td)
        audio_filter = None
        if not args.tanpa_loudnorm:
            measured = measure_joined_audio(clips, args, kredit_file, tmp)
            if audio_gate._finite(measured.get("input_i")) is None:
                print("PERINGATAN: audio gabungan tidak terukur loudness "
                      "(sunyi?); loudnorm dilewati, verifikasi audio "
                      "final tetap jalan.")
            else:
                print(f"Loudnorm tahap-1: {measured['input_i']} LUFS, "
                      f"TP {measured['input_tp']} dBTP -> target "
                      f"{args.target_lufs:g} LUFS")
                audio_filter = audio_gate.loudnorm_filter(
                    measured, target_lufs=args.target_lufs)
        w, h = output_res(args)
        for out, with_wm in outputs:
            total = render(clips, args, kredit_file, out, with_wm,
                           audio_filter, tmp)
            print(f"Merakit {len(clips)} klip -> {out} ({w}x{h}, "
                  f"perkiraan {total:.2f} dtk, transisi "
                  f"{args.transisi:g} dtk, watermark="
                  f"{'ya' if with_wm else 'tidak'})")

    fails: list[str] = []
    for out, _ in outputs:
        fails.extend(verify_output(out, args,
                                   check_audio=not args.tanpa_loudnorm))
        print(f"Selesai: {out} {out.stat().st_size / 1e6:.1f} MB")
    if fails:
        for f in fails:
            print(f"GAGAL VERIFIKASI: {f}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
