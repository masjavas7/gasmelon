#!/usr/bin/env python3
"""Gate realisme fotorealistik keyframe-first (2026-12-20).

Vonis pemilik: pilot 4 genre sangat terlihat AI karena alur
text-to-video tanpa keyframe melanggar aturan repo sendiri.
Tes ini menegakkan penolakannya di mesin: klip tokoh non-crowd
fotorealistik wajib image_to_video dari keyframe approved +
reference_file tokoh; kata look-AI di style ditolak; compiler
menolak render bahkan dengan --force.
Jalankan: python3 -m unittest tools.tests.test_realisme_gate
atau python3 -m unittest discover -s tools/tests -v
"""
import copy
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from manifest_lib import (  # noqa: E402
    BANNED_STYLE_TERMS, CAMERA_LANGUAGES, DIALOGUE_MODES,
    GENERATE_MODES, MODEL_TIERS, PHOTOREAL_DEFAULT_GENRES,
    QC_REALISM_ASPECTS, QC_REALISM_VALUES, REALISM_MODES,
    character_lock_effective, check_manifest, realism_gate_errors,
    realism_mode_of)

ROOT = Path(__file__).resolve().parent.parent.parent
FOLKLORE = ROOT / "examples" / "contoh-manifest-folklore-epik.json"
KOMEDI = ROOT / "examples" / "contoh-manifest-komedi-laga.json"


def base_manifest():
    return json.loads(FOLKLORE.read_text(encoding="utf-8"))


def errors_of(manifest):
    errors, _warnings = check_manifest(manifest,
                                       manifest_path=str(FOLKLORE))
    return errors


