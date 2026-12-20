#!/usr/bin/env python3
"""Regresi pemisahan gerbang dialog dari rasio tempur (2026-12-19).

Drama dialog-led tanpa perkelahian tidak boleh dipaksa rasio
kontak; genre tempur tetap ditegakkan penuh.
"""
import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from manifest_lib import check_manifest  # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_ensemble_gate import manifest_sah  # noqa: E402


def errors(manifest):
    errs, _ = check_manifest(manifest)
    return errs


class TestGenreGate(unittest.TestCase):
    def test_drama_tanpa_tempur_lolos_rasio(self):
        m = manifest_sah()
        m["project"]["genre"] = "micro_drama"
        m["project"]["dialogue_gate_5pintu"] = True
        errs = errors(m)
        self.assertFalse(any("rasio tempur" in e for e in errs), errs)
        self.assertFalse(any("ceramah" in e for e in errs), errs)

    def test_genre_tempur_tetap_ditegakkan(self):
        m = manifest_sah()
        m["project"]["genre"] = "tempur"
        m["project"]["dialogue_gate_5pintu"] = True
        errs = errors(m)
        self.assertTrue(any("rasio tempur" in e for e in errs), errs)

    def test_genre_tidak_dikenal_ditolak(self):
        m = manifest_sah()
        m["project"]["genre"] = "opera_sabun"
        self.assertTrue(any("project.genre" in e
                            for e in errors(m)))


if __name__ == "__main__":
    unittest.main()
