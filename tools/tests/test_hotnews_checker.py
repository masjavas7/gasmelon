#!/usr/bin/env python3
"""Tes checker brief HOTNEWS."""
import copy
import json
import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from check_hotnews import check_brief, verdict  # noqa: E402

NOW = datetime(2026, 12, 21, 4, 0, tzinfo=timezone.utc)


def brief_sah():
    data = json.loads(
        (ROOT / "examples" / "contoh-brief-hotnews.json")
        .read_text(encoding="utf-8"))
    return copy.deepcopy(data["news_attention"])


class HotnewsCheckerTest(unittest.TestCase):
    def test_contoh_lolos_posting(self):
        errors, warnings = check_brief(brief_sah(), stage="posting", now=NOW)
        self.assertEqual(errors, [])
        self.assertIn(verdict(errors, warnings),
                      ("HOTNEWS_LOLOS", "HOTNEWS_LOLOS_DENGAN_PERINGATAN"))

    def test_brief_kedaluwarsa_gagal(self):
        brief = brief_sah()
        brief["berlaku_sampai"] = "2026-12-21T10:30:00+07:00"
        errors, _ = check_brief(brief, now=NOW)
        self.assertTrue(any("kedaluwarsa" in e for e in errors))

    def test_risiko_merah_gagal(self):
        brief = brief_sah()
        brief["scores"]["risiko"] = 5
        errors, _ = check_brief(brief, now=NOW)
        self.assertTrue(any("risiko=5" in e for e in errors))

    def test_klaim_inti_belum_terverifikasi_gagal(self):
        brief = brief_sah()
        brief["claims"][0]["status"] = "belum_terverifikasi"
        errors, _ = check_brief(brief, now=NOW)
        self.assertTrue(any("klaim inti" in e for e in errors))

    def test_bantahan_hilang_gagal(self):
        brief = brief_sah()
        brief["claims"] = brief["claims"][:1]
        errors, _ = check_brief(brief, now=NOW)
        self.assertTrue(any("bantahan material" in e for e in errors))

    def test_wajah_nyata_gagal(self):
        brief = brief_sah()
        brief["uses_real_likeness"] = True
        errors, _ = check_brief(brief, now=NOW)
        self.assertTrue(any("uses_real_likeness" in e for e in errors))

    def brief_opini(self):
        data = json.loads(
            (ROOT / "examples" / "contoh-brief-hotnews-opini.json")
            .read_text(encoding="utf-8"))
        return copy.deepcopy(data["news_attention"])

    def test_contoh_opini_lolos_posting(self):
        errors, _ = check_brief(self.brief_opini(), stage="posting", now=NOW)
        self.assertEqual(errors, [])

    def test_opini_tanpa_disclosure_gagal(self):
        brief = self.brief_opini()
        brief["disclosure"] = ""
        errors, _ = check_brief(brief, now=NOW)
        self.assertTrue(any("disclosure" in e for e in errors))

    def test_opini_tanpa_label_gagal(self):
        brief = self.brief_opini()
        brief["opinion_labeled"] = False
        errors, _ = check_brief(brief, stage="posting", now=NOW)
        self.assertTrue(any("opinion_labeled" in e for e in errors))

    def test_presenter_ai_tanpa_label_sintetis_gagal(self):
        brief = self.brief_opini()
        brief["uses_ai_presenter"] = True
        errors, _ = check_brief(brief, stage="posting", now=NOW)
        self.assertTrue(any("synthetic_label" in e for e in errors))

    def test_lead_magnet_tanpa_izin_gagal(self):
        brief = brief_sah()
        brief["lead_magnet"]["consent_basis"] = ""
        errors, _ = check_brief(brief, now=NOW)
        self.assertTrue(any("lead_magnet.consent_basis" in e
                            for e in errors))

    def test_lead_magnet_risiko_merah_gagal(self):
        brief = brief_sah()
        brief["scores"]["risiko"] = 5
        errors, _ = check_brief(brief, now=NOW)
        self.assertTrue(any("lead magnet" in e for e in errors))

    def test_jendela_triase_dilanggar_gagal(self):
        brief = brief_sah()
        brief["berlaku_sampai"] = "2026-12-28T10:00:00+07:00"
        errors, _ = check_brief(brief, now=NOW)
        self.assertTrue(any("jendela brief" in e for e in errors))

    def test_verifier_sama_red_team_risiko_kuning_gagal(self):
        brief = brief_sah()
        brief["roles"]["red_team"] = brief["roles"]["verifier"]
        errors, _ = check_brief(brief, now=NOW)
        self.assertTrue(any("wajib" in e and "berbeda" in e
                            for e in errors))

    def test_bahasa_vonis_tanpa_bukti_gagal(self):
        brief = self.brief_opini()
        brief["opinion_statement"] = "Menurut saya dia pasti bersalah"
        errors, _ = check_brief(brief, now=NOW)
        self.assertTrue(any("bahasa vonis" in e for e in errors))

    def test_lead_magnet_belum_siap_gagal(self):
        brief = brief_sah()
        brief["lead_magnet"]["asset_ready"] = False
        errors, _ = check_brief(brief, now=NOW)
        self.assertTrue(any("asset_ready" in e for e in errors))

    def test_klaim_terbukti_tanpa_s4_gagal(self):
        brief = brief_sah()
        brief["claims"][0]["status"] = "terbukti"
        errors, _ = check_brief(brief, now=NOW)
        self.assertTrue(any("S4" in e for e in errors))

    def test_posting_wajib_label(self):
        brief = brief_sah()
        brief["fiction_and_synthetic_label"] = False
        errors, _ = check_brief(brief, stage="posting", now=NOW)
        self.assertTrue(any("fiction_and_synthetic_label" in e
                            for e in errors))


if __name__ == "__main__":
    unittest.main()
