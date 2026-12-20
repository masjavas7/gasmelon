#!/usr/bin/env python3
"""Test mutasi gate ledger Hero Kilat + budget prompt (Ep.7).

Manifest sintetis minimal: checker boleh menghasilkan error lain
(rasio episode dll), yang diasertakan adalah error spesifik tiap
mutasi. Manifest Ep.7 asli diuji bila ada di workspace produksi
(dilewati di CI repo, yang tidak memuat folder produksi).

Jalankan: python3 -m unittest discover -s tools/tests -v
"""
import copy
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from manifest_lib import (check_manifest, prompt_breakdown,  # noqa: E402
                          prompt_stats, render_clip)

EP07_MANIFEST = (Path.home() / "workspace" / "produksi-gasmelon"
                 / "episode-07" / "manifest.json")


def clip_sintetis(clip_id, contacts, **ledger):
    """Klip horde sah menurut gate: kontak sesuai hero_impacts."""
    contact_times = [1.0 + 0.7 * i for i in range(contacts)]
    clip = {
        "clip_id": clip_id, "duration_sec": 10, "function": "horde",
        "status": "planned", "attempts": [], "mode": "tempur",
        "cut_policy": "cut_on_impact", "transition": "match_impact",
        "asset_refs": ["C01", "S01"], "depends_on": [],
        "state_in": {"pos": "kiri"}, "state_out": {"pos": "kanan"},
        "beats": [{
            "id": "B1", "start_sec": 0, "end_sec": 10,
            "function": "tempur", "framing": "medium-wide",
            "camera": "tracking", "action": "hero menangkis horde",
            "scale_pct": 40, "exchanges": contacts,
            "contact_at_sec": contact_times,
            "physical_facts": ["debu beterbangan"],
            "sound": ["dentang"], "dialogue": [],
        }],
        "hero_kilat": True,
        "hero_impacts": contacts,
        "hero_positions": ["left foreground", "center"],
        "monster_kills": 1, "neck_bites": 1,
        "zombie_transformations": 1,
        "destruction": "gerbang jebol",
        "casualty_ledger": "1 korban kumulatif",
        "destruction_ledger": "gerbang jebol",
        "cruelty_beat": "gigitan leher, urat hitam, bangkit",
        "ledger_cumulative": {"bitten": 1, "transformed": 1,
                              "killed": 1},
    }
    clip.update(ledger)
    return clip


def manifest_sintetis(clips, **project):
    base = {
        "title": "UJI GATE", "style_lock": "teal-orange, grain.",
        "format": {"aspect_ratio": "4:5", "clip_duration_sec": 10,
                   "language": "id-ID"},
        "capability": {"max_prompt_chars": 3800},
        "negative_lock": ["no text", "no watermark"],
        "hero_kilat_gate": True,
    }
    base.update(project)
    return {
        "project": base,
        "assets": {
            "C01": {"type": "character", "name": "Hero",
                    "reference_role": "face/costume only",
                    "do_not_inherit": ["pose"], "passport": "lurik",
                    "voice_passport": "calm adult male",
                    "action_signature": "chain-spear parkour"},
            "S01": {"type": "location", "name": "Halaman",
                    "reference_role": "space/light only",
                    "do_not_inherit": ["people"], "passport": "reruntuhan",
                    "geography_lock": "gerbang kanan"},
        },
        "clips": clips,
    }


def errors_of(manifest):
    errors, _warnings = check_manifest(manifest)
    return errors


