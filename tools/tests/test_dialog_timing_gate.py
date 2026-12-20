#!/usr/bin/env python3
"""Anggaran timing dialog 10 detik (kalibrasi pilot 2026-12-20).

Bukti owner: pilot folklore Omni Flash 10,03 dtk, 3 baris dialog
tersampaikan utuh. Batas bukan angka kaku 2 baris: 3 baris pendek
sah bila estimator+reaksi muat jendela; kepanjangan, menimpa
kontak, dan tidak face-to-face ditolak.
"""
import copy
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from manifest_lib import check_manifest, estimate_speech  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent.parent
FOLKLORE = ROOT / "examples" / "contoh-manifest-folklore-epik.json"


def base():
    return json.loads(FOLKLORE.read_text(encoding="utf-8"))


def errors_of(m):
    return check_manifest(m, manifest_path=str(FOLKLORE))[0]


class TestDialogTimingGate(unittest.TestCase):
    def test_tiga_baris_pilot_lolos(self):
        self.assertEqual(errors_of(base()), [])

    def test_estimator_terkalibrasi_pilot(self):
        # 10/16/14 suku kata; estimasi+0,3 reaksi muat jendela
        # 2,5 / 3,2 / 3,3 dtk pada contoh folklore.
        cases = [("Mbah! Sawah kami jangan diinjak!", "teriak", 10, 2.5),
                 ("Aku tidak merusak. Aku menjaga sawah ini.",
                  "tegas", 16, 3.2),
                 ("Kau... Mbah Wiryo yang diceritakan Bapak dulu?",
                  "emosional", 14, 3.3)]
        for text, delivery, syllables, window in cases:
            est = estimate_speech(text, delivery)
            self.assertEqual(est["syllables"], syllables, est)
            self.assertLessEqual(est["seconds"] + 0.3, window, est)

    def test_tiga_baris_kepanjangan_ditolak(self):
        m = base()
        line = m["clips"][0]["beats"][1]["dialogue"][0]
        line["text"] = ("Aku tidak akan pernah merusak sawah desa "
                        "ini selamanya")
        errors = errors_of(m)
        self.assertTrue(any("3 baris dialog wajib pendek" in e
                            or "melebihi jendela" in e
                            for e in errors), errors)

    def test_dialog_menimpa_kontak_ditolak(self):
        m = base()
        m["clips"][0]["beats"][0]["contact_at_sec"] = [2.0]
        m["clips"][0]["beats"][0]["exchanges"] = 1
        errors = errors_of(m)
        self.assertTrue(any("menimpa kontak" in e for e in errors),
                        errors)

    def test_tidak_face_to_face_ditolak(self):
        m = base()
        m["clips"][0]["beats"][0]["dialogue"][0]["face_to_face"] = False
        errors = errors_of(m)
        self.assertTrue(any("face_to_face wajib true" in e
                            for e in errors), errors)

    def test_empat_baris_ditolak(self):
        m = base()
        extra = copy.deepcopy(
            m["clips"][0]["beats"][2]["dialogue"][0])
        extra["line_id"] = "d4"
        extra["text"] = "Kami percaya."
        m["clips"][0]["beats"][2]["dialogue"].append(extra)
        errors = errors_of(m)
        self.assertTrue(any("maks 3" in e for e in errors), errors)


if __name__ == "__main__":
    unittest.main()
