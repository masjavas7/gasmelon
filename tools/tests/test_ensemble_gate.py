#!/usr/bin/env python3
"""Test gerbang ensemble hidup (P0 2026-12-19).

Manifest sintetis minimal: checker boleh menghasilkan error lain
(rasio tempur dll), yang diasertakan adalah error ensemble spesifik
tiap mutasi. Jalankan: python3 -m unittest discover -s tools/tests -v
"""
import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from manifest_lib import check_manifest, render_clip  # noqa: E402

BLOCKING = ("Sang Pahlawan kiri menghadap kanan, Bagas kanan menghadap "
            "kiri, Sari midground belakang meja, tamu latar jauh")


def tokoh(name, tier, ref, **extra):
    asset = {
        "type": "character", "name": name,
        "reference_role": "face/costume only",
        "do_not_inherit": ["pose", "background"],
        "passport": f"{name} kostum terkunci warna khas siluet jelas",
        "voice_passport": f"suara {name} khas umur register",
        "action_signature": f"gerak {name} terkendali",
        "ensemble_tier": tier, "ref_id": ref,
        "reference_file": f"karakter/{ref.lower()}.webp",
        "sha256": "0" * 64,
        "reference_angles": {
            angle: {"reference_file":
                    f"karakter/{ref.lower()}-{angle}.webp",
                    "sha256": "0" * 64}
            for angle in ("front", "three_quarter", "profile")},
        "acting_lock": f"{name} berhenti bekerja menunduk lalu "
                       "menatap lawan perlahan",
        "reaction_signature": f"{name} menoleh kaget mulut tertutup",
    }
    asset.update(extra)
    return asset


def klip(cid, tier_a, tier_b, c_head, speakers, **ens_extra):
    refs = tier_a + tier_b + ["S01", "C07"]
    dialogue = [{
        "line_id": f"{cid}L{i}", "speaker_id": spk,
        "text": ["Bagas, saya terima.", "Pak Wiryo, duduk dulu.",
                 "Sari, catat janjinya.", "Dimas, jangan usir."][i % 4] + f" {cid}",
        "language": "id-ID", "delivery": "normal",
        "start_sec": 1 + i * 3, "end_sec": 3 + i * 3,
        "non_speakers": [s for s in tier_a + tier_b if s != spk],
        "face_to_face": True,
        "trigger": "penghinaan terlihat", "target_id": speakers[0],
        "target_visible": True, "eyeline": "mata lawan bicara",
        "effect": "taruhan menjadi publik",
    } for i, spk in enumerate(speakers)]
    ens = {
        "zone": "meja", "tier_a": tier_a, "tier_b": tier_b,
        "tier_c_headcount": c_head,
        "visible_people": len(tier_a) + len(tier_b) + c_head,
        "readable_faces": min(4, len(tier_a) + len(tier_b)),
        "blocking_lock": BLOCKING,
    }
    ens.update(ens_extra)
    return {
        "clip_id": cid, "duration_sec": 10, "function": "taruhan",
        "status": "planned", "attempts": [], "mode": "drama",
        "cut_policy": "continuous", "transition": "match_action",
        "asset_refs": refs, "depends_on": [],
        "state_in": {"pos": "kiri"}, "state_out": {"pos": "kanan"},
        "ensemble": ens,
        "shot": {"story_information": "taruhan menjadi janji publik "
                                      "disaksikan pendukung",
                 "coverage_role": "dialog", "difficulty_score": 4,
                 "retry_budget": 2, "axis_side": "left"},
        "reference_slots": [
            {"slot": i + 1, "role": "identity", "asset_id": aid}
            for i, aid in enumerate(tier_a + tier_b)],
        "spatial_separation": "wajah terpisah jelas tanpa kontak "
                              "overlap antar tokoh terbaca",
        "continuity_ledger": {
            "characters": {
                aid: {"position": "kiri meja" if aid == "C01"
                      else "midground belakang meja",
                      "costume_state": "kostum utuh kering",
                      "emotion_physical": "bahu turun napas pelan"}
                for aid in tier_a + tier_b},
            "props": {}, "movement_events": []},
        "qc_plan": {
            "person_count_expected": ens["visible_people"],
            "face_drift_checkpoints_sec": [0, 5, 10],
            "identity_assets": tier_a + tier_b,
            "prop_anchors": [{"name": "meja marmer restoran",
                              "frame_position": "foreground bawah tetap terlihat"}],
            "contact_sheet_sec": [0, 3, 6, 9]},
        "first_frame": {
            "prompt": "frame awal restoran mewah tokoh berhadapan "
                      "pendukung menyaksikan tamu latar berhenti",
            "status": "planned", "asset_refs": tier_a + tier_b,
        },
        "beats": [{
            "id": "B1", "start_sec": 0, "end_sec": 10,
            "function": "taruhan", "framing": "medium-wide",
            "camera": "locked", "action": "tokoh berhadapan di meja",
            "scale_pct": 40, "physical_facts": ["uap tudung saji"],
            "sound": ["dentang gelas"], "dialogue": dialogue,
        }],
    }


