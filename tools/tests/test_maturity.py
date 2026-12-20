#!/usr/bin/env python3
"""Test paket kematangan produksi 2026-12-19 (riset 49 repo)."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from manifest_lib import check_manifest  # noqa: E402
from test_ensemble_gate import manifest_sah  # noqa: E402
import dry_run  # noqa: E402


def errors(m):
    return check_manifest(m)[0]


class TestMaturity(unittest.TestCase):
    def test_shot_hilang_gagal(self):
        m = manifest_sah()
        del m["clips"][0]["shot"]
        self.assertTrue(any("shot kosong" in e for e in errors(m)))

    def test_slot_identity_tidak_cocok_gagal(self):
        m = manifest_sah()
        m["clips"][0]["reference_slots"] = m["clips"][0][
            "reference_slots"][:1]
        self.assertTrue(any("slot identity" in e
                            for e in errors(m)))

    def test_tanpa_separasi_spasial_gagal(self):
        m = manifest_sah()
        m["clips"][1]["spatial_separation"] = "dekat"
        self.assertTrue(any("spatial_separation" in e
                            for e in errors(m)))

    def test_veo_10_detik_ditolak(self):
        m = manifest_sah()
        m["project"]["generator_profile"] = "veo"
        self.assertTrue(any("durasi native veo" in e
                            for e in errors(m)))

    def test_tiga_gagal_sekelas_wajib_replan(self):
        m = manifest_sah()
        m["project"]["take_ledger"] = [
            {"clip_id": "K06", "attempt": i, "verdict": "fail",
             "failure_class": "amalgamation"} for i in range(3)]
        self.assertTrue(any("rencanakan ulang" in e
                            for e in errors(m)))

    def test_dry_run_contoh_siap(self):
        contoh = (Path(__file__).resolve().parent.parent.parent
                  / "examples" / "contoh-manifest-ensemble.json")
        result = dry_run.dry_run(str(contoh))
        self.assertTrue(result["ready_for_pilot"], result)
        self.assertEqual(len(result["placeholder_ledger"]), 2)



class TestAnimaticAss(unittest.TestCase):
    def test_ass_dialog_terjadwal(self):
        import tempfile
        import animatic
        from test_ensemble_gate import manifest_sah
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "a.ass"
            total = animatic.build_ass(manifest_sah(), path)
            text = path.read_text(encoding="utf-8")
        self.assertEqual(total, 20)
        self.assertIn("K06", text)
        self.assertIn("Style: Dialog", text)


if __name__ == "__main__":
    unittest.main()
