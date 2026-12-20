"""Gate VFX realism + dialog-tempur simultan (v1.17.0).

Vonis pemilik 2026-12-20: pilot komedi/anime efek tempelan
game/kartun; dialog jangan menghentikan aksi tempur.
"""
import copy
import json
import unittest
from pathlib import Path

import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from manifest_lib import check_manifest

ROOT = Path(__file__).resolve().parents[2]


def load(name):
    return json.loads((ROOT / "examples" /
                       f"contoh-manifest-{name}.json").read_text())


class TestVfxRealismGate(unittest.TestCase):
    def test_contoh_komedi_anime_superhero_lolos(self):
        for name in ("komedi-laga", "anime-laga", "superhero"):
            errors, _ = check_manifest(load(name))
            self.assertEqual(errors, [], name)

    def test_tanpa_vfx_realism_ditolak(self):
        m = load("komedi-laga")
        del m["clips"][0]["vfx_realism"]
        errors, _ = check_manifest(m)
        self.assertTrue(any("vfx_realism" in e for e in errors))

    def test_interaksi_fisik_hilang_ditolak(self):
        m = load("anime-laga")
        m["clips"][0]["vfx_realism"]["light_interaction"] = False
        errors, _ = check_manifest(m)
        self.assertTrue(any("light_interaction" in e
                            for e in errors))

    def test_beat_dialog_diam_ditolak(self):
        m = load("komedi-laga")
        m["clips"][0]["beats"][0]["action_continues"] = False
        errors, _ = check_manifest(m)
        self.assertTrue(any("action_continues" in e
                            for e in errors))

    def test_dialog_menghentikan_tempur_ditolak(self):
        m = load("anime-laga")
        m["clips"][0]["combat_dialogue_continuous"] = False
        errors, _ = check_manifest(m)
        self.assertTrue(any("combat_dialogue_continuous" in e
                            for e in errors))

    def test_kontak_menimpa_dialog_ditolak(self):
        m = load("komedi-laga")
        m["clips"][0]["beats"][0]["contact_at_sec"] = [2.0]
        errors, _ = check_manifest(m)
        self.assertTrue(any("menimpa" in e for e in errors))

    def test_kontak_kurang_ditolak(self):
        m = load("anime-laga")
        for b in m["clips"][0]["beats"]:
            b["contact_at_sec"] = b["contact_at_sec"][:1]
        m["clips"][0]["beats"][2]["contact_at_sec"] = []
        errors, _ = check_manifest(m)
        self.assertTrue(any("di bawah 4" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
