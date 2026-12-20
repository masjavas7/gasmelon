#!/usr/bin/env python3
"""Test alat P2: sinkronisasi skill dan estimasi kuota."""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import estimate_quota  # noqa: E402
import sync_skills  # noqa: E402


class TestSyncSkills(unittest.TestCase):
    def test_diff_dan_sync(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "src"
            tgt = Path(tmp) / "tgt"
            (src / "skill-a").mkdir(parents=True)
            (src / "skill-a" / "SKILL.md").write_text("baru")
            (tgt / "skill-a").mkdir(parents=True)
            (tgt / "skill-a" / "SKILL.md").write_text("lama")
            (tgt / "skill-x").mkdir(parents=True)
            (tgt / "skill-x" / "SKILL.md").write_text("extra")
            problems = sync_skills.diff(src, tgt)
            self.assertIn(("differs", Path("skill-a/SKILL.md")),
                          problems)
            self.assertIn(("extra", Path("skill-x/SKILL.md")),
                          problems)
            copied = sync_skills.sync(src, tgt)
            self.assertEqual(copied, [Path("skill-a/SKILL.md")])
            self.assertEqual(
                (tgt / "skill-a" / "SKILL.md").read_text(), "baru")
            # extra tidak dihapus, tetapi tidak lagi differs
            self.assertEqual(sync_skills.diff(src, tgt),
                             [("extra", Path("skill-x/SKILL.md"))])


    def test_cadangan_installer_diabaikan(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "src"
            tgt = Path(tmp) / "tgt"
            (src / "skill-a").mkdir(parents=True)
            (src / "skill-a" / "SKILL.md").write_text("isi")
            (tgt / "skill-a").mkdir(parents=True)
            (tgt / "skill-a" / "SKILL.md").write_text("isi")
            bak = tgt / ".skill-a.bak-20261220-104433"
            bak.mkdir(parents=True)
            (bak / "SKILL.md").write_text("lama")
            self.assertEqual(sync_skills.diff(src, tgt), [])


class TestEstimateQuota(unittest.TestCase):
    def test_hitung_batch_dan_aset(self):
        manifest = {
            "project": {"pilot_clip_id": "K06"},
            "assets": {
                "C01": {"type": "character",
                        "reference_angles": {"front": {},
                                             "profile": {}}},
                "S01": {"type": "location",
                        "zone_plan": {"meja": {}, "pintu": {}}},
            },
            "clips": [{"clip_id": f"K{i:02d}",
                       "first_frame": {"prompt": "x"}}
                      for i in range(1, 13)],
        }
        result = estimate_quota.estimate(manifest, retake_pct=50)
        self.assertEqual(result["clips"], 12)
        self.assertEqual(result["retake_reserve"], 6)
        self.assertEqual(result["video_generations_planned"], 18)
        self.assertEqual(result["owner_message_batches"], 3)
        self.assertEqual(result["image_assets"]["total"], 16)


if __name__ == "__main__":
    unittest.main()
