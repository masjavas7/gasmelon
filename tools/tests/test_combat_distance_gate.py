"""Uji gerbang jarak tempur J0-J4 (2026-12-20).

Wajib berbentuk unittest.TestCase: CI menjalankan
`python3 -m unittest discover -s tools/tests`, fungsi pytest-style
tanpa TestCase tidak akan terkoleksi dan gerbang tidak teruji.
"""
import copy
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from manifest_lib import check_manifest  # noqa: E402

BASE = json.loads((Path(__file__).resolve().parents[2]
                   / "examples/contoh-manifest-tempur.json")
                  .read_text())


def errors_of(manifest):
    errors, _ = check_manifest(manifest)
    return [e for e in errors if "combat_distance" in e
            or "jarak" in e]


class TestCombatDistanceGate(unittest.TestCase):
    def test_manifest_contoh_lolos_jarak_tempur(self):
        self.assertEqual(errors_of(copy.deepcopy(BASE)), [])

    def test_jarak_rapat_tanpa_penanda_gagal(self):
        m = copy.deepcopy(BASE)
        m["clips"][0]["combat_distance"] = {
            "in": "J1", "out": "J1", "tension_marker": "santai"}
        self.assertTrue(errors_of(m))

    def test_perubahan_jarak_tanpa_sebab_gagal(self):
        m = copy.deepcopy(BASE)
        m["clips"][0]["combat_distance"] = {
            "in": "J3", "out": "J1", "tension_marker": "kontak"}
        self.assertTrue(errors_of(m))

    def test_field_hilang_saat_gate_menyala_gagal(self):
        # Semua mode tempur resmi wajib field ini saat gate menyala,
        # bukan hanya mode bernama "tempur".
        for mode in ("tempur", "duel", "cepat", "keroyokan",
                     "blockbuster", "gang", "fight"):
            with self.subTest(mode=mode):
                m = copy.deepcopy(BASE)
                m["project"]["combat_distance_gate"] = True
                m["clips"][0]["mode"] = mode
                m["clips"][0].pop("combat_distance", None)
                self.assertTrue(errors_of(m), mode)

    def test_klip_bukan_objek_error_bukan_crash(self):
        errors, _ = check_manifest(
            {"project": {}, "assets": {}, "clips": ["x"]})
        self.assertTrue(any("bukan objek" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