def manifest_sah():
    pilot = klip("K06", ["C01", "C03"], ["C04", "C06"], 2,
                 ["C03", "C01"], witness_required=True,
                 witness_id="C06",
                 reaction_beats=[
                     {"asset_id": "C04",
                      "reaction": "Sari menunduk malu berhenti bekerja"},
                     {"asset_id": "C06",
                      "reaction": "Bu Ratna menoleh kaget menatap Bagas"},
                 ])
    pilot["is_pilot"] = True
    pilot["first_frame"]["status"] = "approved"
    pilot["first_frame"]["reference_file"] = "first-frame-k06.webp"
    awal = klip("K01", ["C01", "C02"], ["C04"], 0, ["C01", "C02"])
    return {
        "project": {
            "title": "UJI ENSEMBLE", "style_lock": "hangat grain.",
            "format": {"aspect_ratio": "9:16", "clip_duration_sec": 10,
                       "language": "id-ID"},
            "capability": {"max_prompt_chars": 3800},
            "negative_lock": ["no text", "no watermark"],
            "ensemble_gate": True, "pilot_clip_id": "K06",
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
                "continuity_gate": "fixture gate lain"},

            "genre": "micro_drama", "generator_profile": "seedance",
            "supporting_arc_ledger": [
                {"asset_id": aid,
                 "debt_or_change": "berutang budi dan berubah sikap "
                                   "membela orang kecil",
                 "payoff_episode": "episode-04"}
                for aid in ("C04", "C05", "C06")],
            "retention_ledger": {
                "hook": "sandal jepit dihina di restoran mewah",
                "reaction_beats_planned": 2, "hook_sec": 1.5,
                "twist_position_pct": 75,
                "cliffhanger": "kakek mengenal jam berdetak mundur"},
        },
        "assets": {
            "C01": tokoh("Sang Pahlawan", "A", "REF-PAHLAWAN"),
            "C02": tokoh("Pak Wiryo", "A", "REF-WIRYO"),
            "C03": tokoh("Bagas", "A", "REF-BAGAS"),
            "C04": tokoh("Sari", "B", "REF-SARI",
                         story_function="penolong",
                         removal_test="tanpa Sari tidak ada yang "
                                      "menyambut dan melayani Wiryo"),
            "C05": tokoh("Dimas", "B", "REF-DIMAS",
                         story_function="penghalang",
                         removal_test="tanpa Dimas ancaman usir Bagas "
                                      "tidak punya tenaga nyata"),
            "C06": tokoh("Bu Ratna", "B", "REF-RATNA",
                         story_function="saksi",
                         removal_test="tanpa Bu Ratna janji Bagas "
                                      "tidak ditagih saksi publik"),
            "C07": tokoh("Tamu latar", "C", "REF-TAMU", headcount=4,
                         group_lock="pakaian pesta redup makan "
                                    "berbisik di meja latar"),
            "S01": {"type": "location", "name": "Restoran",
                    "reference_role": "space/light only",
                    "do_not_inherit": ["people"],
                    "passport": "restoran marmer lampu hangat",
                    "geography_lock": "meja tengah pintu kiri",
                    "ref_id": "REF-RESTORAN",
                    "reference_file": "lokasi/restoran.webp",
                    "sha256": "0" * 64,
                    "zone_plan": {"meja": {
                        "plate_file": "lokasi/restoran-meja.webp",
                        "sha256": "0" * 64,
                        "camera_side": "selatan sumbu meja",
                        "blocking_lock": BLOCKING}}},
        },
        "clips": [awal, pilot],
    }


