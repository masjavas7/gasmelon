import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from manifest_lib import check_manifest  # noqa: E402
import audio_gate  # noqa: E402


def base_manifest():
    clip = {
        "clip_id": "C01", "duration_sec": 10, "function": "hook",
        "mode": "dialog", "status": "planned", "asset_refs": ["C01"],
        "depends_on": [], "cut_policy": "continuous",
        "transition": "match_action",
        "state_in": {"positions": {"C01": "left"}},
        "state_out": {"positions": {"C01": "left"}},
        "beats": [{
            "id": "B1", "start_sec": 0, "end_sec": 10,
            "function": "dialog", "framing": "medium", "camera": "locked",
            "action": "Hero speaks.", "scale_pct": 45, "exchanges": 0,
            "contact_at_sec": [], "physical_facts": ["breath visible"],
            "sound": ["wind"],
            "dialogue": [{
                "line_id": "L01", "speaker_id": "C01",
                "text": "Satu dunia harus dibayar.",
                "language": "Bahasa Indonesia", "delivery": "tegas",
                "start_sec": 1, "end_sec": 3.5, "distance": "J3",
                "non_speakers": [], "trigger": "gerbang membuka",
                "target_id": "C01", "target_visible": True,
                "eyeline": "ke gerbang", "effect": "aturan jelas",
            }],
        }],
        "story": {"new_info": "aturan", "carrier": "L01",
                  "consequence": "pilihan", "hero_doubt_beat": True},
        "attempts": [],
    }
    return {
        "project": {
            "title": "Uji", "genre": "drama",
            "format": {"aspect_ratio": "9:16", "clip_duration_sec": 10,
                       "language": "id-ID"},
            "capability": {"max_prompt_chars": 3800},
            "style_lock": "Live action, warm light, photorealistic.",
            "negative_lock": ["no subtitles"],
            "bible_gate": True, "story_clarity_gate": True,
            "master_bible": {"file": "MASTER_BIBLE.md"},
            "world_rule": {"statement": "satu dunia dibayar",
                           "carrier_line_id": "L01"},
            "antagonist_justice": {"statement": "hanya menagih janji",
                                   "carrier_line_id": "L01"},
            "audio_motif": "suling tunggal",
        },
        "assets": {"C01": {
            "type": "character", "name": "Hero",
            "reference_role": "face, costume",
            "reference_file": "hero-sheet.webp", "sha256": "abc",
            "do_not_inherit": ["background"],
            "passport": "Hero with black round eyeglasses and dark armor.",
            "voice_passport": "Calm firm voice.",
            "action_signature": "Grounded stance.",
        }},
        "clips": [clip], "joins": [],
    }


class BibleStoryGateTest(unittest.TestCase):
    def test_lolos(self):
        errors, _ = check_manifest(base_manifest())
        self.assertEqual([e for e in errors if "bible" in e or "world_rule" in e
                          or "antagonist" in e or "doubt" in e], [])

    def test_tanpa_bible_dan_sheet(self):
        m = base_manifest()
        del m["project"]["master_bible"]
        del m["assets"]["C01"]["reference_file"]
        errors, _ = check_manifest(m)
        self.assertTrue(any("master_bible" in e for e in errors))
        self.assertTrue(any("wajib sheet" in e for e in errors))

    def test_carrier_di_luar_tiga_klip(self):
        m = base_manifest()
        m["project"]["world_rule"]["carrier_line_id"] = "L99"
        errors, _ = check_manifest(m)
        self.assertTrue(any("world_rule" in e for e in errors))

    def test_luka_hilang_tanpa_heals(self):
        m = base_manifest()
        c2 = copy.deepcopy(m["clips"][0])
        c2["clip_id"] = "C02"
        m["clips"][0]["character_state"] = {"C01": {"injuries": ["bahu"]}}
        c2["character_state"] = {"C01": {"injuries": []}}
        m["clips"].append(c2)
        errors, _ = check_manifest(m)
        self.assertTrue(any("hilang tanpa beat heals" in e for e in errors))

    def test_limiter_ceiling(self):
        self.assertLessEqual(audio_gate.LIMITER_CEILING_DBTP, -2.0)
        self.assertIn("alimiter", audio_gate.loudnorm_filter({}))


if __name__ == "__main__":
    unittest.main()


class DialogueAliveGateTest(unittest.TestCase):
    def test_slogan_satu_arah_ditolak(self):
        m = base_manifest()
        m["project"]["dialogue_alive_gate"] = True
        m["clips"] = [copy.deepcopy(m["clips"][0]) for _ in range(6)]
        errors, _ = check_manifest(m)
        self.assertTrue(any("dialogue_alive_gate" in e for e in errors))


class OrkestrasiTest(unittest.TestCase):
    def test_registry_dag_valid(self):
        import cek_orkestrasi
        self.assertEqual(cek_orkestrasi.check(), [])


class FinishingGateTest(unittest.TestCase):
    def test_finishing_wajib_dinyatakan(self):
        m = base_manifest()
        m["project"]["finishing_gate"] = True
        errors, _ = check_manifest(m)
        self.assertTrue(any("finishing_gate" in e for e in errors))

    def test_subtitle_berjalan_ass(self):
        import subtitle_berjalan
        ass = subtitle_berjalan.build_ass(base_manifest())
        self.assertIn("\\1c", ass)  # satu kata aktif v1.19
        self.assertIn("Dialogue:", ass)


class AttentionGateTest(unittest.TestCase):
    def test_attention_brief_wajib(self):
        m = base_manifest()
        m["project"]["attention_gate"] = True
        errors, _ = check_manifest(m)
        self.assertTrue(any("attention_gate" in e for e in errors))


class PaketPostingTest(unittest.TestCase):
    def test_paket_dari_manifest(self):
        import paket_posting
        m = base_manifest()
        m["project"]["attention"] = {
            "hook_text": "LANGITNYA ADA DUA!", "anchor_line": "Tagih aku",
            "binary_choice": {"a": "REBUT NAMA", "b": "TANPA NAMA",
                              "payoff": "ep2"},
            "next_episode_title": "Nama Dicuri",
            "discussion_question": "Kalah atau menang?"}
        out = paket_posting.build(m)
        self.assertIn("🅰️", out["caption"])
        # v1.18: brand default null, tidak ada brand repo bocor.
        self.assertNotIn("lajutube", out["caption"])
        m["project"]["brand"] = {
            "name": "BrandUji", "watermark_text": "BrandUji",
            "credit_text": "BrandUji",
            "url": "https://branduji.example/"}
        out = paket_posting.build(m)
        self.assertIn("branduji.example", out["caption"])


class BeatMapTest(unittest.TestCase):
    def test_onset_terdeteksi(self):
        import struct, tempfile, wave as wavemod
        import beat_map
        with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as f:
            path = f.name
        with wavemod.open(path, "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(8000)
            frames = [0] * 8000 + [12000] * 800 + [0] * 8000
            w.writeframes(struct.pack(f"<{len(frames)}h", *frames))
        out = beat_map.beat_map(path)
        self.assertTrue(any(0.9 < b < 1.2 for b in out["beats"]))
