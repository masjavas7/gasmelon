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
        "altitude": "udara",
    }
    base.update(kw)
    return base


def tempo_sah():
    # DIALOG KILAT v1.11.0: >=4 dampak, segmen dialog
    # sangat_cepat ber-impact, hold maks 1,5 dtk.
    return {"segments": [
        seg(0, 2, impact=True),
        seg(2, 4, action="pergulatan dekat dialog kilat",
            camera="orbit cepat", scale="medium", impact=True),
        seg(4, 6, action="jatuh dari ketinggian dialog kilat",
            camera="top-down mengikuti cepat", scale="aerial",
            impact=True),
        seg(6, 8, action="tabrakan debu dan puing", impact=True,
            camera="pan mengikuti cepat", scale="wide"),
        seg(8, 9, action="serangan penutup", impact=True,
            camera="tracking cepat", scale="medium-wide"),
        seg(9, 10, action="menahan pose mengumpulkan tenaga",
            speed="lambat", camera="push cepat", scale="medium",
            hold=True, altitude="tanah"),
    ]}


def beats_kontak(dialogue=None):
    # 7 kontak terbaca (6-9) di luar jendela dialog 5-7 dtk.
    return [{
        "id": "B1", "start_sec": 0, "end_sec": 10,
        "function": "tempur", "framing": "medium-wide",
        "camera": "orbit cepat", "action": "rantai kontak kilat",
        "exchanges": 1,
        "contact_at_sec": [0.3, 0.8, 1.3, 1.8, 7.4, 7.9, 8.4],
        "dialogue": dialogue or [],
    }]


def manifest(tempo=None, mode="tempur", **project):
    clip = {
        "clip_id": "C01", "duration_sec": 10, "function": "aksi",
        "status": "planned", "attempts": [], "mode": mode,
        "asset_refs": ["C01"], "depends_on": [],
        "state_in": {"pos": "kiri"}, "state_out": {"pos": "kanan"},
        "beats": beats_kontak(),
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
            or "kamera diam" in e.lower() or "bark" in e.lower()
            or "bergerak" in e.lower() or "J3/J4" in e
            or "kontak" in e.lower() or "delivery" in e.lower()
            or "udara" in e.lower() or "altitude" in e.lower()
            or "mengitari tanah" in e.lower()]


