#!/usr/bin/env python3
"""Gate universal v1.18 P0 (audit bottleneck 2026-12-21).

Ledger audio, registry klip, final-label blocker, brand null,
margin prompt error, profil kuota, preflight transkripsi,
non_speakers turunan mesin, dan entrypoint agen universal.
Jalankan: python3 -m unittest discover -s tools/tests -v
"""
import copy
import json
import subprocess
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from manifest_lib import check_manifest, plan_hash  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent.parent


def manifest_v118():
    return {
        "project": {
            "title": "Uji v1.18", "genre_primary": "superhero",
            "genre_secondary": [], "realism_mode": "stilisasi",
            "format": "vertikal_9_16", "ip_status": "orisinal",
            "publish_intent": "monetisasi",
            "capability": {"max_prompt_chars": 3800},
            "style_lock": "Live action, warm light.",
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
                g: "fixture v1.18"
                for g in ("bible_gate", "attention_gate",
                          "cinema_director_gate",
                          "story_clarity_gate",
                          "dialogue_alive_gate",
                          "continuity_gate",
                          "dialogue_gate_5pintu")},
        },
        "assets": {"C01": {
            "type": "character", "name": "Hero",
            "reference_role": "face, costume",
            "do_not_inherit": ["background"],
            "passport": "Hero with eyeglasses.",
            "voice_passport": "Calm firm voice.",
            "action_signature": "Grounded stance."}},
        "clips": [{
            "clip_id": "K01", "duration_sec": 10,
            "function": "hook", "mode": "dialog",
            "status": "planned", "asset_refs": ["C01"],
            "depends_on": [], "cut_policy": "continuous",
            "transition": "match_action",
            "state_in": {"positions": {"C01": "left"}},
            "state_out": {"positions": {"C01": "right"}},
            "beats": [{
                "id": "B1", "start_sec": 0, "end_sec": 10,
                "function": "dialog", "framing": "medium",
                "camera": "locked", "action": "Hero speaks.",
                "scale_pct": 45, "exchanges": 0,
                "contact_at_sec": [],
                "physical_facts": ["breath visible"],
                "sound": ["wind"],
                "dialogue": [{
                    "line_id": "L01", "speaker_id": "C01",
                    "text": "Bumi dijaga.", "language": "id",
                    "delivery": "tegas", "start_sec": 1,
                    "end_sec": 3, "distance": "J3",
                    "non_speakers": [], "face_to_face": True,
                    "trigger": "musuh datang", "target_id": "C01",
                    "target_visible": True,
                    "eyeline": "ke musuh",
                    "effect": "janji jelas"}]}],
            "story": {"new_info": "aturan", "carrier": "L01",
                      "consequence": "pilihan"},
            "attempts": [],
        }],
        "joins": [],
    }


def final_manifest():
    m = manifest_v118()
    clip = m["clips"][0]
    clip["attempts"] = [{
        "take_id": "K01-T1", "raw_path": "klip-mentah/K01.mp4",
        "sha256": "a" * 64, "source": "generator-uji",
        "status": "accepted"}]
    clip["audio_ledger"] = {
        "planned_lane": "native", "actual_lane": "native",
        "transcript": "Bumi dijaga.", "verdict": "pass",
        "tts_exception": None}
    m["project"]["finishing"] = {
        "subtitle_berjalan": "karaoke dari transkrip",
        "watermark": "brand null: tanpa watermark",
        "kredit": "kartu kredit akhir",
        "backsound": "skor generate proyek"}
    m["project"]["music_bible"] = {"license": "generate sendiri"}
    clip["story"]["score_cue"] = {"intensity": 3,
                                  "mood": "tegang"}
    m["outputs"] = {
        "final_path": "final/episode.mp4",
        "final_sha256": "b" * 64,
        "release_verdict": {"status": "pass",
                            "plan_hash": plan_hash(m)}}
    return m