class TestGateLedger(unittest.TestCase):
    def test_klip_sah_tanpa_error_ledger(self):
        manifest = manifest_sintetis([clip_sintetis("C01", 7)])
        ledger_errors = [e for e in errors_of(manifest)
                         if "ledger" in e.lower()
                         or "hero_impacts" in e
                         or "hero_kilat" in e]
        self.assertEqual(ledger_errors, [])

    def test_ledger_kosong_gagal(self):
        clip = clip_sintetis("C01", 7)
        for field in ("hero_impacts", "hero_positions", "monster_kills",
                      "destruction", "casualty_ledger",
                      "destruction_ledger", "cruelty_beat"):
            del clip[field]
        errors = errors_of(manifest_sintetis([clip]))
        for field in ("hero_impacts", "monster_kills", "cruelty_beat"):
            self.assertTrue(
                any(field in e and "ledger" in e for e in errors),
                f"field {field} kosong harus error ledger: {errors}")

    def test_kumulatif_mundur_gagal(self):
        pertama = clip_sintetis("C01", 7)
        kedua = clip_sintetis(
            "C02", 7, neck_bites=0, zombie_transformations=0,
            monster_kills=0,
            ledger_cumulative={"bitten": 0, "transformed": 1,
                               "killed": 1})
        errors = errors_of(manifest_sintetis([pertama, kedua]))
        self.assertTrue(any("mundur" in e for e in errors), errors)

    def test_selisih_kumulatif_tidak_konsisten_gagal(self):
        clip = clip_sintetis(
            "C01", 7, neck_bites=1,
            ledger_cumulative={"bitten": 3, "transformed": 1,
                               "killed": 1})
        errors = errors_of(manifest_sintetis([clip]))
        self.assertTrue(any("selisih" in e and "bitten" in e
                            for e in errors), errors)

    def test_hero_impacts_tidak_sama_kontak_gagal(self):
        clip = clip_sintetis("C01", 7, hero_impacts=9)
        errors = errors_of(manifest_sintetis([clip]))
        self.assertTrue(any("hero_impacts 9 != total contact_at_sec 7"
                            in e for e in errors), errors)

    def test_hero_kilat_di_luar_6_9_gagal(self):
        clip = clip_sintetis("C01", 3)
        errors = errors_of(manifest_sintetis([clip]))
        self.assertTrue(any("6-9 kontak" in e for e in errors), errors)

    def test_pengecualian_tanpa_alasan_gagal(self):
        clip = clip_sintetis("C01", 3, hero_kilat=False)
        errors = errors_of(manifest_sintetis([clip]))
        self.assertTrue(any("ledger_exempt_reason" in e
                            for e in errors), errors)

    def test_pengecualian_dengan_alasan_lolos_ledger(self):
        clip = clip_sintetis(
            "C01", 3, hero_kilat=False,
            ledger_exempt_reason="klip napas sebelum klimaks")
        errors = errors_of(manifest_sintetis([clip]))
        self.assertFalse(any("ledger_exempt_reason" in e
                             or "6-9 kontak" in e for e in errors),
                         errors)

    def test_horde_tanpa_kill_dan_destruction_gagal(self):
        clip = clip_sintetis("C01", 7, monster_kills=0,
                             destruction="", destruction_ledger="")
        errors = errors_of(manifest_sintetis([clip]))
        self.assertTrue(any("horde" in e and "monster_kills" in e
                            for e in errors), errors)

    def test_tanpa_gate_hanya_peringatan(self):
        clip = clip_sintetis("C01", 7)
        del clip["cruelty_beat"]
        manifest = manifest_sintetis([clip], hero_kilat_gate=False)
        errors, warnings = check_manifest(manifest)
        self.assertFalse(any("cruelty_beat" in e for e in errors),
                         errors)
        self.assertTrue(any("hero_kilat_gate belum menyala" in w
                            for w in warnings), warnings)


class TestAspectDanCrop(unittest.TestCase):
    def test_aspect_tidak_sah_gagal(self):
        manifest = manifest_sintetis([clip_sintetis("C01", 7)])
        manifest["project"]["format"]["aspect_ratio"] = "7:3"
        errors = errors_of(manifest)
        self.assertTrue(any("aspect_ratio" in e and "enum" in e
                            for e in errors), errors)

    def test_crop_plan_tidak_sah_gagal(self):
        manifest = manifest_sintetis(
            [clip_sintetis("C01", 7)],
            capability={"max_prompt_chars": 3800,
                        "crop_plan": {"native_aspect": "3:4",
                                      "target_aspect": "9:16",
                                      "method": "zoom_ajaib",
                                      "safe_zone_pct": 120}})
        errors = errors_of(manifest)
        self.assertTrue(any("crop_plan.target_aspect" in e
                            for e in errors), errors)
        self.assertTrue(any("crop_plan.method" in e for e in errors),
                        errors)
        self.assertTrue(any("safe_zone_pct" in e for e in errors),
                        errors)

    def test_crop_plan_sah_lolos(self):
        manifest = manifest_sintetis(
            [clip_sintetis("C01", 7)],
            capability={"max_prompt_chars": 3800,
                        "native_aspect": "3:4",
                        "crop_plan": {"native_aspect": "3:4",
                                      "target_aspect": "4:5",
                                      "method": "center_crop",
                                      "safe_zone_pct": 90}})
        errors = errors_of(manifest)
        self.assertFalse(any("crop_plan" in e or "native_aspect" in e
                             for e in errors), errors)


