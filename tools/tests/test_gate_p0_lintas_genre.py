#!/usr/bin/env python3
"""Gate P0 lintas genre Fase 1 (2026-12-20).

Genre hibrida, format enum, gate IP, not_applicable eksplisit,
field Attention War baru, dan kuota generate_budget. Manifest
minimal mengikuti pola test_bible_story_gate.base_manifest agar
lolos bagian checker lain; yang diasertakan adalah perilaku P0.
Jalankan: python3 -m unittest discover -s tools/tests -v
"""
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from manifest_lib import (  # noqa: E402
    GENRES, IP_STATUSES, NOT_APPLICABLE_GATES, PROJECT_FORMATS,
    PUBLISH_INTENTS, check_manifest)

ROOT = Path(__file__).resolve().parent.parent.parent


def klip(idx):
    cid = f"K{idx:02d}"
    return {
        "clip_id": cid, "duration_sec": 10, "function": "hook",
        "mode": "dialog", "status": "planned", "asset_refs": ["C01"],
        "depends_on": [], "cut_policy": "continuous",
        "transition": "match_action",
        "state_in": {"positions": {"C01": "left"}},
        "state_out": {"positions": {"C01": "right"}},
        "beats": [{
            "id": "B1", "start_sec": 0, "end_sec": 10,
            "function": "dialog", "framing": "medium",
            "camera": "locked", "action": "Hero speaks.",
            "scale_pct": 45, "exchanges": 0, "contact_at_sec": [],
            "physical_facts": ["breath visible"], "sound": ["wind"],
            "dialogue": [{
                "line_id": f"L{idx:02d}", "speaker_id": "C01",
                "text": "Satu dunia harus dibayar.",
                "language": "Bahasa Indonesia", "delivery": "tegas",
                "start_sec": 1, "end_sec": 3.5, "distance": "J3",
                "non_speakers": [], "trigger": "gerbang membuka",
                "target_id": "C01", "target_visible": True,
                "eyeline": "ke gerbang", "effect": "aturan jelas",
            }],
        }],
        "story": {"new_info": "aturan", "carrier": f"L{idx:02d}",
                  "consequence": "pilihan"},
        "attempts": [],
    }


def manifest_minimal(n_clips=1):
    return {
        "project": {
            "title": "Uji P0",
            "format": "vertikal_9_16",
            "genre_primary": "folklore_epik",
            # Migrasi gate realisme 2026-12-20: folklore default
            # fotorealistik; fixture P0 ini menyatakan stilisasi
            # eksplisit agar yang diuji tetap gate P0, bukan
            # keyframe-first (diuji test_realisme_gate).
            "realism_mode": "stilisasi",
            "genre_secondary": ["komedi_laga", "anime"],
            "ip_status": "orisinal",
            "publish_intent": "monetisasi",
            "capability": {"max_prompt_chars": 3800},
            "style_lock": "Live action, warm light, photorealistic.",
            "negative_lock": ["no subtitles"],
            "schema_version": "1.18", "brand": None,
            "environment_profile": {
                "generator": "uji", "quota_per_request": 6,
                "quota_per_day": 12, "clip_duration_s": 10,
                "worker_tools": ["video_generate"],
                "transcription": {"engine": "faster-whisper",
                                  "model": "small",
                                  "preflight_passed": True},
                "batching": "gelombang maks 6"},
            "not_applicable": {
                "bible_gate": "fixture gate lain",
                "attention_gate": "fixture gate lain",
                "cinema_director_gate": "fixture gate lain",
                "story_clarity_gate": "fixture gate lain",
                "dialogue_alive_gate": "fixture gate lain",
                "continuity_gate": "fixture gate lain",
                "dialogue_gate_5pintu": "fixture gate lain"},
        },
        "assets": {"C01": {
            "type": "character", "name": "Hero",
            "reference_role": "face, costume",
            "do_not_inherit": ["background"],
            "passport": "Hero with black round eyeglasses and dark armor.",
            "voice_passport": "Calm firm voice.",
            "action_signature": "Grounded stance.",
        }},
        "clips": [klip(i + 1) for i in range(n_clips)],
        "joins": [],
    }


def errors(manifest):
    errs, _ = check_manifest(manifest)
    return errs


def warnings(manifest):
    _, warns = check_manifest(manifest)
    return warns