def ensemble_errors(manifest):
    errors, _ = check_manifest(manifest)
    keys = ("ensemble", "ref_id", "lapis", "pendukung", "figuran",
            "first_frame", "pilot", "reaction", "witness",
            "blocking_lock", "pembicara", "story_function",
            "removal_test", "group_lock", "readable_faces",
            "visible_people", "reference_file", "sha256", "reference_angles",
            "zone_plan", "continuity_ledger", "qc_plan", "acting_lock",
            "reaction_signature", "voice_passport", "movement_events",
            "supporting_arc_ledger", "retention_ledger")
    return [e for e in errors if any(k in e for k in keys)]


class TestEnsembleGate(unittest.TestCase):
    def test_manifest_sah_tanpa_error_ensemble(self):
        self.assertEqual(ensemble_errors(manifest_sah()), [])

    def test_render_memuat_baris_ensemble(self):
        m = manifest_sah()
        prompt = render_clip(m, m["clips"][1])
        self.assertIn("ENSEMBLE:", prompt)
        self.assertIn("exactly 6 people visible", prompt)
        self.assertIn("REF-SARI", prompt)

    def test_tiga_orang_saja_gagal(self):
        m = manifest_sah()
        for aid in ("C04", "C05", "C06", "C07"):
            del m["assets"][aid]
        self.assertTrue(any("lapis B" in e
                            for e in ensemble_errors(m)))

    def test_pendukung_tanpa_fungsi_gagal(self):
        m = manifest_sah()
        del m["assets"]["C04"]["story_function"]
        del m["assets"]["C04"]["removal_test"]
        errs = ensemble_errors(m)
        self.assertTrue(any("story_function" in e for e in errs), errs)
        self.assertTrue(any("removal_test" in e for e in errs), errs)

    def test_tiga_pembicara_gagal(self):
        m = manifest_sah()
        m["clips"][1]["beats"][0]["dialogue"].append({
            "line_id": "K06L9", "speaker_id": "C04",
            "text": "Sari ikut bicara di beat sama",
            "language": "id-ID", "delivery": "normal",
            "start_sec": 7, "end_sec": 9, "non_speakers": [],
            "trigger": "x", "target_id": "C01",
            "target_visible": True, "eyeline": "mata Sang Pahlawan",
            "effect": "y"})
        self.assertTrue(any("pembicara" in e
                            for e in ensemble_errors(m)))

    def test_wajah_dan_orang_berlebih_gagal(self):
        m = manifest_sah()
        m["clips"][1]["ensemble"]["readable_faces"] = 5
        m["clips"][1]["ensemble"]["tier_c_headcount"] = 4
        m["clips"][1]["ensemble"]["visible_people"] = 8
        errs = ensemble_errors(m)
        self.assertTrue(any("readable_faces" in e for e in errs), errs)
        self.assertTrue(any("visible_people" in e for e in errs), errs)

    def test_matriks_tidak_jujur_gagal(self):
        m = manifest_sah()
        m["clips"][1]["ensemble"]["visible_people"] = 3
        self.assertTrue(any("matriks harus jujur" in e
                            for e in ensemble_errors(m)))

    def test_blocking_zona_berbeda_gagal(self):
        m = manifest_sah()
        m["clips"][0]["ensemble"]["blocking_lock"] = (
            "semua tokoh bertukar sisi tanpa peristiwa terlihat jelas")
        self.assertTrue(any("blocking_lock" in e
                            for e in ensemble_errors(m)))

    def test_first_frame_hilang_gagal(self):
        m = manifest_sah()
        del m["clips"][0]["first_frame"]
        self.assertTrue(any("first_frame" in e
                            for e in ensemble_errors(m)))

    def test_pilot_bukan_beban_tertinggi_gagal(self):
        m = manifest_sah()
        m["project"]["pilot_clip_id"] = "K01"
        m["clips"][0]["is_pilot"] = True
        del m["clips"][1]["is_pilot"]
        self.assertTrue(any("pilot" in e.lower()
                            for e in ensemble_errors(m)))

    def test_ref_id_duplikat_gagal(self):
        m = manifest_sah()
        m["assets"]["C05"]["ref_id"] = "REF-SARI"
        self.assertTrue(any("duplikat" in e
                            for e in ensemble_errors(m)))

    def test_tanpa_saksi_dan_reaksi_gagal(self):
        m = manifest_sah()
        ens = m["clips"][1]["ensemble"]
        del ens["witness_required"], ens["witness_id"]
        del ens["reaction_beats"]
        errs = ensemble_errors(m)
        self.assertTrue(any("witness" in e for e in errs), errs)
        self.assertTrue(any("reaksi pendukung" in e for e in errs),
                        errs)

    def test_sheet_satu_angle_gagal(self):
        m = manifest_sah()
        del m["assets"]["C04"]["reference_angles"]["profile"]
        self.assertTrue(any("reference_angles.profile" in e
                            for e in ensemble_errors(m)))

    def test_zona_tanpa_denah_gagal(self):
        m = manifest_sah()
        del m["assets"]["S01"]["zone_plan"]
        self.assertTrue(any("zone_plan" in e
                            for e in ensemble_errors(m)))

    def test_ledger_teleport_gagal(self):
        m = manifest_sah()
        m["clips"][1]["continuity_ledger"]["characters"]["C01"][
            "position"] = "kanan pintu"
        self.assertTrue(any("movement_events" in e
                            for e in ensemble_errors(m)))

    def test_qc_plan_tidak_cocok_matriks_gagal(self):
        m = manifest_sah()
        m["clips"][1]["qc_plan"]["person_count_expected"] = 3
        m["clips"][1]["qc_plan"]["face_drift_checkpoints_sec"] = [0]
        errs = ensemble_errors(m)
        self.assertTrue(any("person_count_expected" in e
                            for e in errs), errs)
        self.assertTrue(any("face_drift" in e for e in errs), errs)

    def test_pendukung_tanpa_acting_lock_gagal(self):
        m = manifest_sah()
        del m["assets"]["C04"]["acting_lock"]
        m["assets"]["C05"]["voice_passport"] = \
            m["assets"]["C04"]["voice_passport"]
        errs = ensemble_errors(m)
        self.assertTrue(any("acting_lock" in e for e in errs), errs)
        self.assertTrue(any("voice_passport identik" in e
                            for e in errs), errs)

    def test_arc_dan_retensi_hilang_gagal(self):
        m = manifest_sah()
        del m["project"]["supporting_arc_ledger"]
        del m["project"]["retention_ledger"]
        errs = ensemble_errors(m)
        self.assertTrue(any("supporting_arc_ledger" in e
                            for e in errs), errs)
        self.assertTrue(any("retention_ledger" in e
                            for e in errs), errs)

    def test_gate_mati_hanya_peringatan(self):
        m = manifest_sah()
        m["project"]["ensemble_gate"] = False
        for aid in ("C04", "C05", "C06", "C07"):
            del m["assets"][aid]
        errors, warnings = check_manifest(m)
        self.assertFalse(any("lapis B" in e for e in errors))
        self.assertTrue(any("ensemble_gate belum menyala" in w
                            for w in warnings))


if __name__ == "__main__":
    unittest.main()
