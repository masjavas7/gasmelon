import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from manifest_lib import check_manifest  # noqa: E402


def _base_manifest(cinema_gate=True):
    return {
        "project": {
            "title": "Test Blockbuster",
            "cinema_director_gate": cinema_gate,
            "format": {"aspect_ratio": "16:9", "clip_duration_sec": 10, "language": "id"},
            "capability": {"max_prompt_chars": 3800},
            "style_lock": "Anamorphic 35mm film, natural skin tone, fine grain",
            "negative_lock": ["cartoon", "flat lighting"],
        },
        "assets": {
            "C01": {
                "type": "character",
                "name": "Sang Pahlawan",
                "reference_role": "hero",
                "do_not_inherit": [],
                "passport": "Pria Jawa ndeso dengan blangkon pudar dan jam tangan kulit",
                "voice_passport": "Tenang datar terkendali",
            },
            "S01": {
                "type": "location",
                "name": "Gudang Balai desa",
                "reference_role": "zone1",
                "do_not_inherit": [],
                "passport": "Gudang kayu tua berkabut dengan lampu gantung hangat",
                "geography_lock": "Pintu di kiri, tiang di tengah, jendela tinggi di belakang",
            },
        },
        "clips": [
            {
                "clip_id": "C01",
                "duration_sec": 10,
                "function": "hook",
                "mode": "drama",
                "asset_refs": ["C01", "S01"],
                "depends_on": [],
                "status": "planned",
                "causal_link": "Pintu gudang didobrak, oleh karena itu Javas bersiap di balik tiang tetapi bayangan mengepung.",
                "depth_layers": {
                    "foreground": "Siluet tiang kayu basah buram di sisi kiri frame",
                    "midground": "Sang Pahlawan berdiri tenang memegang jam tangan kulit",
                    "background": "Kabut fajar masuk dari pintu gudang dengan cahaya lampion hangat",
                },
                "screen_direction": "left_to_right",
                "color_mood": "act1_cold_mist",
                "state_in": {"zone": "gudang"},
                "state_out": {"zone": "gudang"},
                "beats": [
                    {
                        "id": "b1", "start_sec": 0, "end_sec": 3.5, "function": "setup",
                        "framing": "wide", "camera": "slow dolly push-in", "action": "Javas melangkah masuk",
                        "scale_pct": 40, "exchanges": 0, "contact_at_sec": [],
                        "physical_facts": ["debu beterbangan"], "sound": ["ambience kabut"], "dialogue": [],
                    },
                    {
                        "id": "b2", "start_sec": 3.5, "end_sec": 7.0, "function": "turn",
                        "framing": "medium", "camera": "locked tripod", "action": "Javas menoleh ke pintu",
                        "scale_pct": 55, "exchanges": 0, "contact_at_sec": [],
                        "physical_facts": ["engsel berderit"], "sound": ["pintu berderit"], "dialogue": [],
                    },
                    {
                        "id": "b3", "start_sec": 7.0, "end_sec": 10.0, "function": "cliff",
                        "framing": "close-up", "camera": "85mm push-in", "action": "Jarum jam berhenti berdetak",
                        "scale_pct": 75, "exchanges": 0, "contact_at_sec": [],
                        "physical_facts": ["jarum jam membeku"], "sound": ["detak berhenti"], "dialogue": [],
                    },
                ],
            }
        ],
    }


