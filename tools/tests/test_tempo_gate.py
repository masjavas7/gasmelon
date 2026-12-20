#!/usr/bin/env python3
"""Test gerbang tempo gerak aksi (skill tempo-gerak-aksi).

Manifest sintetis minimal: yang diasertakan adalah error tempo
spesifik tiap mutasi, bukan ketiadaan error lain.

Jalankan: python3 -m unittest discover -s tools/tests -v
"""
import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from manifest_lib import check_manifest  # noqa: E402


def seg(start, end, **kw):
    base = {
        "start_sec": start, "end_sec": end,
        "action": "tokoh meluncur melintasi frame",
        "speed": "sangat_cepat", "camera": "tracking rendah",
        "scale": "medium-full", "impact": False, "hold": False,
        "pose_in": "terlempar miring", "pose_out": "mendarat jongkok",
    }
    base.update(kw)
    return base


def tempo_sah():
    return {"segments": [
        seg(0, 2, impact=True),
        seg(2, 5, action="pergulatan dekat", speed="cepat",
            camera="orbit", scale="medium"),
        seg(5, 7, action="jatuh dari ketinggian",
            camera="top-down mengikuti", scale="aerial"),
        seg(7, 9, action="tabrakan debu dan puing", impact=True,
            camera="pan mengikuti", scale="wide"),
        seg(9, 10, action="menahan pose mengumpulkan tenaga",
            speed="lambat", camera="push pelan", scale="medium",
            hold=True),
    ]}


def manifest(tempo=None, mode="tempur", **project):
    clip = {
        "clip_id": "C01", "duration_sec": 10, "function": "aksi",
        "status": "planned", "attempts": [], "mode": mode,
        "asset_refs": ["C01"], "depends_on": [],
        "state_in": {"pos": "kiri"}, "state_out": {"pos": "kanan"},
        "beats": [],
    }
    if tempo is not None:
        clip["tempo"] = tempo
    base = {
        "title": "UJI TEMPO", "style_lock": "grain halus.",
        "format": {"aspect_ratio": "9:16", "clip_duration_sec": 10,
                   "language": "id-ID"},
        "capability": {"max_prompt_chars": 3800},
        "negative_lock": ["no text"],
        "genre": "tempur", "tempo_gate": True,
    }
    base.update(project)
    return {
        "project": base,
        "assets": {"C01": {"type": "character", "name": "Tokoh",
                           "passport": "wajah dan kostum terkunci"}},
        "clips": [clip],
    }


def tempo_errors(m):
    errors, _warnings = check_manifest(m)
    return [e for e in errors if "tempo" in e.lower()
            or "dampak" in e.lower() or "hold" in e.lower()
            or "kamera diam" in e.lower()]


class TestTempoGate(unittest.TestCase):
    def test_tempo_sah_tanpa_error_tempo(self):
        self.assertEqual(tempo_errors(manifest(tempo_sah())), [])

    def test_tempo_hilang_di_klip_aksi_gagal(self):
        self.assertTrue(tempo_errors(manifest(None)))

    def test_klip_dialog_tanpa_tempo_boleh(self):
        self.assertEqual(
            tempo_errors(manifest(None, mode="dialog")), [])

    def test_hold_molor_gagal(self):
        tempo = tempo_sah()
        tempo["segments"][-1]["start_sec"] = 6
        tempo["segments"][-2]["end_sec"] = 6
        self.assertTrue(any("hold" in e
                            for e in tempo_errors(manifest(tempo))))

    def test_segmen_panjang_tanpa_ganti_skala_gagal(self):
        tempo = {"segments": [seg(0, 10, impact=True)]}
        errors = tempo_errors(manifest(tempo))
        self.assertTrue(any("tanpa" in e and "skala" in e
                            for e in errors), errors)

    def test_kamera_diam_gagal(self):
        tempo = tempo_sah()
        tempo["segments"][0]["camera"] = "diam"
        self.assertTrue(any("kamera diam" in e
                            for e in tempo_errors(manifest(tempo))))

    def test_dampak_kurang_gagal(self):
        tempo = tempo_sah()
        for s in tempo["segments"]:
            s["impact"] = False
        self.assertTrue(any("dampak" in e
                            for e in tempo_errors(manifest(tempo))))

    def test_celah_tempo_gagal(self):
        tempo = tempo_sah()
        tempo["segments"][1]["start_sec"] = 3
        self.assertTrue(any("celah" in e
                            for e in tempo_errors(manifest(tempo))))

    def test_tanpa_gate_hanya_peringatan(self):
        m = manifest(None, tempo_gate=False)
        errors, warnings = check_manifest(m)
        self.assertEqual([e for e in errors if "tempo" in e], [])
        self.assertTrue(any("tempo_gate" in w for w in warnings))


if __name__ == "__main__":
    unittest.main()
