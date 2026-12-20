#!/usr/bin/env python3
"""Unit test logika murni lane tools Ep.7 (audio_gate, watermark,
buat_subtitle, transcript_diff). Tanpa ffmpeg/model: cepat di CI.

Jalankan: python3 -m unittest discover -s tools/tests -v
Fixture dialog dari kasus nyata Episode 7.
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import audio_gate  # noqa: E402
import buat_subtitle  # noqa: E402
import transcript_diff as td  # noqa: E402
import watermark  # noqa: E402


def words(text, start=0.0, prob=0.9, no_speech=0.01):
    out, t = [], start
    for tok in text.split():
        out.append({"word": tok, "start": round(t, 2),
                    "end": round(t + 0.3, 2), "prob": prob,
                    "no_speech_prob": no_speech})
        t += 0.35
    return out


def line(text, line_id="L01", start=0.05):
    return ("EP07-C01", {"line_id": line_id, "speaker_id": "C15",
                         "text": text, "start_sec": start})


class TestAudioGate(unittest.TestCase):
    def test_final_ketat(self):
        self.assertEqual(audio_gate.classify_loudness(-14.16, "final"),
                         "LULOS")
        self.assertEqual(audio_gate.classify_loudness(-16.98, "final"),
                         "GAGAL")          # C06 Ep.7
        self.assertEqual(audio_gate.classify_true_peak(-1.31, "final"),
                         "LULOS")
        self.assertEqual(audio_gate.classify_true_peak(-0.18, "final"),
                         "GAGAL")          # C08 Ep.7
        self.assertEqual(audio_gate.classify_true_peak(3.24, "final"),
                         "GAGAL")          # C10 Ep.7

    def test_klip_mentah_peringatan(self):
        self.assertEqual(
            audio_gate.classify_loudness(-16.98, "klip-mentah"),
            "PERINGATAN")
        self.assertEqual(
            audio_gate.classify_true_peak(-0.18, "klip-mentah"),
            "PERINGATAN")
        self.assertEqual(
            audio_gate.classify_true_peak(3.24, "klip-mentah"), "GAGAL")
        self.assertEqual(
            audio_gate.classify_loudness(-25.0, "klip-mentah"), "GAGAL")

    def test_tidak_terukur(self):
        self.assertEqual(audio_gate.classify_loudness(None, "final"),
                         "GAGAL")
        self.assertEqual(audio_gate.classify_true_peak(None, "final"),
                         "PERINGATAN")

    def test_gate_audio_bentuk(self):
        gates = audio_gate.gate_audio(-14.0, -2.0, mode="final")
        self.assertEqual([g["status"] for g in gates], ["LULOS", "LULOS"])
        with self.assertRaises(ValueError):
            audio_gate.gate_audio(-14.0, -2.0, mode="santai")


class TestWatermarkSizes(unittest.TestCase):
    def test_basis_720(self):
        s = watermark.watermark_sizes(720)
        self.assertEqual((s["main_size"], s["credit_size"]), (30, 19))
        self.assertEqual(s["margin_x"], 24)

    def test_proporsional(self):
        s = watermark.watermark_sizes(1440)
        self.assertEqual((s["main_size"], s["credit_size"]), (60, 38))
        s = watermark.watermark_sizes(360)
        self.assertEqual((s["main_size"], s["credit_size"]), (15, 10))


class TestBuatSubtitle(unittest.TestCase):
    def test_offset_kumulatif(self):
        data = {"clips": [
            {"clip_id": "C01", "duration_sec": 10, "lines": [
                {"line_id": "L01", "text": "Ikuti lampion merah",
                 "start_sec": 0.27, "end_sec": 1.73}]},
            {"clip_id": "C02", "duration_sec": 10, "lines": [
                {"line_id": "L03", "text": "Wening liat jejak mundur",
                 "start_sec": 0.0, "end_sec": 2.08}]},
        ]}
        entries, _ = buat_subtitle.build_entries(data)
        self.assertEqual(entries[1]["start"], 10.0)
        srt = buat_subtitle.render_srt(entries)
        self.assertIn("00:00:10,000 --> 00:00:12,080", srt)

    def test_validasi_overlap_dan_cps(self):
        entries = [
            {"line_id": "A", "text": "halo", "start": 0.0, "end": 2.0},
            {"line_id": "B", "text": "x" * 60, "start": 1.0, "end": 2.0},
        ]
        errors, _ = buat_subtitle.validate_entries(entries)
        self.assertTrue(any("tumpang tindih" in e for e in errors))
        self.assertTrue(any("karakter/detik" in e for e in errors))

    def test_ambigu_dilaporkan_gagal_dilewati(self):
        data = [{"clip_id": "C01", "lines": [
            {"line_id": "L01", "text": "Ikuti lampion merah",
             "start_sec": 0.27, "end_sec": 1.73, "status": "AMBIGU"},
            {"line_id": "LX", "text": "hilang", "start_sec": 3,
             "end_sec": 4, "status": "GAGAL"}]}]
        entries, notes = buat_subtitle.build_entries(data)
        self.assertEqual(len(entries), 1)
        self.assertTrue(any("AMBIGU" in n for n in notes))
        self.assertTrue(any("LEWATI" in n for n in notes))


class TestTranscriptDiff(unittest.TestCase):
    def test_persis_lulos_dan_delta(self):
        rep = td.classify_dialogue(
            [line("Potong tali atau dentangkan", start=5.05)],
            words("Potong tali atau dentangkan", start=5.55))
        self.assertEqual(rep["status"], "LULOS")
        self.assertAlmostEqual(rep["lines"][0]["delta_sec"], 0.5)

    def test_lampion_prob_rendah_ambigu(self):
        heard = words("Ikuti lampion merah", start=0.27)
        heard[1]["prob"] = 0.08            # kasus nyata C01
        rep = td.classify_dialogue([line("Ikuti lampion merah")], heard)
        self.assertEqual(rep["status"], "AMBIGU")

    def test_token_terpecah_ambigu_bukan_lulos(self):
        rep = td.classify_dialogue(
            [line("Hitung aku dentangkan")],
            words("Saksi Dua hitung aku dentang kan"))
        self.assertEqual(rep["status"], "AMBIGU")
        rep = td.classify_dialogue(
            [line("Tarik selendangku sekarang Mas")],
            words("Tarik selain dangku sekarang Ma"))
        self.assertEqual(rep["status"], "AMBIGU")

    def test_liat_fonetik_ambigu(self):
        rep = td.classify_dialogue(
            [line("Wening lihat jejak mundur")],
            words("Wening liat jejak mundur"))
        self.assertEqual(rep["status"], "AMBIGU")

    def test_accepted_extra_sekarang(self):
        heard = words("Dentang kedua tahu namaku Sekarang", start=0.4)
        rep = td.classify_dialogue(
            [line("Dentang kedua tahu namaku")], heard,
            accepted_extra=["Sekarang"])
        self.assertEqual(rep["status"], "LULOS")
        self.assertEqual(rep["accepted_extra_found"], ["Sekarang"])
        rep2 = td.classify_dialogue(
            [line("Dentang kedua tahu namaku")], heard)
        self.assertEqual(rep2["status"], "AMBIGU")
        self.assertEqual(rep2["extra_words"], ["sekarang"])

    def test_halusinasi_outro(self):
        heard = words("Terima kasih kerana menonton", start=9.0,
                      prob=0.2, no_speech=0.66)   # kasus nyata C10
        rep = td.classify_dialogue(
            [line("Potong tali atau dentangkan")],
            words("Potong tali atau dentangkan", start=5.55) + heard)
        self.assertEqual(rep["outro_hallucinations"],
                         ["terima kasih kerana menonton"])
        self.assertTrue(rep["outro_evidence_no_speech"])
        self.assertEqual(rep["status"], "LULOS")

    def test_baris_hilang_gagal(self):
        rep = td.classify_dialogue(
            [line("Jangan sebut nama lagi")],
            words("suara jeritan warga berlarian"))
        self.assertEqual(rep["status"], "GAGAL")

    def test_konsensus_variasi(self):
        mk = lambda s: {"status": s}  # noqa: E731
        self.assertEqual(td.combine_variation_reports(
            {"vad": mk("LULOS"), "tanpa_vad": mk("LULOS"),
             "denoise": mk("AMBIGU")}), "LULOS")
        self.assertEqual(td.combine_variation_reports(
            {"vad": mk("LULOS"), "tanpa_vad": mk("AMBIGU"),
             "denoise": mk("AMBIGU")}), "AMBIGU")
        self.assertEqual(td.combine_variation_reports(
            {"vad": mk("LULOS"), "tanpa_vad": mk("LULOS"),
             "denoise": mk("GAGAL")}), "LULOS")  # denoise merusak, C12
        self.assertEqual(td.combine_variation_reports(
            {"vad": mk("GAGAL"), "tanpa_vad": mk("GAGAL"),
             "denoise": mk("GAGAL")}), "GAGAL")


if __name__ == "__main__":
    unittest.main()