class TestTempoGate(unittest.TestCase):
    def test_tempo_sah_tanpa_error_tempo(self):
        self.assertEqual(tempo_errors(manifest(tempo_sah())), [])

    def test_tempo_hilang_di_klip_aksi_gagal(self):
        self.assertTrue(tempo_errors(manifest(None)))

    def test_klip_dialog_tanpa_tempo_boleh(self):
        self.assertEqual(
            tempo_errors(manifest(None, mode="dialog")), [])

    def test_hold_molor_gagal(self):
        # Hold 2 dtk tanpa silence_story_beat: gagal (>1,5).
        tempo = tempo_sah()
        tempo["segments"][-1]["start_sec"] = 8
        tempo["segments"][-2]["end_sec"] = 8
        self.assertTrue(any("hold" in e
                            for e in tempo_errors(manifest(tempo))))

    def test_hold_keheningan_cerita_boleh_3_dtk(self):
        tempo = tempo_sah()
        tempo["segments"] = tempo["segments"][:-2] + [
            seg(8, 10, action="keheningan cerita tertulis",
                speed="lambat", camera="orbit cepat",
                scale="medium", hold=True,
                silence_story_beat=True)]
        self.assertEqual(
            [e for e in tempo_errors(manifest(tempo))
             if "hold" in e], [])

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
        # 3 dampak < minimum 4 dialog kilat: gagal.
        tempo = tempo_sah()
        for s in tempo["segments"][:2]:
            s["impact"] = False
        self.assertTrue(any("dampak" in e
                            for e in tempo_errors(manifest(tempo))))

    def test_celah_tempo_gagal(self):
        tempo = tempo_sah()
        tempo["segments"][1]["start_sec"] = 3
        self.assertTrue(any("celah" in e
                            for e in tempo_errors(manifest(tempo))))

    def _manifest_dialog(self, line):
        m = manifest(tempo_sah())
        m["assets"]["C02"] = {"type": "character", "name": "Lawan",
                              "passport": "wajah dan kostum terkunci"}
        clip = m["clips"][0]
        clip["asset_refs"] = ["C01", "C02"]
        clip["beats"] = beats_kontak(dialogue=[line])
        return m

    def _line(self, **kw):
        line = {
            "line_id": "L1", "speaker_id": "C01",
            "text": "Aku tidak lari, aku mengukurmu",
            "language": "id-ID", "delivery": "cepat",
            "trigger": "lawan mengejek", "target_id": "C02",
            "effect": "lawan menyerang", "target_visible": True,
            "eyeline": "ke lawan", "start_sec": 5.0, "end_sec": 7.0,
            "kind": "dialog", "motion": "mengitari",
            "moving_elements": ["pembicara", "lawan", "kamera"],
            "camera_motion": "orbit cepat mengikuti", "distance": "J3",
        }
        line.update(kw)
        return line

    def test_dialog_bergerak_sah(self):
        errors = tempo_errors(self._manifest_dialog(self._line()))
        self.assertEqual(
            [e for e in errors if "bergerak" in e or "bark" in e], [])

    def test_dialog_diam_gagal(self):
        line = self._line(motion="diam",
                          moving_elements=["kamera"])
        errors = tempo_errors(self._manifest_dialog(line))
        self.assertTrue(any("bergerak" in e for e in errors), errors)

    def test_bark_kontak_sah_dan_bukan_turn(self):
        line = self._line(text="Lepas sekarang!", kind="bark",
                          motion="grapple", distance="J0",
                          start_sec=2.0, end_sec=3.0)
        errors = tempo_errors(self._manifest_dialog(line))
        self.assertEqual(
            [e for e in errors if "bark" in e or "bergerak" in e], [])

    def test_bark_panjang_gagal(self):
        line = self._line(text="Lepas tanganku sekarang juga kawan",
                          kind="bark", motion="grapple",
                          distance="J0", start_sec=2.0, end_sec=4.0)
        errors = tempo_errors(self._manifest_dialog(line))
        self.assertTrue(any("bark" in e for e in errors), errors)

    def test_dialog_penuh_jarak_rapat_gagal(self):
        line = self._line(distance="J1")
        errors = tempo_errors(self._manifest_dialog(line))
        self.assertTrue(any("J3/J4" in e for e in errors), errors)

    def test_segmen_dialog_tanpa_impact_gagal(self):
        m = self._manifest_dialog(self._line())
        for s in m["clips"][0]["tempo"]["segments"]:
            if s["start_sec"] < 7 and s["end_sec"] > 5:
                s["impact"] = False
        errors = tempo_errors(m)
        self.assertTrue(any("tanpa impact" in e for e in errors),
                        errors)

    def test_segmen_dialog_speed_cepat_gagal(self):
        m = self._manifest_dialog(self._line())
        for s in m["clips"][0]["tempo"]["segments"]:
            if s["start_sec"] < 7 and s["end_sec"] > 5:
                s["speed"] = "cepat"
        errors = tempo_errors(m)
        self.assertTrue(any("sangat_cepat" in e for e in errors),
                        errors)

    def test_delivery_dialog_lambat_gagal(self):
        line = self._line(delivery="normal")
        errors = tempo_errors(self._manifest_dialog(line))
        self.assertTrue(any("delivery" in e for e in errors),
                        errors)

    def test_kamera_dialog_pelan_gagal(self):
        line = self._line(camera_motion="orbit sangat pelan")
        errors = tempo_errors(self._manifest_dialog(line))
        self.assertTrue(any("tidak boleh pelan" in e
                            for e in errors), errors)

    def test_kontak_kurang_dari_6_gagal(self):
        m = manifest(tempo_sah())
        m["clips"][0]["beats"][0]["contact_at_sec"] = [0.3, 0.8]
        errors = tempo_errors(m)
        self.assertTrue(any("kontak tempo" in e for e in errors),
                        errors)

    def test_render_memuat_tempo_kilat(self):
        from manifest_lib import render_clip
        m = self._manifest_dialog(self._line())
        prompt = render_clip(m, m["clips"][0])
        self.assertIn("TEMPO KILAT", prompt)
        self.assertIn("dialogue rides aerial", prompt)
        self.assertIn("TEMPUR UDARA", prompt)
        self.assertIn("@udara", prompt)

    def test_segmen_udara_kurang_gagal(self):
        tempo = tempo_sah()
        for s in tempo["segments"]:
            s["altitude"] = "tanah"
        errors = tempo_errors(manifest(tempo))
        self.assertTrue(any("segmen udara" in e for e in errors),
                        errors)

    def test_altitude_hilang_gagal(self):
        tempo = tempo_sah()
        del tempo["segments"][0]["altitude"]
        errors = tempo_errors(manifest(tempo))
        self.assertTrue(any("altitude wajib" in e for e in errors),
                        errors)

    def test_mengitari_tanah_berlebihan_gagal(self):
        tempo = tempo_sah()
        for s in tempo["segments"][:2]:
            s["altitude"] = "tanah"
            s["action"] = "mengitari lawan di tanah"
        errors = tempo_errors(manifest(tempo))
        self.assertTrue(any("mengitari tanah" in e
                            for e in errors), errors)

    def test_dialog_tanpa_udara_gagal(self):
        m = self._manifest_dialog(self._line())
        for s in m["clips"][0]["tempo"]["segments"]:
            if s["start_sec"] < 7 and s["end_sec"] > 5:
                s["altitude"] = "tanah"
        errors = tempo_errors(m)
        self.assertTrue(any("tanpa gerak udara" in e
                            for e in errors), errors)

    def test_tanpa_gate_hanya_peringatan(self):
        m = manifest(None, tempo_gate=False)
        errors, warnings = check_manifest(m)
        self.assertEqual([e for e in errors if "tempo" in e], [])
        self.assertTrue(any("tempo_gate" in w for w in warnings))


if __name__ == "__main__":
    unittest.main()