class TestRealismeGate(unittest.TestCase):
    def test_keyframe_approved_lolos(self):
        manifest = base_manifest()
        self.assertEqual(errors_of(manifest), [])
        self.assertEqual(
            realism_gate_errors(manifest,
                                manifest_path=str(FOLKLORE)), [])

    def test_text_only_klip_tokoh_fotorealistik_ditolak(self):
        manifest = base_manifest()
        manifest["clips"][0]["generate_mode"] = "text_to_video"
        errors = errors_of(manifest)
        self.assertTrue(any("text_to_video ditolak" in e
                            for e in errors), errors)

    def test_generate_mode_kosong_ditolak(self):
        manifest = base_manifest()
        del manifest["clips"][0]["generate_mode"]
        errors = errors_of(manifest)
        self.assertTrue(any("generate_mode wajib" in e
                            for e in errors), errors)

    def test_tanpa_keyframe_ditolak(self):
        manifest = base_manifest()
        del manifest["clips"][0]["first_frame"]
        errors = errors_of(manifest)
        self.assertTrue(any("first_frame keyframe wajib" in e
                            for e in errors), errors)

    def test_keyframe_belum_approved_ditolak_render(self):
        manifest = base_manifest()
        manifest["clips"][0]["first_frame"]["status"] = "planned"
        errors = errors_of(manifest)
        self.assertTrue(any("belum approved" in e for e in errors),
                        errors)
        self.assertTrue(realism_gate_errors(
            manifest, manifest_path=str(FOLKLORE)))
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            (tmp / "referensi").mkdir()
            for name in ("tokoh-utama.webp", "tokoh-pendamping.webp",
                         "lokasi.webp"):
                shutil.copy(ROOT / "examples" / "referensi" / name,
                            tmp / "referensi" / name)
            target = tmp / "manifest.json"
            target.write_text(json.dumps(manifest),
                              encoding="utf-8")
            proc = subprocess.run(
                [sys.executable,
                 str(ROOT / "tools" / "compile_prompts.py"),
                 str(target), "--force"],
                capture_output=True, text=True)
            self.assertEqual(proc.returncode, 1, proc.stderr)
            self.assertIn("gate realisme", proc.stderr)

    def test_compiler_render_keyframe_approved_lolos(self):
        manifest = base_manifest()
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            (tmp / "referensi").mkdir()
            for name in ("tokoh-utama.webp", "tokoh-pendamping.webp",
                         "lokasi.webp"):
                shutil.copy(ROOT / "examples" / "referensi" / name,
                            tmp / "referensi" / name)
            target = tmp / "manifest.json"
            target.write_text(json.dumps(manifest),
                              encoding="utf-8")
            proc = subprocess.run(
                [sys.executable,
                 str(ROOT / "tools" / "compile_prompts.py"),
                 str(target), "--out-dir", str(tmp / "out")],
                capture_output=True, text=True)
            self.assertEqual(proc.returncode, 0, proc.stderr)
            self.assertTrue((tmp / "out" / "C01.txt").is_file())

    def test_tanpa_reference_file_tokoh_ditolak(self):
        manifest = base_manifest()
        del manifest["assets"]["C01"]["reference_file"]
        del manifest["assets"]["C01"]["sha256"]
        errors = errors_of(manifest)
        self.assertTrue(any("wajib reference_file" in e
                            for e in errors), errors)

    def test_kata_larangan_look_ai_ditolak(self):
        manifest = base_manifest()
        manifest["project"]["style_lock"] += (
            ", perfect flawless skin, ultra detailed 8K "
            "masterpiece, hyper realistic HDR, glass skin, "
            "epic drone, perfect gimbal")
        errors = errors_of(manifest)
        for term in ("perfect", "flawless", "ultra detailed", "8k",
                     "masterpiece", "hyper realistic", "hdr",
                     "glass skin", "epic drone", "perfect gimbal"):
            self.assertTrue(
                any(f"terlarang '{term}'" in e for e in errors),
                (term, errors))

    def test_kontradiksi_photorealistic_cartoon_physics(self):
        manifest = base_manifest()
        manifest["project"]["style_lock"] = (
            "Photorealistic comedy, cartoon physics in live action")
        errors = errors_of(manifest)
        self.assertTrue(any("kontradiktif" in e for e in errors),
                        errors)

    def test_character_lock_default_dan_tidak_bisa_dimatikan(self):
        manifest = base_manifest()
        del manifest["project"]["realism_mode"]
        del manifest["project"]["character_lock_gate"]
        # Genre folklore_epik default fotorealistik + gate menyala.
        self.assertEqual(realism_mode_of(manifest)[0],
                         "fotorealistik")
        self.assertTrue(character_lock_effective(manifest))
        self.assertEqual(errors_of(manifest), [])
        for mutate in (
                lambda m: m["project"].update(
                    character_lock_gate=False),
                lambda m: m["project"]["not_applicable"].update(
                    character_lock_gate="contoh saja")):
            blocked = copy.deepcopy(manifest)
            mutate(blocked)
            errors = errors_of(blocked)
            self.assertTrue(
                any("tidak boleh dimatikan" in e for e in errors),
                errors)
            self.assertTrue(character_lock_effective(blocked))

    def test_qc_gagal_plus_approved_ditolak(self):
        manifest = base_manifest()
        qc = manifest["clips"][0]["first_frame"]["keyframe_qc"]
        qc["kulit"] = "gagal"
        errors = errors_of(manifest)
        self.assertTrue(any("kulit=gagal" in e for e in errors),
                        errors)

    def test_stilisasi_text_to_video_tidak_ditolak_realisme(self):
        manifest = json.loads(KOMEDI.read_text(encoding="utf-8"))
        self.assertEqual(manifest["project"]["realism_mode"],
                         "stilisasi")
        self.assertEqual(
            realism_gate_errors(manifest,
                                manifest_path=str(KOMEDI)), [])
        errors, _warnings = check_manifest(
            manifest, manifest_path=str(KOMEDI))
        self.assertEqual(errors, [])

    def test_scale_anchor_raksasa_tanpa_batas_tubuh_ditolak(self):
        manifest = base_manifest()
        manifest["project"]["scale_anchor"] = (
            "8x tinggi gubuk sawah, kepala setinggi pucuk "
            "kelapa, petani foreground pembanding")
        errors = errors_of(manifest)
        self.assertTrue(any("perbandingan tubuh berbatas" in e
                            for e in errors), errors)

    def test_scale_anchor_raksasa_berbatas_tubuh_lolos(self):
        manifest = base_manifest()
        self.assertIn("lengan bawah raksasa",
                      manifest["project"]["scale_anchor"])
        self.assertEqual(errors_of(manifest), [])

    def test_paritas_schema_rules_checker(self):
        schema = json.loads(
            (ROOT / "contract" / "manifest.schema.json").read_text(
                encoding="utf-8"))
        defs = schema["$defs"]
        self.assertEqual(set(defs["realismMode"]["enum"]),
                         REALISM_MODES)
        self.assertEqual(set(defs["generateMode"]["enum"]),
                         GENERATE_MODES)
        self.assertEqual(set(defs["cameraLanguage"]["enum"]),
                         CAMERA_LANGUAGES)
        self.assertEqual(set(defs["dialogueMode"]["enum"]),
                         DIALOGUE_MODES)
        self.assertEqual(set(defs["modelTier"]["enum"]),
                         MODEL_TIERS)
        self.assertEqual(tuple(defs["qcRealism"]["required"]),
                         QC_REALISM_ASPECTS)
        self.assertEqual(
            set(defs["qcRealism"]["properties"]["kulit"]["enum"]),
            QC_REALISM_VALUES)
        rules = (ROOT / "contract" / "rules.yaml").read_text(
            encoding="utf-8")
        for value in (REALISM_MODES | GENERATE_MODES
                      | CAMERA_LANGUAGES | DIALOGUE_MODES
                      | MODEL_TIERS | PHOTOREAL_DEFAULT_GENRES
                      | set(QC_REALISM_ASPECTS)
                      | QC_REALISM_VALUES):
            self.assertIn(value, rules)
        for term in ("perfect", "flawless", "ultra detailed", "8k",
                     "masterpiece", "hyper realistic", "hdr",
                     "glass skin", "epic drone", "perfect gimbal"):
            self.assertIn(term, BANNED_STYLE_TERMS)
            self.assertIn(term, rules)


if __name__ == "__main__":
    unittest.main()