class TestBudgetPrompt(unittest.TestCase):
    def test_breakdown_jumlah_sama_panjang_prompt(self):
        manifest = manifest_sintetis([clip_sintetis("C01", 7)])
        prompt = render_clip(manifest, manifest["clips"][0])
        breakdown = prompt_breakdown(prompt)
        self.assertEqual(sum(breakdown.values()), len(prompt))
        self.assertIn("LEDGER", breakdown)
        ledger = [line for line in prompt.split("\n")
                  if line.startswith("LEDGER:")]
        self.assertEqual(len(ledger), 1)
        self.assertLessEqual(len(ledger[0]), 90)

    def test_stats_margin_dan_breakdown(self):
        manifest = manifest_sintetis([clip_sintetis("C01", 7)])
        stats = prompt_stats(manifest, manifest["clips"][0])
        self.assertEqual(stats["margin"],
                         stats["max_prompt_chars"]
                         - stats["prompt_chars"])
        self.assertEqual(sum(stats["breakdown"].values()),
                         stats["prompt_chars"])


@unittest.skipUnless(EP07_MANIFEST.is_file(),
                     "manifest Ep.7 produksi tidak ada (CI repo)")
class TestManifestEp07(unittest.TestCase):
    def setUp(self):
        self.manifest = json.loads(
            EP07_MANIFEST.read_text(encoding="utf-8"))

    def test_ep07_tetap_lolos_tanpa_gate(self):
        errors, warnings = check_manifest(
            self.manifest, manifest_path=str(EP07_MANIFEST))
        self.assertEqual(errors, [])
        # Margin tipis C01/C11 kini diperingatkan, bukan digagalkan.
        self.assertTrue(any("EP07-C01" in w and "margin" in w
                            for w in warnings), warnings)

    def test_ep07_gate_menyala_tetap_lolos_dan_budget(self):
        manifest = copy.deepcopy(self.manifest)
        manifest["project"]["hero_kilat_gate"] = True
        manifest["project"]["capability"]["crop_plan"] = {
            "native_aspect": "3:4", "target_aspect": "4:5",
            "method": "center_crop", "safe_zone_pct": 90}
        cumulative = {"bitten": 0, "transformed": 0, "killed": 0}
        for clip in manifest["clips"]:
            contacts = sum(len(beat.get("contact_at_sec") or [])
                           for beat in clip["beats"])
            clip["hero_kilat"] = 6 <= contacts <= 9
            if not clip["hero_kilat"]:
                clip["ledger_exempt_reason"] = \
                    "klip napas atau cliffhanger terencana"
            cumulative = {
                "bitten": cumulative["bitten"] + clip["neck_bites"],
                "transformed": cumulative["transformed"]
                + clip["zombie_transformations"],
                "killed": cumulative["killed"] + clip["monster_kills"],
            }
            clip["ledger_cumulative"] = dict(cumulative)
        errors, _warnings = check_manifest(
            manifest, manifest_path=str(EP07_MANIFEST))
        self.assertEqual(errors, [])
        for clip in manifest["clips"]:
            prompt = render_clip(manifest, clip)
            self.assertLessEqual(len(prompt), 3800, clip["clip_id"])
            for line in prompt.split("\n"):
                if line.startswith("LEDGER:"):
                    self.assertLessEqual(len(line), 90, line)


if __name__ == "__main__":
    unittest.main()