class GenreFormatTest(unittest.TestCase):
    def test_genre_hibrida_lolos(self):
        self.assertEqual(errors(manifest_minimal()), [])

    def test_genre_primer_di_luar_enum_error(self):
        m = manifest_minimal()
        m["project"]["genre_primary"] = "opera_sabun"
        self.assertTrue(any("genre_primary" in e for e in errors(m)))

    def test_genre_sekunder_di_luar_enum_error(self):
        m = manifest_minimal()
        m["project"]["genre_secondary"] = ["opera_sabun"]
        self.assertTrue(any("genre_secondary" in e for e in errors(m)))

    def test_genre_sekunder_mengandung_primer_error(self):
        m = manifest_minimal()
        m["project"]["genre_secondary"] = ["folklore_epik"]
        self.assertTrue(any("mengandung genre primer" in e
                            for e in errors(m)))

    def test_legacy_genre_lolos_tanpa_ip_warning(self):
        m = manifest_minimal()
        del m["project"]["genre_primary"]
        del m["project"]["genre_secondary"]
        del m["project"]["ip_status"]
        del m["project"]["publish_intent"]
        m["project"]["genre"] = "drama"
        m["project"]["format"] = {"aspect_ratio": "9:16",
                                  "clip_duration_sec": 10,
                                  "language": "id-ID"}
        self.assertEqual(errors(m), [])
        self.assertFalse(any("ip_status kosong" in w
                             for w in warnings(m)))

    def test_format_di_luar_enum_error(self):
        m = manifest_minimal()
        m["project"]["format"] = "vertikal_4_5"
        self.assertTrue(any("project.format" in e for e in errors(m)))

    def test_format_bioskop_lolos(self):
        m = manifest_minimal()
        m["project"]["format"] = "bioskop_2_39_1"
        self.assertEqual(errors(m), [])


class IpGateTest(unittest.TestCase):
    def test_berlisensi_tanpa_hak_monetisasi_error(self):
        m = manifest_minimal()
        m["project"]["ip_status"] = "berlisensi_tanpa_hak"
        self.assertTrue(any("gate IP" in e for e in errors(m)))

    def test_tidak_diketahui_monetisasi_error(self):
        m = manifest_minimal()
        m["project"]["ip_status"] = "tidak_diketahui"
        self.assertTrue(any("gate IP" in e for e in errors(m)))

    def test_orisinal_monetisasi_lolos(self):
        self.assertEqual(errors(manifest_minimal()), [])

    def test_berlisensi_nonkomersial_peringatan_keras(self):
        m = manifest_minimal()
        m["project"]["ip_status"] = "berlisensi_tanpa_hak"
        m["project"]["publish_intent"] = "publikasi_nonkomersial"
        self.assertEqual(errors(m), [])
        self.assertTrue(any("PERINGATAN KERAS gate IP" in w
                            for w in warnings(m)))

    def test_ip_kosong_manifest_baru_diperingatkan(self):
        m = manifest_minimal()
        del m["project"]["ip_status"]
        self.assertTrue(any("ip_status kosong" in w
                            for w in warnings(m)))

    def test_tokoh_berlisensi_monetisasi_error(self):
        m = manifest_minimal()
        m["characters"] = [{"id": "TOKOH-X", "name": "Tokoh X",
                            "ip_status": "berlisensi_tanpa_hak"}]
        self.assertTrue(any("characters.TOKOH-X" in e
                            for e in errors(m)))


class NotApplicableTest(unittest.TestCase):
    def test_menekan_peringatan_gate_mati(self):
        m = manifest_minimal()
        # v1.18: builder menyatakan NA continuity; lepas dulu
        # agar peringatan gate-mati terlihat, lalu nyatakan lagi.
        m["project"]["not_applicable"].pop("continuity_gate")
        sebelum = warnings(m)
        self.assertTrue(any("ensemble_gate belum menyala" in w
                            for w in sebelum))
        self.assertTrue(any("continuity_gate belum menyala" in w
                            for w in sebelum))
        m["project"]["not_applicable"].update({
            "ensemble_gate": "satu tokoh, tanpa ensemble",
            "continuity_gate": "klip tunggal tanpa sambungan",
        })
        sesudah = warnings(m)
        self.assertFalse(any("ensemble_gate belum menyala" in w
                             for w in sesudah))
        self.assertFalse(any("continuity_gate belum menyala" in w
                             for w in sesudah))
        self.assertEqual(errors(m), [])

    def test_nama_tidak_dikenal_error(self):
        m = manifest_minimal()
        m["project"]["not_applicable"] = {"gate_ngawur": "alasan"}
        self.assertTrue(any("tidak dikenal" in e for e in errors(m)))

    def test_alasan_kosong_error(self):
        m = manifest_minimal()
        m["project"]["not_applicable"] = {"ensemble_gate": "  "}
        self.assertTrue(any("alasan wajib" in e for e in errors(m)))

    def test_tidak_menekan_error(self):
        m = manifest_minimal()
        m["project"]["dialogue_gate_5pintu"] = True
        m["project"]["not_applicable"] = {
            "story_gate": "tanpa cerita"}
        m["clips"][0]["story"] = {}
        self.assertTrue(any("story." in e for e in errors(m)))