class TestCinemaDirectorGate(unittest.TestCase):
    def test_cinema_gate_passes_when_all_fields_valid(self):
        errs, _ = check_manifest(_base_manifest(cinema_gate=True))
        cinema_errs = [e for e in errs if "cinema_director_gate" in e or "screen_direction" in e]
        self.assertEqual(cinema_errs, [])

    def test_cinema_gate_rejects_missing_director_fields(self):
        m = _base_manifest(cinema_gate=True)
        clip = m["clips"][0]
        clip.pop("causal_link")
        clip.pop("depth_layers")
        clip.pop("screen_direction")
        clip.pop("color_mood")
        errs, _ = check_manifest(m)
        joined = "\n".join(errs)
        self.assertIn("causal_link", joined)
        self.assertIn("depth_layers", joined)
        self.assertIn("screen_direction", joined)
        self.assertIn("color_mood", joined)

    def test_backward_compat_without_cinema_gate(self):
        m = _base_manifest(cinema_gate=False)
        m["clips"][0].pop("causal_link")
        errs, _ = check_manifest(m)
        cinema_errs = [e for e in errs if "cinema_director_gate" in e]
        self.assertEqual(cinema_errs, [])

    def test_canon_state_lock_detects_drift(self):
        m = _base_manifest(cinema_gate=False)
        m["project"]["canon_state_lock"] = {"zone": "gudang", "hero_injured": False}
        m["clips"][0]["state_in"] = {"zone": "gudang", "hero_injured": True}
        errs, _ = check_manifest(m)
        self.assertTrue(any("canon_state_lock drift" in e for e in errs))

        m["clips"][0]["state_in"] = {"zone": "gudang", "hero_injured": False}
        errs_ok, _ = check_manifest(m)
        self.assertFalse(any("canon_state_lock drift" in e for e in errs_ok))

    def test_foley_cues_and_model_adapter(self):
        from foley_cues import extract_foley_cues
        from compile_prompts import adapt_prompt_for_model

        m = _base_manifest(cinema_gate=True)
        m["clips"][0]["beats"][1]["sound"] = []
        rep = extract_foley_cues(m)
        self.assertEqual(rep["total_beats"], 3)
        self.assertEqual(len(rep["dead_air_risks"]), 1)
        self.assertIn("C01/b2", rep["dead_air_risks"][0])

        base_p = "Shot wide gudang berkabut"
        self.assertEqual(adapt_prompt_for_model(base_p, "generic"), base_p)
        self.assertIn("[ADAPTER kling:", adapt_prompt_for_model(base_p, "kling", max_chars=3800))

    def test_character_lock_gate_enforces_ref_and_passport(self):
        m = _base_manifest(cinema_gate=False)
        m["project"]["character_lock_gate"] = True
        m["assets"]["C01"]["passport"] = "blangkon, lurik"
        m["assets"]["C02"] = {
            "type": "character",
            "name": "Warga Crowd",
            "reference_role": "crowd silhouettes only",
            "do_not_inherit": [],
            "passport": "hundreds fleeing villagers",
            "voice_passport": "mass screams",
            "action_signature": "flee, split",
        }
        errs, _ = check_manifest(m)
        joined = "\n".join(errs)
        self.assertIn("assets.C01: wajib reference_file", joined)
        self.assertIn("assets.C01: wajib sha256", joined)
        self.assertIn("assets.C01: passport terlalu pendek", joined)
        self.assertNotIn("assets.C02:", joined)

        m["assets"]["C01"]["reference_file"] = "referensi-tokoh/sang-pahlawan.webp"
        m["assets"]["C01"]["sha256"] = "abc123"
        m["assets"]["C01"]["action_signature"] = "langkah silat rendah, melindungi jam"
        m["assets"]["C01"]["passport"] = "pria Jawa blangkon pudar kacamata retak lurik cokelat jam kulit"
        errs_ok, _ = check_manifest(m)
        self.assertFalse(any("assets.C01:" in e for e in errs_ok))

    def test_combat_physics_guard_applies_only_to_combat_modes(self):
        from compile_prompts import apply_combat_physics_guard

        base = "Fighter A parries and counters"
        self.assertEqual(apply_combat_physics_guard(base, "drama", max_chars=3800), base)
        duel_p = apply_combat_physics_guard(base, "duel", max_chars=3800)
        self.assertIn("NEVER ragdoll", duel_p)
        self.assertEqual(apply_combat_physics_guard(base, "duel", max_chars=50), base)


if __name__ == "__main__":
    unittest.main()