class MigrasiBrandKuotaTest(unittest.TestCase):
    def test_manifest_lama_error_migrasi_jelas(self):
        m = manifest_v118()
        for key in ("schema_version", "brand",
                    "environment_profile"):
            del m["project"][key]
        errors, _ = check_manifest(m)
        self.assertTrue(any("migrasi v1.18" in e
                            for e in errors))

    def test_brand_null_sah_brand_pemilik_ditolak(self):
        errors, _ = check_manifest(manifest_v118())
        self.assertEqual(errors, [])
        m = manifest_v118()
        m["project"]["brand"] = {
            "name": "x", "watermark_text": "x",
            "credit_text": "x", "url": "https://lajutube.my.id/"}
        errors, _ = check_manifest(m)
        self.assertTrue(any("brand" in e for e in errors))
        m["project"]["brand"]["owner_profile_explicit"] = True
        errors, _ = check_manifest(m)
        self.assertFalse(any("lajutube" in e for e in errors))

    def test_kuota_rencana_melebihi_request_error(self):
        m = manifest_v118()
        m["project"]["environment_profile"]["quota_per_request"] = 0
        # quota 0 tidak valid; pakai rencana 2 klip > kuota 1
        m["project"]["environment_profile"]["quota_per_request"] = 1
        del m["project"]["environment_profile"]["batching"]
        clip2 = copy.deepcopy(m["clips"][0])
        clip2["clip_id"] = "K02"
        m["clips"].append(clip2)
        errors, _ = check_manifest(m)
        self.assertTrue(any("quota" in e or "kuota" in e
                            for e in errors))

    def test_native_tanpa_preflight_error(self):
        m = manifest_v118()
        m["project"]["dialogue_mode"] = "native"
        m["project"]["environment_profile"]["transcription"][
            "preflight_passed"] = False
        errors, _ = check_manifest(m)
        self.assertTrue(any("preflight" in e for e in errors))


class FinalLabelBlockerTest(unittest.TestCase):
    def test_final_bersih_lolos(self):
        errors, _ = check_manifest(final_manifest(),
                                   stage="final")
        self.assertEqual(errors, [])

    def test_motion_keyframe_tanpa_exception_diblokir(self):
        m = final_manifest()
        m["clips"][0]["attempts"][0]["status"] = "motion_keyframe"
        errors, _ = check_manifest(m, stage="final")
        self.assertTrue(errors)
        m["exceptions"] = [{
            "code": "motion_keyframe", "scope": "K01",
            "decision": "diterima pemilik sebagai deviasi",
            "by": "pemilik"}]
        errors, _ = check_manifest(m, stage="final")
        self.assertEqual(errors, [])

    def test_tts_tanpa_exception_dan_unverifiable_diblokir(self):
        m = final_manifest()
        m["clips"][0]["audio_ledger"]["actual_lane"] = "tts"
        errors, _ = check_manifest(m, stage="final")
        self.assertTrue(any("tts" in e.lower() for e in errors))
        m["clips"][0]["audio_ledger"]["tts_exception"] = {
            "reason": "dialog native kosong terbukti transkrip",
            "owner_decision": "pemilik menyetujui narator klip ini"}
        errors, _ = check_manifest(m, stage="final")
        self.assertEqual(errors, [])
        m["clips"][0]["audio_ledger"]["verdict"] = "unverifiable"
        errors, _ = check_manifest(m, stage="final")
        self.assertTrue(errors)

    def test_plan_hash_tidak_berubah_oleh_ledger(self):
        m = manifest_v118()
        before = plan_hash(m)
        m["clips"][0]["attempts"] = [{"take_id": "T1"}]
        m["outputs"] = {"final_path": "x.mp4"}
        m["warning_dispositions"] = [{"code": "W1"}]
        self.assertEqual(plan_hash(m), before)
        m["project"]["title"] = "Berubah"
        self.assertNotEqual(plan_hash(m), before)


class EntrypointTest(unittest.TestCase):
    def test_start_here_dan_core_ringkas(self):
        start = (ROOT / "START-HERE.md").read_text(
            encoding="utf-8").splitlines()
        core = (ROOT / "contract" / "CORE.md").read_text(
            encoding="utf-8").splitlines()
        self.assertLessEqual(len(start), 60)
        self.assertLessEqual(len(core), 300)
        self.assertIn("CORE.md", "\n".join(start))
        self.assertIn("dialog-mode.md",
                      (ROOT / "contract" / "CORE.md").read_text(
                          encoding="utf-8")
                      + (ROOT / "START-HERE.md").read_text(
                          encoding="utf-8"))

    def test_brand_pemilik_tidak_di_inti(self):
        # Denylist di manifest_lib adalah satu-satunya
        # kemunculan sah (penolak brand pemilik).
        offenders = []
        for base in ("skills", "contract"):
            for path in (ROOT / base).rglob("*"):
                if path.is_file() and path.suffix in (
                        ".md", ".yaml", ".json"):
                    text = path.read_text(
                        encoding="utf-8", errors="ignore")
                    if "lajutube" in text.lower():
                        offenders.append(str(path))
        self.assertEqual(offenders, [])

    def test_preflight_audio_json_jujur(self):
        proc = subprocess.run(
            [sys.executable, str(ROOT / "tools"
                                 / "preflight_audio.py"),
             "--model", "model-tidak-ada-xyz"],
            capture_output=True, text=True)
        data = json.loads(proc.stdout)
        self.assertIn("ok", data)
        self.assertIn("checks", data)
        if not data["ok"]:
            self.assertEqual(proc.returncode, 1)


if __name__ == "__main__":
    unittest.main()