def attention_lengkap(manifest):
    manifest["project"]["attention_gate"] = True
    manifest["project"]["attention"] = {
        "audience": "penonton folklore", "promise": "raksasa bangun",
        "hook_type": "curiosity", "friction": "expectation_gap",
        "discussion_question": "Siapa yang membangunkan?",
        "metric": "retensi 30 detik",
        "anchor_line": "Jangan bangunkan dia",
        "next_episode_title": "Jejak Kaki Raksasa",
        "binary_choice": {"a": "bangunkan", "b": "biarkan",
                          "payoff": "episode berikut"},
        "curiosity_gap": "siapa pemilik jejak sebesar rumah",
        "reward_payoff": "raksasa ternyata penjaga desa",
        "comment_trigger": "pilih bangunkan atau biarkan",
        "distribution_pack": {"vertikal": "reel 9:16",
                              "horizontal": "trailer 16:9"},
        "multiplication_plan": "teaser, poster, recap",
        "measurement_plan": "retensi + komentar relevan per platform",
    }
    return manifest


class AttentionBaruTest(unittest.TestCase):
    def test_attention_lengkap_lolos(self):
        m = attention_lengkap(manifest_minimal())
        self.assertEqual(errors(m), [])
        self.assertFalse(any("multiplication_plan" in w
                             for w in warnings(m)))

    def test_field_wajib_hilang_error(self):
        for key in ("curiosity_gap", "reward_payoff",
                    "comment_trigger", "distribution_pack"):
            m = attention_lengkap(manifest_minimal())
            del m["project"]["attention"][key]
            self.assertTrue(
                any(key in e for e in errors(m)), key)

    def test_distribution_pack_kosong_error(self):
        m = attention_lengkap(manifest_minimal())
        m["project"]["attention"]["distribution_pack"] = {}
        self.assertTrue(any("distribution_pack" in e
                            for e in errors(m)))

    def test_field_rencana_hilang_peringatan(self):
        m = attention_lengkap(manifest_minimal())
        del m["project"]["attention"]["multiplication_plan"]
        del m["project"]["attention"]["measurement_plan"]
        self.assertEqual(errors(m), [])
        warns = warnings(m)
        self.assertTrue(any("multiplication_plan" in w for w in warns))
        self.assertTrue(any("measurement_plan" in w for w in warns))


class GenerateBudgetTest(unittest.TestCase):
    def test_budget_eksplisit_terlampaui_error_berangka(self):
        m = manifest_minimal(n_clips=3)
        m["project"]["generate_budget"] = 2
        errs = errors(m)
        self.assertTrue(any("3 klip" in e and "budget 2" in e
                            for e in errs), errs)

    def test_default_enam_manifest_baru(self):
        m = manifest_minimal(n_clips=7)
        errs = errors(m)
        self.assertTrue(any("7 klip" in e and "budget 6" in e
                            for e in errs), errs)

    def test_manifest_lama_tanpa_pemicu_tidak_ditegakkan(self):
        m = manifest_minimal(n_clips=7)
        del m["project"]["genre_primary"]
        del m["project"]["genre_secondary"]
        m["project"]["genre"] = "drama"
        self.assertFalse(any("generate_budget" in e
                             for e in errors(m)))

    def test_budget_tidak_positif_error(self):
        m = manifest_minimal()
        m["project"]["generate_budget"] = 0
        self.assertTrue(any("generate_budget wajib" in e
                            for e in errors(m)))

    def test_still_tidak_terhitung(self):
        m = manifest_minimal(n_clips=2)
        m["project"]["generate_budget"] = 1
        m["clips"][1]["mode"] = "still"
        m["clips"][1]["generate"] = False
        self.assertFalse(any("generate_budget terlampaui" in e
                             for e in errors(m)))


class ParitasKontrakTest(unittest.TestCase):
    def test_enum_schema_rules_checker_selaras(self):
        schema = json.loads(
            (ROOT / "contract/manifest.schema.json").read_text(
                encoding="utf-8"))
        self.assertEqual(set(schema["$defs"]["genre"]["enum"]), GENRES)
        self.assertEqual(set(schema["$defs"]["ipStatus"]["enum"]),
                         IP_STATUSES)
        self.assertEqual(set(schema["$defs"]["publishIntent"]["enum"]),
                         PUBLISH_INTENTS)
        fmt_enum = schema["properties"]["project"]["properties"][
            "format"]["oneOf"][0]["enum"]
        self.assertEqual(set(fmt_enum), set(PROJECT_FORMATS))
        na_enum = schema["properties"]["project"]["properties"][
            "not_applicable"]["propertyNames"]["enum"]
        self.assertEqual(set(na_enum), NOT_APPLICABLE_GATES)
        rules = (ROOT / "contract/rules.yaml").read_text(
            encoding="utf-8")
        for value in (GENRES | IP_STATUSES | PUBLISH_INTENTS
                      | set(PROJECT_FORMATS) | NOT_APPLICABLE_GATES):
            self.assertIn(f'"{value}"', rules, value)


if __name__ == "__main__":
    unittest.main()
