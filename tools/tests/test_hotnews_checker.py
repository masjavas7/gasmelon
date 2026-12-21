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
from hotnews_puzzle import build_report  # noqa: E402
from hotnews_intake import intake  # noqa: E402
from hotnews_diff import build_diff  # noqa: E402
from hotnews_calibration import record, report  # noqa: E402
from hotnews_leadmagnet import build_package  # noqa: E402
import manifest_lib  # noqa: E402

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

    def test_aset_belum_terverifikasi_sebagai_bukti_gagal(self):
        brief = brief_sah()
        brief["visual_evidence"][0]["verification_status"] = \
            "belum_terverifikasi"
        brief["visual_evidence"][0]["used_in_film_as"] = "bukti"
        errors, _ = check_brief(brief, now=NOW)
        self.assertTrue(any("hanya aset terverifikasi" in e
                            for e in errors))

    def test_aset_hak_belum_jelas_disispkan_gagal(self):
        brief = brief_sah()
        brief["visual_evidence"][0]["rights_status"] = "belum_jelas"
        brief["visual_evidence"][0]["used_in_film_as"] = "konteks"
        errors, _ = check_brief(brief, now=NOW)
        self.assertTrue(any("hak belum jelas" in e for e in errors))

    def test_rekreasi_ai_tanpa_label_gagal(self):
        brief = brief_sah()
        brief["visual_evidence"][0]["type"] = "rekreasi_ai"
        brief["visual_evidence"][0]["used_in_film_as"] = "konteks"
        errors, _ = check_brief(brief, now=NOW)
        self.assertTrue(any("rekreasi AI wajib" in e for e in errors))

    def test_papan_puzzle_memuat_lubang(self):
        report = build_report(brief_sah())
        self.assertIn("Papan Puzzle HOTNEWS", report)
        self.assertIn("Lubang puzzle", report)
        self.assertIn("belum punya aset visual terverifikasi", report)

    def test_manifest_hotnews_gate_lolos_dan_gagal(self):
        manifest = {"project": {
            "hotnews_gate": True,
            "hotnews_stage": "preflight",
            "hotnews_now": "2026-12-21T10:30:00+07:00",
            "news_attention": brief_sah()},
            "clips": []}
        errors, _ = manifest_lib.check_manifest(manifest)
        self.assertFalse([e for e in errors
                          if e.startswith("hotnews_gate")], errors)
        manifest["project"]["news_attention"]["scores"]["risiko"] = 5
        errors, _ = manifest_lib.check_manifest(manifest)
        self.assertTrue(any(e.startswith("hotnews_gate")
                            for e in errors), errors)

    def test_live_tanpa_jeda_cukup_gagal(self):
        brief = self.brief_opini()
        brief["live_session"]["delay_seconds"] = 0
        errors, _ = check_brief(brief, now=NOW)
        self.assertTrue(any("delay_seconds" in e for e in errors))

    def test_live_host_sama_penjaga_fakta_gagal(self):
        brief = self.brief_opini()
        brief["scores"]["risiko"] = 4
        brief["risk_mitigation"] = "mitigasi contoh"
        brief["live_session"]["fact_keeper"] = \
            brief["live_session"]["host"]
        errors, _ = check_brief(brief, now=NOW)
        self.assertTrue(any("penjaga fakta" in e for e in errors))

    def test_docuvlog_tanpa_sumber_di_layar_gagal(self):
        brief = self.brief_opini()
        brief["docuvlog_pattern"]["sources_on_screen"] = False
        errors, _ = check_brief(brief, now=NOW)
        self.assertTrue(any("sources_on_screen" in e for e in errors))

    def test_claim_id_duplikat_gagal(self):
        brief = brief_sah()
        brief["claims"][1]["claim_id"] = brief["claims"][0]["claim_id"]
        errors, _ = check_brief(brief, now=NOW)
        self.assertTrue(any("duplikat" in e for e in errors))

    def test_skor_bukti_tinggi_tanpa_topangan_gagal(self):
        brief = brief_sah()
        brief["scores"]["bukti"] = 5
        errors, _ = check_brief(brief, now=NOW)
        self.assertTrue(any("skor bukti" in e for e in errors))

    def test_intake_menghitung_hash(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "aset.txt"
            path.write_text("puzzle", encoding="utf-8")
            row = intake(path, "V9", "dokumen", ["C1"], "sumber",
                         "https://example.org/x",
                         archive_dir=Path(tmp) / "arsip")
            self.assertEqual(len(row["sha256"]), 64)
            self.assertEqual(row["verification_status"],
                             "belum_terverifikasi")
            self.assertTrue(Path(row["archive_file"]).is_file())

    def test_hak_kedaluwarsa_gagal(self):
        brief = brief_sah()
        brief["visual_evidence"][0]["used_in_film_as"] = "konteks"
        brief["visual_evidence"][0]["rights_expires_at"] = \
            "2026-12-20T00:00:00+07:00"
        errors, _ = check_brief(brief, now=NOW)
        self.assertTrue(any("izin hak" in e for e in errors))

    def test_risiko_kuning_pihak_nyata_wajib_hukum(self):
        brief = brief_sah()
        brief["names_real_parties"] = True
        errors, _ = check_brief(brief, stage="preflight", now=NOW)
        self.assertTrue(any("legal_review" in e for e in errors))
        brief["legal_review"] = {"status": "approved",
                                 "reviewer": "peninjau-1"}
        errors, _ = check_brief(brief, stage="preflight", now=NOW)
        self.assertFalse(any("legal_review" in e for e in errors))

    def test_diff_koreksi_dan_paket_lead_magnet(self):
        old = brief_sah()
        new = copy.deepcopy(old)
        new["brief_version"] = 2
        new["claims"][0]["status"] = "terbukti"
        diff = build_diff(old, new)
        self.assertIn("status resmi_dugaan menjadi terbukti", diff)
        ledger, carousel = build_package(new)
        self.assertIn("Ledger Satu Halaman", ledger)
        self.assertIn("Kerangka Carousel", carousel)

    def test_kalibrasi_tiga_rilis(self):
        rows = [record(brief_sah(), {"retention_3s": 0.6,
                "completion": 0.4, "shares": 10, "leads": 5,
                "corrections": 0}) for _ in range(3)]
        self.assertIn("Rilis tercatat: 3", report(rows))

    def test_posting_wajib_label(self):
        brief = brief_sah()
        brief["fiction_and_synthetic_label"] = False
        errors, _ = check_brief(brief, stage="posting", now=NOW)
        self.assertTrue(any("fiction_and_synthetic_label" in e
                            for e in errors))


if __name__ == "__main__":
    unittest.main()
