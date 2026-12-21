#!/usr/bin/env python3
"""Regresi v1.19: narator+dialog asli, approval, subtitle, dll."""
import copy
import json
import math
import struct
import sys
import tempfile
import unittest
import wave
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from manifest_lib import check_manifest, stage_verdict  # noqa: E402
import audio_gate  # noqa: E402
import subtitle_berjalan  # noqa: E402
import bersih_versi  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent.parent
EXAMPLE = ROOT / "examples" / "contoh-manifest-narasi-led.json"


def manifest():
    return json.loads(EXAMPLE.read_text(encoding="utf-8"))


class NaratorDialogAsliTest(unittest.TestCase):
    def test_contoh_narasi_led_plan_valid(self):
        errors, _ = check_manifest(manifest())
        self.assertEqual(errors, [])
        self.assertEqual(stage_verdict("plan", []), "PLAN_VALID")
        self.assertEqual(stage_verdict("pilot", []),
                         "READY_TO_GENERATE")
        self.assertEqual(stage_verdict("final", []),
                         "READY_TO_RELEASE")

    def test_dialog_asli_dihapus_error(self):
        m = manifest()
        m["clips"][0]["audio_map"] = [
            {"start_s": 0, "end_s": 10, "lane": "narator"}]
        errors, _ = check_manifest(m)
        self.assertTrue(any("dialog asli" in e for e in errors))

    def test_narator_tumpang_tindih_dialog_error(self):
        m = manifest()
        m["clips"][0]["audio_map"][0]["end_s"] = 2
        errors, _ = check_manifest(m)
        self.assertTrue(any("tumpang tindih" in e for e in errors))

    def test_approval_tanpa_verdict_event_error(self):
        m = manifest()
        m["clips"][0]["first_frame"] = {
            "status": "approved", "approved_by": "pemilik",
            "approved_at": "2026-12-21", "keyframe_file": "k.webp"}
        errors, _ = check_manifest(m)
        self.assertTrue(any("verdict_event" in e for e in errors))
        m["clips"][0]["first_frame"]["verdict_event"] = {
            "by": "pemilik", "at": "2026-12-21", "scope": "K01",
            "hash_yang_disetujui": "a" * 64,
            "kutipan_vonis": "lolos", "kanal": "chat"}
        errors, _ = check_manifest(m)
        self.assertFalse(any("verdict_event" in e for e in errors))

    def test_voice_casting_dan_pitch_robot_error(self):
        m = manifest()
        m["project"]["narrator"]["casting"]["kandidat"] = 1
        m["project"]["narrator"]["pitch_shift_pct"] = -20
        errors, _ = check_manifest(m)
        self.assertTrue(any("voice_casting" in e for e in errors))
        self.assertTrue(any("pitch_shift" in e for e in errors))

    def test_subtitle_interpolasi_tidak_bisa_final(self):
        m = manifest()
        m["project"]["subtitle_profile"]["timing_sumber"] = \
            "interpolasi_draft"
        errors, _ = check_manifest(m, stage="final")
        self.assertTrue(any("interpolasi" in e for e in errors))
        with self.assertRaises(ValueError):
            subtitle_berjalan.build_ass(manifest(), final=True) \
                if False else subtitle_berjalan.build_ass(
                    {**manifest(), "clips": [{
                        **manifest()["clips"][0],
                        "beats": [{"dialogue": [{
                            "text": "Bumi dijaga",
                            "start_sec": 1, "end_sec": 2}]}]}]},
                    final=True)

    def test_subtitle_satu_kata_aktif_center_vertikal(self):
        ass = subtitle_berjalan.build_ass(manifest())
        self.assertIn("PlayResX: 720", ass)
        self.assertIn("PlayResY: 1280", ass)
        self.assertIn("\\1c&H00FFFF00}BUMI", ass)
        self.assertIn("60,60,", ass)

    def test_deliverable_discovery_bukan_primary(self):
        m = manifest()
        m["project"]["deliverables"][0]["primary"] = False
        m["project"]["deliverables"][1]["primary"] = True
        errors, _ = check_manifest(m)
        self.assertTrue(any("primary" in e for e in errors))

    def test_lisensi_dan_sakral(self):
        m = manifest()
        m["project"]["music_bible"] = {"sumber": "stok"}
        m["project"]["konten_sakral"] = {
            "utuh": True, "tts": True, "posisi": "di_bawah_narasi"}
        errors, _ = check_manifest(m)
        self.assertTrue(any("lisensi" in e for e in errors))
        self.assertTrue(any("konten_sakral" in e for e in errors))

    def test_posting_tautan_dan_genre(self):
        m = manifest()
        m["project"]["posting"][0]["caption_final"] = "alien menyerang"
        errors, _ = check_manifest(m)
        self.assertTrue(any("tautan" in e for e in errors))
        self.assertTrue(any("kata kunci" in e for e in errors))

    def test_registry_dua_selected_error(self):
        m = manifest()
        m["project"]["registry_selected"].append(
            copy.deepcopy(m["project"]["registry_selected"][0]))
        errors, _ = check_manifest(m)
        self.assertTrue(any("selected" in e for e in errors))

    def test_beat_duplikat_dan_skala_closeup(self):
        m = manifest()
        clip2 = copy.deepcopy(m["clips"][0])
        clip2["clip_id"] = "K02"
        clip2["beats"][0]["framing"] = "close-up"
        clip2["beats"][0]["scale_pct"] = 30
        m["clips"].append(clip2)
        errors, _ = check_manifest(m)
        self.assertTrue(any("duplikat" in e for e in errors))
        self.assertTrue(any("close-up" in e for e in errors))

    def test_korelasi_waveform(self):
        with tempfile.TemporaryDirectory() as tmp:
            paths = []
            for name, gain in (("ref.wav", 1000), ("out.wav", 500)):
                path = Path(tmp) / name
                with wave.open(str(path), "wb") as fh:
                    fh.setnchannels(1); fh.setsampwidth(2)
                    fh.setframerate(8000)
                    fh.writeframes(b"".join(
                        struct.pack("<h", int(gain * math.sin(i / 10)))
                        for i in range(800)))
                paths.append(path)
            self.assertGreater(
                audio_gate.waveform_correlation(*paths), 0.99)

    def test_bersih_versi_laporan(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            (base / "terpilih.mp4").write_bytes(b"x")
            (base / "lama.mp4").write_bytes(b"x")
            m = {"project": {"registry_selected": [{
                "id": "K01", "file": "terpilih.mp4",
                "sha256": "a" * 64, "selected": True}]}}
            self.assertEqual(bersih_versi.unregistered(m, base),
                             ["lama.mp4"])


if __name__ == "__main__":
    unittest.main()
