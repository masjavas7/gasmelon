#!/usr/bin/env python3
"""Pustaka bersama manifest produksi video: muat, estimasi tuturan
Bahasa Indonesia, render prompt deterministik, dan checker pra-generate.

Manifest JSON adalah sumber kebenaran; prompt final adalah hasil render,
bukan dokumen yang diedit bebas. Hanya pustaka standar Python.

Skema ringkas:
  project: title, format (enum vertikal_9_16|horizontal_16_9|
           persegi_1_1|bioskop_2_39_1; objek lama
           {aspect_ratio, clip_duration_sec, language} tetap sah),
           genre_primary/genre_secondary[] lintas genre (genre lama
           dipetakan jadi primer), ip_status, publish_intent,
           generate_budget, not_applicable{gate: alasan},
           capability{max_prompt_chars,...}, style_lock, negative_lock[]
  assets:  {C01|S01|P01: type, name, reference_role, do_not_inherit[],
           passport, voice_passport/action_signature (tokoh),
           geography_lock (lokasi)}
  clips:   [{clip_id, duration_sec=10, function, asset_refs[], depends_on[],
             status, mode (gang|tempur|drama|statis|...), gang (bool),
             cut_policy (continuous|cut_on_impact),
             transition (match_action|match_impact|match_object),
             state_in{}, beats[], state_out{}, attempts[]}]
  assets boleh memuat reference_file (relatif folder manifest) + sha256;
  bila ada, checker memverifikasi file dan hash-nya.
  beats:   [{id, start_sec, end_sec, function, framing, camera, action,
             scale_pct, exchanges, contact_at_sec[], physical_facts[],
             sound[], dialogue[], prop_transitions[]}]
  dialogue HANYA di beats[].dialogue[] (level klip ditolak):
           [{line_id, speaker_id, text, language, delivery(enum),
             start_sec, end_sec, non_speakers[], trigger, target_id,
             target_visible, eyeline, effect}]  # uji dialog 5 pintu
  story per klip: {new_info, carrier, consequence}  # tempur bercerita
  klip tempur: mode, combat_evidence{beat_id, at_sec}, resistance{},
               continuity{first_frame_ref, cause_effect, screen_direction}
  Episode baru = project.dialogue_gate_5pintu dan/atau
  tempur_dialog_gate true (salah satu menyalakan keduanya): field
  wajib kosong = ERROR. Tanpa gate (manifest lama) field yang sama
  hanya PERINGATAN; frasa dialog terlarang pemilik selalu ERROR.
  Mode Hero Kilat vs Monster Kejam = project.hero_kilat_gate true
  (opt-in, pelajaran Ep.7): per klip wajib 7 field ledger
  (hero_impacts, hero_positions, monster_kills, destruction,
  casualty_ledger, destruction_ledger, cruelty_beat);
  hero_impacts harus sama total beats[].contact_at_sec; klip
  hero_kilat:true wajib 6-9 kontak, klip hero_kilat:false wajib
  ledger_exempt_reason >=3 kata; ledger_cumulative
  {bitten, transformed, killed} bila ada wajib monoton dan
  selisih bitten/transformed konsisten neck_bites/
  zombie_transformations; klip horde/hero_kilat wajib
  monster_kills>0 atau destruction non-kosong. Tanpa gate hanya
  PERINGATAN (manifest lama tidak rusak retroaktif). Flag
  hero_kilat / ledger_cumulative yang belum eksplisit saat gate
  menyala = peringatan migrasi, bukan error.
  Ensemble hidup = project.ensemble_gate true (P0 2026-12-19):
  cast registry ref_id REF-* semua aset, tokoh ensemble_tier A/B/C
  (A 1-3, B 2-4 ber-story_function+removal_test, C figuran total
  3-8 ber-group_lock), matriks clips[].ensemble per klip (zona,
  tier_a/tier_b, tier_c_headcount, readable_faces<=4,
  visible_people<=6 dan sama A+B+C, blocking_lock verbatim per
  zona), maks 2 pembicara/klip, pendukung maks 2 baris/episode,
  >=2 reaction_beats pendukung, >=1 klip witness_required
  disaksikan lapis B, first_frame storyboard per klip, dan pilot
  project.pilot_clip_id = klip beban ensemble tertinggi dengan
  first_frame approved. Tanpa gate hanya PERINGATAN.
  Gate realisme fotorealistik (2026-12-20, vonis pemilik pilot
  terlihat AI): project.realism_mode fotorealistik|stilisasi;
  tanpa field itu genre folklore_epik/superhero default
  fotorealistik (komedi/anime keputusan pemilik terpisah, tandai
  stilisasi eksplisit). Klip tokoh non-crowd fotorealistik wajib
  generate_mode=image_to_video (text_to_video = error),
  reference_file+sha256 tiap tokoh, first_frame keyframe
  status approved + keyframe_file (alias lama reference_file) +
  approved_by/approved_at + keyframe_qc 8 aspek, motion_utama,
  human_design tokoh, dan field proyek camera_language,
  imperfection_set, dialogue_mode=voiceover_finishing,
  model_tier, credit_budget, scale_anchor. character_lock_gate
  default menyala pada mode fotorealistik dan tidak boleh
  dimatikan (false/not_applicable) untuk klip tokoh utama.
  Kata look-AI di style_lock fotorealistik = error. Compiler
  menolak render klip tokoh fotorealistik yang melanggar gate
  ini bahkan dengan --force.
  Skala terukur (2026-12-20, keyframe v1 gagal skala): subjek
  raksasa (genre folklore_epik atau scale_anchor menyebut
  raksasa/giant) wajib scale_anchor memuat perbandingan tubuh
  berbatas, mis. petani utuh <= lengan bawah raksasa; frasa
  bebas tanpa batas tubuh = error. Craft still/keyframe:
  skill still-keyframe-storyboard Bagian 6.
  v1.18 P0 universal: manifest baru (project.environment_profile
  ada, atau kunci project.brand ada, atau schema_version>=1.18)
  menyalakan gate relevan secara default; opt-out hanya lewat
  project.not_applicable{gate: alasan}. Manifest lama tanpa
  field baru = error migrasi menyebut field yang kurang (tidak
  ada mode legacy eksplisit di repo ini). Checker bertahap
  check_manifest(..., stage="plan"|"pilot"|"final"): pilot
  mewajibkan audio_ledger klip pilot verdict pass bila attempts
  ada; final adalah final-label blocker (attempt accepted,
  audio_ledger pass, TTS hanya dengan tts_exception lengkap,
  outputs.release_verdict pass + plan_hash cocok). Margin
  prompt <100 karakter = error untuk klip generate/pilot,
  peringatan untuk klip non-generate. non_speakers diturunkan
  mesin dari tokoh hadir (asset_refs/ensemble/line asset_refs)
  minus pembicara. plan_hash(manifest) mengecualikan attempts,
  audio_ledger, outputs, warning_dispositions, exceptions.
"""
import hashlib
import json
import math
import re
from datetime import date, datetime
from pathlib import Path

CLIP_DURATION = 10.0
DEFAULT_MAX_PROMPT_CHARS = 4000
STATUSES = {"planned", "checked", "pilot", "submitted", "outcome_unknown",
            "generated", "qc_pass", "qc_fail", "approved", "assembled"}
ASSET_TYPES = {"C": "character", "S": "location", "P": "prop"}
CUT_POLICIES = {"continuous", "cut_on_impact"}
TRANSITIONS = {"match_action", "match_impact", "match_object"}
GANG_MODES = {"gang", "tempur", "keroyokan", "fight"}
# Genre lintas genre (Fase 1 P0, 2026-12-20): 8 lama + 18 baru.
# Paritas persis dijaga manual dengan contract/manifest.schema.json
# ($defs/genre) dan contract/rules.yaml (genre.enum); checker belum
# membaca kedua file itu. Tes paritas:
# tools/tests/test_gate_p0_lintas_genre.py.
GENRES = {"tempur", "horor_aksi", "drama", "micro_drama",
          "edukasi", "iklan", "horor", "umum",
          "folklore_epik", "komedi_laga", "anime", "superhero",
          "romansa", "komedi", "thriller", "kriminal", "sci_fi",
          "fantasi", "sejarah", "perang", "musikal", "keluarga",
          "olahraga", "dokumenter", "religi", "bela_diri"}
# Format proyek baru (string enum) -> aspect_ratio internal.
# Objek format lama tetap diterima apa adanya (kompatibel mundur).
PROJECT_FORMATS = {"vertikal_9_16": "9:16",
                   "horizontal_16_9": "16:9",
                   "persegi_1_1": "1:1",
                   "bioskop_2_39_1": "2.39:1"}
# Gate IP P0: status hak + niat publikasi.
IP_STATUSES = {"orisinal", "lisensi_dimiliki",
               "berlisensi_tanpa_hak", "tidak_diketahui"}
PUBLISH_INTENTS = {"monetisasi", "publikasi_nonkomersial", "internal"}
# Gate yang boleh dinyatakan tidak berlaku secara eksplisit lewat
# project.not_applicable{gate: alasan}. Hanya menekan PERINGATAN
# gate-mati, tidak pernah menekan error.
NOT_APPLICABLE_GATES = {"hero_kilat_gate", "ensemble_gate",
                        "continuity_gate", "animatic_gate",
                        "story_gate", "cut_gate", "transition_gate",
                        "scale_gate", "crop_plan", "tempo_gate",
                        "character_lock_gate",
                        # v1.18: gate default-menyala manifest baru;
                        # opt-out hanya lewat not_applicable ini.
                        # Inti v1.18 (environment_profile, brand,
                        # audio_ledger, final-label) TIDAK ada di
                        # sini: tidak bisa di-opt-out.
                        "dialogue_gate_5pintu", "tempur_dialog_gate",
                        "bible_gate", "story_clarity_gate",
                        "dialogue_alive_gate", "finishing_gate",
                        "attention_gate", "cinema_director_gate",
                        "vfx_realism_gate", "combat_distance_gate"}
# Gate realisme fotorealistik (2026-12-20). Paritas manual dengan
# contract/manifest.schema.json ($defs terkait) dan
# contract/rules.yaml (realism:); checker belum membaca keduanya.
GENERATE_MODES = {"image_to_video", "text_to_video"}
REALISM_MODES = {"fotorealistik", "stilisasi"}
CAMERA_LANGUAGES = {"hp_saksi", "dokumenter", "film"}
DIALOGUE_MODES = {"voiceover_finishing", "native", "hybrid",
                  "narator_dialog_asli"}
MODEL_TIERS = {"lite", "omni"}
# Genre yang default fotorealistik tanpa realism_mode eksplisit:
# folklore pembuktian pertama, superhero adopsi orang-biasa;
# komedi-laga/anime keputusan pemilik terpisah (tandai stilisasi).
PHOTOREAL_DEFAULT_GENRES = {"folklore_epik", "superhero"}
# QC "terlihat AI?" 8 aspek (rubrik pemilik): satu aspek gagal
# pada keyframe approved = kontradiksi error, tidak dirata-rata.
QC_REALISM_ASPECTS = ("kulit", "mata", "tangan", "pakaian",
                      "cahaya", "gerak", "latar", "skala")
QC_REALISM_VALUES = {"lolos", "gagal", "belum_dinilai"}
# Kata/frasa penyebab look-AI di style_lock mode fotorealistik.
# Frasa panjang dicek sebelum kata tunggal agar "perfect gimbal"
# tidak dilaporkan dobel sebagai "perfect".
BANNED_STYLE_TERMS = ("perfect gimbal", "ultra detailed",
                      "ultra-detailed", "hyper realistic",
                      "hyper-realistic", "hyperrealistic",
                      "glass skin", "epic drone", "flawless",
                      "masterpiece", "perfect", "8k", "hdr")
# Frasa gaya yang bertabrakan dengan klaim photorealistic dalam
# satu style_lock (pilot komedi/anime: model menaati frasa ini).
CONTRADICTORY_STYLE_PHRASES = ("cartoon physics", "anime-inspired",
                               "anime inspired", "fisika kartun",
                               "game render", "video game")
# VFX tempur realistis live-action (v1.17.0, vonis pemilik
# 2026-12-20: pilot komedi/anime efek tempelan game/kartun).
# Klip tempur fotorealistik / vfx_realism_gate wajib membuktikan
# interaksi fisik efek, bukan efek bersih ditempel.
VFX_REALISM_FIELDS = ("light_interaction", "debris_wind",
                      "camera_reaction", "motion_blur",
                      "imperfect_effects", "keyframe_documentary")
COMBAT_VFX_GENRES = {"komedi_laga", "anime", "superhero",
                     "tempur", "horor_aksi"}
# Field Attention War baru saat attention_gate menyala: empat
# pertama wajib (error), dua terakhir peringatan bila hilang.
ATTENTION_REQUIRED_NEW = ("curiosity_gap", "reward_payoff",
                          "comment_trigger", "distribution_pack")
ATTENTION_WARN_NEW = ("multiplication_plan", "measurement_plan")
# Kuota generate per instruksi pemilik (rules.yaml quota).
DEFAULT_GENERATE_BUDGET = 6
GENERATOR_PROFILES = {"seedance", "kling", "veo", "runway",
                      "hailuo", "wan"}
COVERAGE_ROLES = {"master", "insert", "reaksi", "cutaway",
                  "establishing", "dialog"}
REF_ROLES = {"first_frame", "identity", "wardrobe", "location",
             "prop", "motion", "voice"}
FAILURE_CLASSES = {"transport", "filter_prompt", "filter_aset",
                   "drift_identitas", "drift_blocking",
                   "dialog_salah", "anatomi", "amalgamation",
                   "pacing", "audio"}
STATIC_MODES = {"statis", "static", "still"}
# Mode tempur dipilih SATU per klip (skill tempur-sinematik Bagian 1).
COMBAT_MODES = {"duel", "cepat", "keroyokan", "blockbuster"} | GANG_MODES
MODE_ENUM = COMBAT_MODES | {"drama", "dialog", "perjalanan", "statis",
                            "static", "still", "hook", "cliffhanger"}
# Rentang beat manifest & pertukaran tuntas per mode (gate episode baru).
MODE_BEATS = {"duel": (3, 4), "drama": (3, 4), "dialog": (3, 4),
              "cepat": (5, 6), "gang": (5, 6), "tempur": (5, 6),
              "fight": (5, 6), "keroyokan": (3, 6), "blockbuster": (4, 6)}
MODE_EXCHANGES = {"duel": (1, 1), "cepat": (4, 6), "keroyokan": (3, 3),
                  "gang": (3, 99), "tempur": (3, 99), "fight": (3, 99),
                  "blockbuster": (1, 99)}
FRAMING_ENUM = {"extreme-wide", "wide", "wide-medium", "medium-wide",
                "medium", "medium-close", "close-up", "insert",
                "insert-close-up", "macro", "pov", "over-shoulder",
                "low-angle", "high-angle", "top-down"}
INSERT_FRAMINGS = {"close-up", "insert", "insert-close-up", "macro"}
STATE_BREAK_TYPES = {"time_skip", "location_jump", "accepted_take_differs"}
DEFAULT_MAX_DIALOGUE_TURNS = 12
MAX_PROMPT_CHARS_NEW = 3800  # terukur Ep.3; episode baru wajib <= ini
REACTION_SEC = 0.3  # jeda reaksi pendengar sesudah baris (jendela dialog)
CONTACT_GUARD_SEC = 0.2  # dialog tidak boleh dalam +-0,2 dtk dari kontak
ASPECT_RATIOS = {"2.39:1", "21:9", "16:9", "4:3", "3:2", "1:1",
                 "4:5", "3:4", "2:3", "9:16"}
CROP_METHODS = {"center_crop", "crop", "pad", "letterbox", "none"}
# 7 field ledger Hero Kilat per klip (skill tempur-sinematik /
# kompilator-narasi-prompt); ditegakkan checker bila
# project.hero_kilat_gate true (Ep.7: sebelumnya 0 validasi).
LEDGER_FIELDS = ("hero_impacts", "hero_positions", "monster_kills",
                 "destruction", "casualty_ledger", "destruction_ledger",
                 "cruelty_beat")
LEDGER_LINE_MAX = 90  # baris LEDGER hasil render maks karakter
PROMPT_MARGIN_WARN = 100  # peringatan dini margin prompt (karakter)
PROMPT_MARGIN_WARN_PCT = 0.03
# v1.18: margin <100 = error klip generate/pilot (margin 9 pilot
# K11 lolos sebagai peringatan di Episode 1); klip non-generate
# tetap peringatan karena prompt-nya tidak dibakar ke generator.
PROMPT_MARGIN_ERROR = 100
# --- v1.18 P0 universal: skema bersama ---
CHECK_STAGES = ("plan", "pilot", "final")
ATTEMPT_STATUSES = {"accepted", "rejected", "forced_pass",
                    "motion_keyframe"}
AUDIO_ACTUAL_LANES = {"native", "tts", "empty", "unverified",
                      "narator", "narator_dialog_asli"}
AUDIO_VERDICTS = {"pass", "fail", "unverifiable"}
RELEASE_VERDICTS = {"pass", "fail", "unverifiable"}
# String brand pemilik repo; di project.brand hanya sah bila
# brand.owner_profile_explicit=true (profil pemilik eksplisit).
OWNER_BRAND_STRINGS = ("lajutube", "facebook.com/masjavas")
# Kunci volatil yang dikecualikan plan_hash di level mana pun:
# mencatat hasil/disposisi tidak membatalkan approval rencana.
PLAN_HASH_EXCLUDED_KEYS = {"attempts", "audio_ledger", "outputs",
                           "warning_dispositions", "exceptions",
                           "verdict_events", "verdict_event"}
# Frasa dialog terlarang pemilik, dicocokkan pada teks ternormalisasi
# (huruf kecil, tanda baca dibuang): varian kapital/tanda baca tertangkap.
FORBIDDEN_DIALOGUE = [
    re.compile(r"\bantre\b.*\bsatu satu\b"),
    re.compile(r"^antre( dulu| saja)?$"),
    re.compile(r"^satu satu( saja)?$"),
    re.compile(r"^sudah berikutnya( siapa)?$"),
    re.compile(r"^siapa lagi$"),
    re.compile(r"^berikutnya( siapa)?$"),
]
# Frasa absolut di style_lock yang bertabrakan dengan cut_policy klip.
STYLE_NO_CUT = ("no cuts", "no cut", "continuous take", "single take",
                "one continuous", "tanpa potong", "tanpa cut")
STYLE_CUT = ("cut on impact", "rapid cuts", "cut every", "potong pada dampak",
             "potong tiap")
STYLE_CUT_QUALIFIER = ("cut_policy", "only where ordered",
                       "sesuai cut_policy")

# Suku kata per detik per jenis delivery. Kalibrasi bukti pilot
# folklore Omni Flash 2026-12-20 (owner: 3 baris tersampaikan utuh
# dalam 10,03 dtk): teriak 6,2 terkonfirmasi, tegas 5,8->6,4,
# emosional 5,4->5,9. Rate lain tetap hipotesis kerja.
# Enum tertutup delivery dialog episode baru. "deadpan" di sini hanya
# kualitas suara datar, BUKAN template dialog (dilarang pemilik).
DELIVERY_RATES = {
    "pelan": 4.2, "berbisik": 4.4, "deadpan": 5.2, "emosional": 5.9,
    "narasi": 5.6, "tegas": 6.4, "normal": 6.0, "teriak": 6.2,
    "cepat": 7.0,
}
# Alias lama hanya untuk estimator manifest lama, bukan enum sah.
DELIVERY_ALIASES = {"lambat": "pelan"}
DEFAULT_RATE = 6.0
BREATH_SEC = 0.1
PAUSE_SEC = {",": 0.25, ";": 0.3, ":": 0.3, "—": 0.3, "-": 0.15,
             ".": 0.25, "!": 0.4, "?": 0.4}
ELLIPSIS_PAUSE_SEC = 0.4  # satu elipsis = satu jeda, bukan per titik


def load_manifest(path):
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    if not isinstance(data, dict):
        raise ValueError("manifest harus objek JSON")
    return data


# ---------------------------------------------------------------- estimasi
def count_syllables_id(text):
    """Hitung suku kata Bahasa Indonesia secara aproksimasi.

    Tiap gugus vokal adalah satu suku kata, kecuali diftong ai/au/ei/oi
    yang menyatu; vokal berurutan lain (ia, ua, aa) dihitung terpisah.
    Angka dibaca sebagai kata bilangan kasar: tiap digit satu suku kata.
    """
    total = 0
    for token in re.findall(r"[a-zA-Z]+|\d+", text.lower()):
        if token.isdigit():
            total += len(token)
            continue
        i = 0
        word_syllables = 0
        while i < len(token):
            if token[i] in "aiueo":
                word_syllables += 1
                if token[i:i + 2] in ("ai", "au", "ei", "oi"):
                    i += 2
                else:
                    i += 1
            else:
                i += 1
        total += max(word_syllables, 1)
    return total


def estimate_speech(text, delivery="normal"):
    """Estimasi detik tuturan: suku kata/rate + jeda tanda baca + napas."""
    delivery_key = (delivery or "normal").strip().lower()
    delivery_key = DELIVERY_ALIASES.get(delivery_key, delivery_key)
    if delivery_key in DELIVERY_RATES:
        rate = DELIVERY_RATES[delivery_key]
    else:
        # Manifest lama delivery bebas: ambil kata rate pertama yang
        # muncul; episode baru ditolak checker bila di luar enum.
        hits = [(delivery_key.find(k), v) for k, v in DELIVERY_RATES.items()
                if k in delivery_key]
        rate = min(hits)[1] if hits else DEFAULT_RATE
    syllables = count_syllables_id(text)
    words = len(re.findall(r"\S+", text))
    # Tanda baca penutup kalimat tidak menambah durasi ucap baris ini.
    pause = ELLIPSIS_PAUSE_SEC * text.count("...")
    pause += sum(PAUSE_SEC.get(ch, 0.0)
                 for ch in text.replace("...", " ").rstrip(".!?"))
    seconds = syllables / rate + pause + BREATH_SEC if syllables else 0.0
    return {"text": text, "delivery": delivery, "words": words,
            "syllables": syllables, "rate_syllables_per_sec": rate,
            "pause_sec": round(pause, 2), "seconds": round(seconds, 2)}


# ---------------------------------------------------------------- render
def _state_line(state):
    parts = []
    for key in sorted(state):
        value = state[key]
        if isinstance(value, dict):
            inner = ", ".join(f"{k}={value[k]}" for k in sorted(value))
            parts.append(f"{key}[{inner}]")
        else:
            parts.append(f"{key}={value}")
    return "; ".join(parts)


def _render_clip_base(manifest, clip, facts_per_beat=None, ledger_line=None,
                      compact=False):
    """Render dasar satu prompt; facts_per_beat memangkas fakta fisik
    per beat (kompresi budget), ledger_line disisipkan sebelum
    STATE OUT bila diberikan."""
    project = manifest.get("project", {})
    fmt = project.get("format", {})
    if isinstance(fmt, str):
        fmt = {"aspect_ratio": PROJECT_FORMATS.get(
            fmt.strip().lower(), "9:16")}
    elif not isinstance(fmt, dict):
        fmt = {}
    assets = manifest.get("assets", {})
    refs = [assets[r] for r in clip.get("asset_refs", []) if r in assets]
    lines = []
    cut_policy = clip.get("cut_policy", "continuous")
    transition = clip.get("transition", "match_action")
    if cut_policy == "cut_on_impact":
        cut_line = "cuts on impact only"
    else:
        cut_line = "one continuous take, no cuts"
    mode = str(clip.get("mode", "")).strip()
    lines.append(
        f"FORMAT: {clip.get('duration_sec', 10):g}s, "
        f"{fmt.get('aspect_ratio', '9:16')}, {cut_line}"
        + (f", mode {mode}" if mode else "")
        + f". {clip.get('function', '')}")
    if clip.get("transition"):
        lines.append(
            f"TRANSITION: {transition}, continue "
            "pose/motion; J/L 0.3-0.5s.")
    cont = clip.get("continuity") or {}
    # screen_direction dirender (generator butuh arahnya);
    # cause_effect/first_frame_ref adalah field audit/referensi.
    if cont.get("screen_direction"):
        lines.append(f"SCREEN: {cont['screen_direction']}.")
    story = clip.get("story") or {}
    if story.get("new_info") or story.get("consequence"):
        lines.append(
            f"INFO: {story.get('new_info', '')} "
            f"(carrier {story.get('carrier', '')}); "
            f"consequence: {story.get('consequence', '')}.")
    lines.append(f"STYLE: {project.get('style_lock', '')}")
    lines.append("REFS:")
    for ref_id, asset in zip(clip.get("asset_refs", []), refs):
        avoid = ", ".join(asset.get("do_not_inherit", []))
        lines.append(f"- {ref_id} {asset.get('name', '')}: "
                     f"{asset.get('reference_role', '')}; no {avoid}.")
    lines.append("LOCKS:")
    for ref_id, asset in zip(clip.get("asset_refs", []), refs):
        if asset.get("type") == "character":
            lines.append(f"- {ref_id} {asset.get('name', '')}: {asset.get('passport', '')} "
                         f"Voice: {asset.get('voice_passport', '')} "
                         f"Action: {asset.get('action_signature', '')}")
        elif asset.get("type") == "location":
            lines.append(f"- {ref_id} {asset.get('name', '')}: {asset.get('passport', '')} "
                         f"Geo: {asset.get('geography_lock', '')}")
        else:
            lines.append(f"- {ref_id} {asset.get('name', '')}: {asset.get('passport', '')}")
    ens = clip.get("ensemble") or {}
    if ens:
        def _names(ids):
            return ", ".join(
                f"{assets[i].get('name', i)} ({assets[i].get('ref_id', i)})"
                for i in ids if i in assets)
        lines.append(
            f"ENSEMBLE: zone {ens.get('zone', '')}; leads "
            f"{_names(ens.get('tier_a', []))}; supporting "
            f"{_names(ens.get('tier_b', []))} react silently, mouths "
            f"closed unless speaking; {ens.get('tier_c_headcount', 0)} "
            f"background extras; exactly {ens.get('visible_people', '?')} "
            f"people visible, at most {ens.get('readable_faces', '?')} "
            f"readable faces. Blocking: {ens.get('blocking_lock', '')}")
    lines.append(f"STATE IN: {_state_line(clip.get('state_in', {}))}")
    # DIALOG KILAT v1.11.0: tempo wajib sampai ke generator.
    # Sebelumnya tempo.segments hanya diaudit checker dan tidak
    # dirender, sehingga pilot terasa lambat saat dialog walau
    # manifestnya "cepat" (vonis pemilik 2026-12-20).
    tempo_segs = ((clip.get("tempo") or {}).get("segments")
                  if isinstance(clip.get("tempo"), dict) else None)
    if project.get("tempo_gate") and tempo_segs:
        marks = []
        for seg in tempo_segs:
            if not isinstance(seg, dict):
                continue
            mark = (f"{seg.get('start_sec', 0):g}-"
                    f"{seg.get('end_sec', 0):g}")
            if seg.get("impact"):
                mark += "!"
            if seg.get("hold"):
                mark += "hold"
            if seg.get("altitude"):
                mark += f"@{seg['altitude']}"
            marks.append(mark)
        lines.append(
            "TEMPO KILAT + TEMPUR UDARA: superhuman aerial duel "
            "above ground: fly/glide/dive, mid-air collisions, "
            "fall+recover, attacks above/below; NO ground-"
            "circling fight (max 1 brief ground seg); dialogue "
            "rides aerial exchange, never slows it; 4+ impacts, "
            "6-9 contacts, 2+ udara segs; dialogue sangat_cepat+"
            "impact+udara, aerial fast camera, hold<=1.5s; "
            "seg(!) " + " ".join(marks) + ".")
    lines.append("BEATS:")
    for beat in clip.get("beats", []):
        scale = beat.get("scale_pct")
        scale_txt = (f"; scale<={scale:g}% frame height"
                     if isinstance(scale, (int, float))
                     and not isinstance(scale, bool) else "")
        contacts = beat.get("contact_at_sec") or []
        contact_txt = ("; contact@" + ",".join(f"{c:g}s" for c in contacts
                       if isinstance(c, (int, float))) if contacts else "")
        lines.append(
            f"[{beat.get('start_sec', 0):g}-{beat.get('end_sec', 0):g}s] "
            f"{beat.get('framing', '')}; cam {beat.get('camera', '')}"
            f"{scale_txt}{contact_txt}. "
            f"{beat.get('action', '')}")
        facts = beat.get("physical_facts", [])
        if facts_per_beat is not None:
            facts = facts[:facts_per_beat]
        if facts:
            lines.append("  Facts: " + "; ".join(facts) + ".")
        for line in beat.get("dialogue", []):
            speaker = assets.get(line.get("speaker_id"), {})
            non = ", ".join(
                f"{assets.get(n, {}).get('name', n)} mouth closed and still"
                for n in line.get("non_speakers", []))
            target = assets.get(line.get("target_id"), {})
            gate_txt = ""
            if compact and (line.get("trigger") or line.get("effect")):
                # Kompresi budget: metadata 5 pintu tetap di
                # manifest/checker; prompt cukup target+eyeline.
                gate_txt = (f" [target: "
                            f"{target.get('name', line.get('target_id', ''))}"
                            + (f", eyeline {line['eyeline']}"
                               if line.get("eyeline") else "")
                            + "]")
            elif line.get("trigger") or line.get("effect"):
                gate_txt = (f" [trigger: {line.get('trigger', '')}; "
                            f"target: {target.get('name', line.get('target_id', ''))}"
                            + (f", eyeline {line['eyeline']}"
                               if line.get("eyeline") else "")
                            + f"; effect: {line.get('effect', '')}]")
            lines.append(
                f"  Dialogue [{line.get('start_sec', 0):g}-{line.get('end_sec', 0):g}s] "
                f"{speaker.get('name', line.get('speaker_id', ''))} only, "
                f"{line.get('language', 'Bahasa Indonesia')}, "
                f"{line.get('delivery', 'normal')}, exact: "
                f"\"{line.get('text', '')}\"{gate_txt}"
                + (f" Non: {non}." if non else ""))
        sounds = beat.get("sound", [])
        if sounds and not compact:
            lines.append("  Sound: " + "; ".join(sounds) + ".")
    if ledger_line:
        lines.append(ledger_line)
    lines.append(f"STATE OUT: "
                 f"{_state_line(clip.get('state_out', {}))}")
    negatives = project.get("negative_lock", [])
    if negatives:
        lines.append("NEGATIVE: " + "; ".join(negatives) + ".")
    return "\n".join(lines)


def render_all(manifest):
    return {clip.get("clip_id", f"clip-{i}"): render_clip(manifest, clip)
            for i, clip in enumerate(manifest.get("clips", []))}


def _ledger_line(clip, short=False):
    """Baris LEDGER ringkas <=90 karakter, atau None bila tidak ada
    kill/gigitan. Menggantikan pengulangan fakta ledger yang sama
    di physical_facts (pelajaran Ep.7: gigitan terbaca cengkeraman
    karena cruelty_beat tidak pernah dirender)."""
    def _int(field):
        value = clip.get(field)
        return value if isinstance(value, int) \
            and not isinstance(value, bool) else 0
    kills, bites = _int("monster_kills"), _int("neck_bites")
    if kills <= 0 and bites <= 0:
        return None
    parts = [f"hero {_int('hero_impacts')} contacts"]
    if bites > 0:
        parts.append(f"neck bite x{bites}, "
                     f"transforms x{_int('zombie_transformations')}")
    if kills > 0 and kills != bites:
        parts.append(f"monster kills x{kills}")
    line = "LEDGER: " + "; ".join(parts) + "."
    destruction = str(clip.get("destruction", "")).strip()
    if destruction and not short:
        room = LEDGER_LINE_MAX - len(line) - 1
        if room >= 8:
            tail = destruction if len(destruction) <= room \
                else destruction[:room - 1].rstrip() + "…"
            line = f"{line} {tail}"
    return line[:LEDGER_LINE_MAX]


def render_clip(manifest, clip):
    """Render satu prompt teks deterministik dari manifest + klip.

    Bila project.hero_kilat_gate menyala dan klip punya kill/
    gigitan, baris LEDGER ringkas disisipkan. Bila itu menjebol
    capability.max_prompt_chars, fakta fisik generik per beat
    dipangkas bertahap (3->2->1) lalu ekor destruction LEDGER
    dibuang, agar prompt tetap dalam budget (Ep.7 C01 margin
    hanya 10 karakter). Tanpa gate render identik perilaku lama.
    """
    project = manifest.get("project", {})
    if not project.get("hero_kilat_gate"):
        # Baris TEMPO KILAT tidak boleh menjebol budget: pangkas
        # fakta fisik generik bertahap, hukum tempo tetap utuh.
        max_chars = (project.get("capability") or {}).get(
            "max_prompt_chars")
        prompt = _render_clip_base(manifest, clip)
        if not isinstance(max_chars, int) or len(prompt) <= max_chars:
            return prompt
        for facts_per_beat in (2, 1, 0):
            prompt = _render_clip_base(
                manifest, clip, facts_per_beat=facts_per_beat)
            if len(prompt) <= max_chars:
                return prompt
        # Tahap terakhir: metadata dialog dipadatkan, hukum
        # tempo/tempur udara dan teks dialog tetap utuh.
        return _render_clip_base(manifest, clip, facts_per_beat=0,
                                 compact=True)
    ledger = _ledger_line(clip)
    if not ledger:
        return _render_clip_base(manifest, clip)
    max_chars = (project.get("capability") or {}).get("max_prompt_chars")
    prompt = _render_clip_base(manifest, clip, ledger_line=ledger)
    if not isinstance(max_chars, int) or len(prompt) <= max_chars:
        return prompt
    for facts_per_beat in (2, 1):
        prompt = _render_clip_base(manifest, clip,
                                   facts_per_beat=facts_per_beat,
                                   ledger_line=ledger)
        if len(prompt) <= max_chars:
            return prompt
    return _render_clip_base(manifest, clip, facts_per_beat=1,
                             ledger_line=_ledger_line(clip, short=True))


# Header seksi render untuk breakdown budget prompt.
PROMPT_SECTIONS = ("FORMAT", "TRANSITION", "SCREEN", "INFO", "STYLE",
                   "REFS", "LOCKS", "ENSEMBLE", "STATE IN", "TEMPO KILAT",
                   "BEATS", "LEDGER", "STATE OUT", "NEGATIVE")


def prompt_breakdown(prompt):
    """Karakter per seksi prompt hasil render; jumlah = len(prompt).

    Baris sebelum header pertama (tidak ada pada render baku)
    dihitung sebagai OTHER. Newline antar-baris dihitung ke seksi
    baris sebelumnya agar total persis.
    """
    breakdown = {}
    section = "OTHER"
    for line in prompt.split("\n"):
        for header in PROMPT_SECTIONS:
            if line.startswith(header + ":") or line == header + ":":
                section = header
                break
        breakdown[section] = breakdown.get(section, 0) + len(line) + 1
    if breakdown:  # newline terakhir tidak ada di prompt
        breakdown[section] -= 1
    return {k: v for k, v in breakdown.items() if v}


def prompt_stats(manifest, clip, max_chars=None):
    """Statistik budget satu klip: prompt_chars, margin, breakdown."""
    if max_chars is None:
        max_chars = (manifest.get("project", {}).get("capability")
                     or {}).get("max_prompt_chars",
                               DEFAULT_MAX_PROMPT_CHARS)
    prompt = render_clip(manifest, clip)
    return {"clip_id": clip.get("clip_id"),
            "prompt_chars": len(prompt),
            "max_prompt_chars": max_chars,
            "margin": max_chars - len(prompt),
            "breakdown": prompt_breakdown(prompt)}


# ---------------------------------------------------------------- checker
def _blank(value):
    return value is None or (isinstance(value, str) and not value.strip()) \
        or (isinstance(value, (list, dict)) and not value)


# Pasangan konflik sederhana: frasa negative -> kata pemicu di aksi/suara.
NEGATIVE_CONFLICTS = [
    (("no people", "tanpa orang", "no crowd", "tanpa keramaian"),
     ("crowd", "keramaian", "pasar ramai", "banyak orang")),
    (("no music", "tanpa musik"), ("music", "musik", "soundtrack")),
    (("no text", "tanpa teks"),
     ("readable sign", "papan tulisan terbaca", "tulisan terbaca")),
]


# ------------------------------------------------- gate realisme
def _norm_str(value):
    return value.strip().lower() if isinstance(value, str) else ""


def _genre_primary_of(project):
    for field in ("genre_primary", "genre"):
        norm = _norm_str(project.get(field))
        if norm in GENRES:
            return norm
    return ""


def realism_mode_of(manifest):
    """(mode_efektif, eksplisit, nilai_invalid).

    realism_mode eksplisit menang; tanpa itu genre
    folklore_epik/superhero default fotorealistik. Nilai di luar
    enum dikembalikan sebagai invalid agar checker meng-error,
    bukan diam-diam dianggap stilisasi."""
    project = manifest.get("project") if isinstance(manifest, dict) \
        else None
    if not isinstance(project, dict):
        return "", False, None
    raw = project.get("realism_mode")
    if raw is not None and not (isinstance(raw, str)
                                and not raw.strip()):
        norm = _norm_str(raw)
        if norm in REALISM_MODES:
            return norm, True, None
        return "", True, raw
    if _genre_primary_of(project) in PHOTOREAL_DEFAULT_GENRES:
        return "fotorealistik", False, None
    return "", False, None


def _is_crowd_asset(asset):
    role = _norm_str(asset.get("reference_role"))
    tier = _norm_str(asset.get("ensemble_tier")).upper()
    return tier == "C" or any(word in role for word in
                              ("crowd", "silhouette", "figuran"))


def _clip_character_ids(manifest, clip):
    """ID tokoh non-crowd klip: asset_refs + pembicara dialog."""
    assets = manifest.get("assets")
    if not isinstance(assets, dict):
        assets = {}
    ids = []

    def _add(aid):
        asset = assets.get(aid)
        if isinstance(asset, dict) \
                and asset.get("type") == "character" \
                and not _is_crowd_asset(asset) and aid not in ids:
            ids.append(aid)

    for aid in clip.get("asset_refs") or []:
        _add(aid)
    for beat in clip.get("beats") or []:
        if isinstance(beat, dict):
            for line in beat.get("dialogue") or []:
                if isinstance(line, dict):
                    _add(line.get("speaker_id"))
    return ids


def _has_main_character_clip(manifest):
    """Ada klip tokoh utama? Utama = role hero/utama/main/
    protagonis atau ensemble_tier A. Bila tidak ada tokoh yang
    ditandai utama, semua tokoh non-crowd di klip dihitung utama
    agar gate tidak bisa dihindari dengan mengosongkan role."""
    assets = manifest.get("assets")
    if not isinstance(assets, dict):
        assets = {}
    clip_chars = []
    for clip in manifest.get("clips") or []:
        if isinstance(clip, dict) \
                and clip.get("generate") is not False \
                and _norm_str(clip.get("mode")) not in STATIC_MODES:
            clip_chars.extend(_clip_character_ids(manifest, clip))
    if not clip_chars:
        return False
    for aid in clip_chars:
        asset = assets.get(aid) or {}
        role = _norm_str(asset.get("reference_role"))
        if _norm_str(asset.get("ensemble_tier")).upper() == "A" \
                or any(word in role for word in
                       ("hero", "utama", "main", "protagonis")):
            return True
    return True


def character_lock_effective(manifest):
    """character_lock_gate efektif: eksplisit true, atau default
    menyala pada realism fotorealistik (kecuali dimatikan
    eksplisit dan tidak ada klip tokoh utama)."""
    project = manifest.get("project")
    if not isinstance(project, dict):
        project = {}
    if project.get("character_lock_gate"):
        return True
    mode, _explicit, _invalid = realism_mode_of(manifest)
    if mode != "fotorealistik":
        return False
    if project.get("character_lock_gate") is False \
            and not _has_main_character_clip(manifest):
        return False
    return True


def _keyframe_file(first_frame):
    return first_frame.get("keyframe_file") \
        or first_frame.get("reference_file")


def _valid_approved_at(value):
    if not isinstance(value, str) or not value.strip():
        return False
    text = value.strip()
    try:
        date.fromisoformat(text)
        return True
    except ValueError:
        pass
    try:
        datetime.fromisoformat(text.replace("Z", "+00:00"))
        return True
    except ValueError:
        return False


def _validate_qc_realism(qc, where, errors, warnings,
                         approved=False):
    if not isinstance(qc, dict):
        errors.append(f"{where}: wajib objek 8 aspek "
                      f"{list(QC_REALISM_ASPECTS)}")
        return
    for aspect in qc:
        if aspect not in QC_REALISM_ASPECTS:
            errors.append(f"{where}: aspek {aspect!r} tidak dikenal; "
                          f"pilih dari {list(QC_REALISM_ASPECTS)}")
    belum = []
    for aspect in QC_REALISM_ASPECTS:
        value = _norm_str(qc.get(aspect))
        if value not in QC_REALISM_VALUES:
            errors.append(f"{where}.{aspect}: wajib "
                          f"{sorted(QC_REALISM_VALUES)}, dapat "
                          f"{qc.get(aspect)!r}")
        elif approved and value == "gagal":
            errors.append(f"{where}.{aspect}=gagal tetapi keyframe "
                          "status approved; satu aspek gagal = "
                          "keyframe belum lolos mata, perbaiki "
                          "keyframe atau turunkan status")
        elif approved and value == "belum_dinilai":
            belum.append(aspect)
    if belum:
        warnings.append(
            f"{where}: aspek {belum} belum_dinilai pada keyframe "
            "approved; persetujuan mata pemilik belum tercatat "
            "penuh (placeholder contoh wajib diganti penilaian "
            "asli sebelum generate)")


def _realism_gate(manifest, manifest_path=None, clip_ids=None,
                  na_suppressed=frozenset(),
                  check_reference_files=True):
    """Gate realisme: (errors, warnings, ref_reported_ids).

    Dipakai check_manifest (check_reference_files=False karena
    loop aset di sana sudah memverifikasi reference_file/sha256)
    dan compiler lewat realism_gate_errors (verifikasi penuh,
    menolak render bahkan dengan --force)."""
    errors, warnings, ref_reported = [], [], set()
    if not isinstance(manifest, dict):
        return errors, warnings, ref_reported
    project = manifest.get("project")
    assets = manifest.get("assets")
    clips = manifest.get("clips")
    if not isinstance(project, dict):
        project = {}
    if not isinstance(assets, dict):
        assets = {}
    if not isinstance(clips, list):
        clips = []
    clips = [c for c in clips if isinstance(c, dict)]
    mode, _explicit, invalid = realism_mode_of(manifest)
    if invalid is not None:
        errors.append(f"project.realism_mode {invalid!r} di luar "
                      f"enum {sorted(REALISM_MODES)}")
    foto = mode == "fotorealistik"

    def _enum_field(obj, field, where, allowed):
        raw = obj.get(field)
        if raw is None or (isinstance(raw, str)
                           and not raw.strip()):
            return ""
        norm = _norm_str(raw)
        if norm not in allowed:
            errors.append(f"{where}.{field} {raw!r} di luar enum "
                          f"{sorted(allowed)}")
            return ""
        return norm

    # Field realisme divalidasi enum/tipe-nya kapan pun terisi,
    # di mode apa pun, agar nilai ngawur tidak lolos diam-diam.
    project_generate = _enum_field(project, "generate_mode",
                                   "project", GENERATE_MODES)
    camera_language = _enum_field(project, "camera_language",
                                  "project", CAMERA_LANGUAGES)
    dialogue_mode = _enum_field(project, "dialogue_mode",
                                "project", DIALOGUE_MODES)
    model_tier = _enum_field(project, "model_tier", "project",
                             MODEL_TIERS)
    credit_budget = project.get("credit_budget")
    if credit_budget is not None and (
            not isinstance(credit_budget, int)
            or isinstance(credit_budget, bool) or credit_budget < 0):
        errors.append("project.credit_budget wajib bilangan bulat "
                      f">=0 (kredit), dapat {credit_budget!r}")
        credit_budget = None
    imperfection = project.get("imperfection_set")
    if imperfection is not None and (
            not isinstance(imperfection, list)
            or any(_blank(item) or not isinstance(item, str)
                   for item in imperfection)):
        errors.append("project.imperfection_set wajib daftar "
                      "string non-kosong (imperfection terkendali "
                      "yang diulang antar-klip)")
        imperfection = None

    def _scale_anchor_ok(value):
        return (isinstance(value, (int, float))
                and not isinstance(value, bool) and value > 0) \
            or (isinstance(value, str) and bool(value.strip()))

    scale_anchor = project.get("scale_anchor")
    if scale_anchor is not None and not _scale_anchor_ok(scale_anchor):
        errors.append("project.scale_anchor wajib angka >0 atau "
                      "string non-kosong (pembanding skala tetap "
                      f"antar-klip), dapat {scale_anchor!r}")
        scale_anchor = None
    for clip in clips:
        cid = clip.get("clip_id", "?")
        _enum_field(clip, "generate_mode", f"clip {cid}",
                    GENERATE_MODES)
        clip_anchor = clip.get("scale_anchor")
        if clip_anchor is not None:
            if not _scale_anchor_ok(clip_anchor):
                errors.append(f"clip {cid}: scale_anchor wajib "
                              "angka >0 atau string non-kosong, "
                              f"dapat {clip_anchor!r}")
            elif scale_anchor is not None \
                    and clip_anchor != scale_anchor:
                errors.append(f"clip {cid}: scale_anchor "
                              f"{clip_anchor!r} != project."
                              f"scale_anchor {scale_anchor!r}; "
                              "pembanding skala wajib tetap "
                              "antar-klip")
        if clip.get("motion_utama") is not None \
                and _blank(clip.get("motion_utama")):
            errors.append(f"clip {cid}: motion_utama kosong; satu "
                          "gerakan utama tertulis atau hapus field")
        if clip.get("qc_realism") is not None:
            _validate_qc_realism(clip["qc_realism"],
                                 f"clip {cid}.qc_realism",
                                 errors, warnings)
        ff = clip.get("first_frame")
        if ff is not None:
            if not isinstance(ff, dict):
                errors.append(f"clip {cid}: first_frame wajib objek "
                              "{prompt, status, keyframe_file, "
                              "approved_by, approved_at, "
                              "keyframe_qc}")
            else:
                if ff.get("status") is not None and _norm_str(
                        ff.get("status")) not in ("planned",
                                                  "approved"):
                    errors.append(f"clip {cid}: first_frame.status "
                                  f"{ff.get('status')!r} tidak sah; "
                                  "pilih planned|approved")
                if ff.get("keyframe_file") and ff.get("reference_file") \
                        and ff["keyframe_file"] != ff["reference_file"]:
                    errors.append(f"clip {cid}: first_frame."
                                  "keyframe_file != reference_file; "
                                  "keduanya nama file keyframe yang "
                                  "sama, pakai keyframe_file saja")
                if ff.get("approved_at") is not None and \
                        not _valid_approved_at(ff["approved_at"]):
                    errors.append(f"clip {cid}: first_frame."
                                  "approved_at wajib tanggal ISO "
                                  f"(YYYY-MM-DD), dapat "
                                  f"{ff['approved_at']!r}")
                if ff.get("keyframe_qc") is not None:
                    _validate_qc_realism(
                        ff["keyframe_qc"],
                        f"clip {cid}.first_frame.keyframe_qc",
                        errors, warnings,
                        approved=_norm_str(ff.get("status"))
                        == "approved")
    for aid, asset in assets.items():
        if not isinstance(asset, dict):
            continue
        design = asset.get("human_design")
        if design is None:
            continue
        where = f"assets.{aid}.human_design"
        if not isinstance(design, dict):
            errors.append(f"{where}: wajib objek {{umur, wajah, "
                          "pakaian_terkunci, ciri_stabil[]}")
            continue
        for field in ("umur", "wajah", "pakaian_terkunci"):
            if design.get(field) is not None \
                    and _blank(design.get(field)):
                errors.append(f"{where}.{field}: kosong")
        ciri = design.get("ciri_stabil")
        if ciri is not None and (
                not isinstance(ciri, list)
                or any(_blank(item) or not isinstance(item, str)
                       for item in ciri)):
            errors.append(f"{where}.ciri_stabil: wajib daftar "
                          "string non-kosong")

    # Kontradiksi style: klaim photorealistic + frasa kartun/anime
    # dalam satu style_lock. Error di mode fotorealistik,
    # peringatan keras di luar itu (manifest lama tidak rusak).
    style_text = _norm_str(project.get("style_lock"))
    if any(word in style_text for word in
           ("photorealistic", "photo-realistic", "fotorealistik")):
        for phrase in CONTRADICTORY_STYLE_PHRASES:
            if phrase in style_text:
                msg = (f"project.style_lock kontradiktif: "
                       f"photorealistic + {phrase!r} dalam satu "
                       "style; model menaati frasa stilisasi dan "
                       "hasilnya terlihat AI, pilih satu medium")
                if foto:
                    errors.append(msg)
                else:
                    warnings.append("PERINGATAN KERAS realisme: "
                                    + msg)
    if not foto:
        return errors, warnings, ref_reported

    # --- mode fotorealistik: penegakan penuh ---
    remaining_style = style_text
    for term in BANNED_STYLE_TERMS:
        pattern = r"(?<![a-z0-9])" + re.escape(term) \
            + r"(?![a-z0-9])"
        if re.search(pattern, remaining_style):
            errors.append(f"project.style_lock mengandung kata "
                          f"look-AI terlarang {term!r} pada mode "
                          "fotorealistik; ganti bahasa pujian "
                          "dengan bahasa kamera/cahaya nyata")
            remaining_style = re.sub(pattern, " ", remaining_style)
    for field, value in (("camera_language", camera_language),
                         ("dialogue_mode", dialogue_mode),
                         ("model_tier", model_tier)):
        if not value and project.get(field) is None:
            errors.append(f"project.{field} wajib pada mode "
                          "fotorealistik (field realisme terkunci "
                          "sebelum generate)")
    if dialogue_mode in ("native", "hybrid") and not project.get(
            "dialogue_native_owner_exception"):
        errors.append(f"project.dialogue_mode={dialogue_mode} dilarang pada "
                      "mode fotorealistik; dialog keluar klip "
                      "lewat voiceover_finishing agar bibir/suara "
                      "native tidak membocorkan terlihat-AI")
    if not imperfection:
        errors.append("project.imperfection_set wajib non-kosong "
                      "pada mode fotorealistik (1-2 imperfection "
                      "terkendali, diulang antar-klip)")
    if credit_budget is None and project.get("credit_budget") is None:
        errors.append("project.credit_budget wajib pada mode "
                      "fotorealistik (batas kredit tertulis "
                      "sebelum generate)")
    if scale_anchor is None and project.get("scale_anchor") is None:
        errors.append("project.scale_anchor wajib pada mode "
                      "fotorealistik (pembanding skala tetap "
                      "antar-klip)")
    # Skala terukur subjek raksasa: perbandingan tubuh berbatas
    # wajib tertulis, bukan frasa bebas. Pelajaran keyframe v1
    # 2026-12-20: "petani foreground pembanding" tanpa batas
    # tubuh menghasilkan petani terlalu besar dan pematang
    # sebesar jalan. Lihat still-keyframe-storyboard Bagian 6.
    _genre = _norm_str(project.get("genre_primary")) or \
        _norm_str(project.get("genre"))
    _anchor_text = scale_anchor if isinstance(scale_anchor, str) \
        else ""
    if _genre == "folklore_epik" or re.search(
            r"raksasa|giant", _anchor_text, re.IGNORECASE):
        _bound_body = re.search(
            r"(≤|<=|tidak lebih|maksimal|maks\.?|setinggi|"
            r"sebesar|lebih kecil)[^.;]{0,60}"
            r"(lengan|tangan|mata kaki|betis|telapak|kaki)"
            r"[^.;]{0,30}raksasa",
            _anchor_text, re.IGNORECASE)
        _ratio_human = re.search(
            r"\d+\s*(x|kali)[^.;]{0,40}(manusia|petani)|"
            r"(manusia|petani)[^.;]{0,40}\d+\s*(x|kali)",
            _anchor_text, re.IGNORECASE)
        if not (_bound_body or _ratio_human):
            errors.append(
                "project.scale_anchor subjek raksasa wajib "
                "memuat perbandingan tubuh berbatas terukur, "
                "mis. 'petani utuh <= lengan bawah raksasa, "
                "setinggi mata kaki raksasa'; frasa bebas "
                "seperti 'petani foreground pembanding' "
                "ditolak (still-keyframe-storyboard Bagian 6), "
                f"dapat {scale_anchor!r}")
    if _has_main_character_clip(manifest) and (
            project.get("character_lock_gate") is False
            or "character_lock_gate" in na_suppressed):
        errors.append("project.character_lock_gate tidak boleh "
                      "dimatikan (false/not_applicable) untuk klip "
                      "tokoh utama fotorealistik; gate kunci tokoh "
                      "default menyala pada mode ini")
    base_dir = Path(manifest_path).resolve().parent \
        if manifest_path else None
    for clip in clips:
        cid = clip.get("clip_id", "?")
        if clip_ids is not None and cid not in clip_ids:
            continue
        if clip.get("generate") is False \
                or _norm_str(clip.get("mode")) in STATIC_MODES:
            continue
        char_ids = _clip_character_ids(manifest, clip)
        if not char_ids:
            continue
        generate_mode = _norm_str(clip.get("generate_mode")) \
            or project_generate
        if generate_mode == "text_to_video":
            errors.append(f"clip {cid}: generate_mode="
                          "text_to_video ditolak untuk klip tokoh "
                          "non-crowd fotorealistik; wajib "
                          "image_to_video dari keyframe approved "
                          "(keyframe-first, bukan teks saja)")
        elif generate_mode != "image_to_video" \
                and clip.get("generate_mode") is None \
                and project.get("generate_mode") is None:
            errors.append(f"clip {cid}: generate_mode wajib "
                          "dinyatakan image_to_video untuk klip "
                          "tokoh non-crowd fotorealistik; mode "
                          "generate tidak boleh tidak tercatat")
        if _blank(clip.get("motion_utama")):
            errors.append(f"clip {cid}: motion_utama wajib satu "
                          "gerakan utama tertulis pada klip tokoh "
                          "fotorealistik (satu shot, satu gerakan)")
        for aid in char_ids:
            asset = assets.get(aid) or {}
            ref_file = asset.get("reference_file")
            if _blank(ref_file):
                errors.append(f"assets.{aid}: wajib reference_file "
                              "tokoh untuk klip fotorealistik "
                              f"{cid}; identitas dikunci gambar, "
                              "bukan kata-kata")
                ref_reported.add(aid)
            elif check_reference_files and base_dir is not None:
                ref_path = base_dir / str(ref_file)
                if not ref_path.is_file():
                    errors.append(f"assets.{aid}: reference_file "
                                  f"tidak ditemukan: {ref_file}")
                    ref_reported.add(aid)
                elif asset.get("sha256") and hashlib.sha256(
                        ref_path.read_bytes()).hexdigest() != \
                        str(asset["sha256"]).lower():
                    errors.append(f"assets.{aid}: sha256 "
                                  "reference_file tidak cocok")
                    ref_reported.add(aid)
            if _blank(asset.get("sha256")):
                errors.append(f"assets.{aid}: wajib sha256 "
                              "reference_file tokoh fotorealistik "
                              "agar sheet tidak berganti diam-diam")
                ref_reported.add(aid)
            design = asset.get("human_design")
            if not isinstance(design, dict) or any(
                    _blank(design.get(field)) for field in
                    ("umur", "wajah", "pakaian_terkunci")) \
                    or not design.get("ciri_stabil"):
                errors.append(f"assets.{aid}: human_design wajib "
                              "lengkap {umur, wajah, "
                              "pakaian_terkunci, ciri_stabil[]} "
                              "untuk tokoh fotorealistik (manusia "
                              "biasa dispesifikasikan, bukan "
                              "arketipe)")
        ff = clip.get("first_frame")
        if not isinstance(ff, dict) or not ff:
            errors.append(f"clip {cid}: first_frame keyframe wajib "
                          "untuk klip tokoh fotorealistik; generate "
                          "video hanya dari keyframe approved mata")
            continue
        if _norm_str(ff.get("status")) != "approved":
            errors.append(f"clip {cid}: first_frame.status "
                          f"{ff.get('status')!r} belum approved; "
                          "render prompt video ditolak sampai "
                          "keyframe disetujui mata")
        keyframe_file = _keyframe_file(ff)
        if _blank(keyframe_file):
            errors.append(f"clip {cid}: first_frame.keyframe_file "
                          "wajib (file still keyframe yang "
                          "disetujui); kosong = belum ada keyframe")
        elif base_dir is not None \
                and not (base_dir / str(keyframe_file)).is_file():
            errors.append(f"clip {cid}: first_frame.keyframe_file "
                          f"tidak ditemukan: {keyframe_file}")
        if _blank(ff.get("approved_by")):
            errors.append(f"clip {cid}: first_frame.approved_by "
                          "wajib (siapa menyetujui keyframe; "
                          "contoh placeholder wajib ditandai "
                          "contoh, bukan pemilik asli)")
        if _blank(ff.get("approved_at")):
            errors.append(f"clip {cid}: first_frame.approved_at "
                          "wajib tanggal ISO persetujuan keyframe")
        if ff.get("keyframe_qc") is None:
            errors.append(f"clip {cid}: first_frame.keyframe_qc "
                          "wajib 8 aspek "
                          f"{list(QC_REALISM_ASPECTS)} untuk "
                          "keyframe fotorealistik")
    return errors, warnings, ref_reported


def realism_gate_errors(manifest, manifest_path=None, clip_ids=None):
    """Error gate realisme saja; compiler menolak render klip
    tokoh fotorealistik yang melanggar, bahkan dengan --force."""
    project = manifest.get("project") if isinstance(manifest, dict) \
        else None
    na = project.get("not_applicable") \
        if isinstance(project, dict) else None
    na_keys = set(na) if isinstance(na, dict) else frozenset()
    errors, _warnings, _reported = _realism_gate(
        manifest, manifest_path=manifest_path, clip_ids=clip_ids,
        na_suppressed=na_keys, check_reference_files=True)
    return errors



# ------------------------------------------------- v1.18 P0 universal
def _schema_version_tuple(value):
    """(major, minor) dari '1.18'/'1.18.0'/1.18, atau None."""
    if isinstance(value, bool) or value is None:
        return None
    if isinstance(value, (int, float)):
        value = repr(value)
    if not isinstance(value, str):
        return None
    parts = value.strip().lstrip("v").split(".")
    try:
        nums = [int(p) for p in parts[:2]]
    except ValueError:
        return None
    return tuple(nums + [0] * (2 - len(nums)))


def manifest_is_v118(manifest):
    """Manifest baru v1.18: environment_profile ada, kunci brand
    ada (null sah), atau schema_version>=1.18 (project/atas)."""
    if not isinstance(manifest, dict):
        return False
    project = manifest.get("project")
    if not isinstance(project, dict):
        project = {}
    if "environment_profile" in project or "brand" in project:
        return True
    for value in (project.get("schema_version"),
                  manifest.get("schema_version")):
        version = _schema_version_tuple(value)
        if version is not None and version >= (1, 18):
            return True
    return False


def plan_hash(manifest):
    """Hash rencana: sha256 JSON kanonis manifest tanpa kunci
    volatil attempts/audio_ledger/outputs/warning_dispositions/
    exceptions (level mana pun). Mencatat hasil, disposisi
    peringatan, atau exception tidak mengubah hash approval
    rencana; mengubah dialog/beat/field rencana mengubahnya."""
    def strip(value):
        if isinstance(value, dict):
            return {k: strip(v) for k, v in value.items()
                    if k not in PLAN_HASH_EXCLUDED_KEYS}
        if isinstance(value, list):
            return [strip(v) for v in value]
        return value
    canonical = json.dumps(strip(manifest), sort_keys=True,
                           ensure_ascii=False,
                           separators=(",", ":"))
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def _clip_is_generate(clip):
    """Klip direncanakan digenerate: generate != false dan mode
    bukan still/statis (proksi yang sama dengan generate_budget)."""
    return clip.get("generate") is not False \
        and _norm_str(clip.get("mode")) not in STATIC_MODES


def _pilot_clip_ids(manifest):
    """ID klip pilot dari flag yang ada: project.pilot_clip_id,
    clips[].is_pilot/pilot true, atau status pilot."""
    project = manifest.get("project")
    if not isinstance(project, dict):
        project = {}
    ids = []
    if not _blank(project.get("pilot_clip_id")):
        ids.append(project["pilot_clip_id"])
    for clip in manifest.get("clips") or []:
        if not isinstance(clip, dict):
            continue
        if clip.get("is_pilot") is True or clip.get("pilot") is True \
                or _norm_str(clip.get("status")) == "pilot":
            if clip.get("clip_id") not in ids:
                ids.append(clip.get("clip_id"))
    return ids


def _present_character_ids(manifest, clip, line=None):
    """Tokoh hadir terhitung mesin untuk satu baris dialog:
    gabungan asset_refs klip, ensemble tier_a+tier_b, dan
    asset_refs/present_ids baris bila ada; hanya aset character
    non-crowd (tier C/figuran tidak dihitung mulut terbaca)."""
    assets = manifest.get("assets")
    if not isinstance(assets, dict):
        assets = {}
    ids = []

    def _add(aid):
        asset = assets.get(aid)
        if isinstance(asset, dict) \
                and asset.get("type") == "character" \
                and not _is_crowd_asset(asset) and aid not in ids:
            ids.append(aid)

    for aid in clip.get("asset_refs") or []:
        _add(aid)
    ensemble = clip.get("ensemble")
    if isinstance(ensemble, dict):
        for tier in ("tier_a", "tier_b"):
            for aid in ensemble.get(tier) or []:
                _add(aid)
    if isinstance(line, dict):
        for field in ("asset_refs", "present_ids", "present"):
            value = line.get(field)
            if isinstance(value, list):
                for aid in value:
                    _add(aid)
        speakers = line.get("speakers")
        if isinstance(speakers, list):
            for aid in speakers:
                _add(aid)
    return ids


def _relevant_default_gates(manifest, stage):
    """Gate yang relevan untuk manifest ini (v1.18 default
    menyala). Relevansi dari isi, bukan semua gate untuk semua
    proyek: dialog hanya bila ada dialog, tempur/tempo/vfx/
    jarak hanya klip tempur, ensemble hanya cast ramai,
    continuity hanya >1 klip, finishing hanya stage final,
    hero_kilat hanya horor/rasio tempur. bible/attention/
    cinema_director universal (fase 0-1 semua proyek)."""
    project = manifest.get("project")
    if not isinstance(project, dict):
        project = {}
    clips = [c for c in manifest.get("clips") or []
             if isinstance(c, dict)]
    genre = _genre_primary_of(project)
    genre_all = {genre} if genre else set()
    secondary = project.get("genre_secondary")
    if isinstance(secondary, list):
        genre_all |= {_norm_str(g) for g in secondary}
    has_dialogue = any(
        isinstance(beat, dict) and beat.get("dialogue")
        for clip in clips for beat in clip.get("beats") or [])
    combat_clips = any(
        _norm_str(c.get("mode")) in COMBAT_MODES or c.get("gang")
        or c.get("combat") for c in clips)
    present_counts = [len(_present_character_ids(manifest, c))
                      for c in clips]
    distinct_chars = set()
    for clip in clips:
        distinct_chars.update(_present_character_ids(manifest, clip))
    gates = {"bible_gate", "attention_gate", "cinema_director_gate"}
    if has_dialogue:
        gates |= {"dialogue_gate_5pintu", "dialogue_alive_gate",
                  "story_clarity_gate"}
    if combat_clips or genre_all & {"tempur", "horor_aksi"}:
        gates |= {"tempur_dialog_gate", "tempo_gate",
                  "vfx_realism_gate", "combat_distance_gate"}
    if genre_all & {"horor", "horor_aksi", "tempur"} or combat_clips:
        gates.add("hero_kilat_gate")
    if len(clips) > 1:
        gates.add("continuity_gate")
    if (present_counts and max(present_counts) >= 3) \
            or len(distinct_chars) >= 4:
        gates.add("ensemble_gate")
    if stage == "final":
        gates.add("finishing_gate")
    return gates


def effective_manifest(manifest, stage="plan"):
    """(manifest_efektif, errors): salinan dangkal manifest
    v1.18 dengan gate relevan default menyala. Opt-out hanya
    project.not_applicable{gate: alasan}; gate relevan yang
    dimatikan eksplisit false tanpa not_applicable = error.
    Manifest lama dikembalikan apa adanya (error migrasi
    dilaporkan check_manifest). Renderer wajib memakai hasil
    ini agar prompt yang dirender sama dengan yang dicek."""
    if not isinstance(manifest, dict) \
            or not manifest_is_v118(manifest):
        return manifest, []
    project = manifest.get("project")
    if not isinstance(project, dict):
        return manifest, []
    na = project.get("not_applicable")
    na_keys = set(na) if isinstance(na, dict) else set()
    errors = []
    effective_project = dict(project)
    for gate in sorted(_relevant_default_gates(manifest, stage)):
        value = project.get(gate)
        if gate in na_keys:
            continue
        if value is True:
            continue
        if value is False:
            errors.append(
                f"project.{gate}=false pada manifest v1.18; gate "
                "relevan default menyala, opt-out hanya lewat "
                f"project.not_applicable.{gate} dengan alasan "
                "tertulis")
            effective_project[gate] = True
        elif value is None:
            effective_project[gate] = True
        else:
            errors.append(
                f"project.{gate} wajib true/false, dapat "
                f"{value!r}; kosongkan agar default menyala "
                "atau nyatakan not_applicable beralasan")
            effective_project[gate] = True
    effective = dict(manifest)
    effective["project"] = effective_project
    return effective, errors


def _exception_recorded(manifest, clip_id, codes):
    """Exception terstruktur tercatat untuk klip/kode ini:
    exceptions[] {code, scope, decision, by} lengkap, scope
    sama clip_id atau all/final/*, code cocok salah satu."""
    for entry in manifest.get("exceptions") or []:
        if not isinstance(entry, dict):
            continue
        if _norm_str(entry.get("code")) not in codes:
            continue
        scope = str(entry.get("scope") or "").strip()
        if scope not in (str(clip_id), "all", "final", "*"):
            continue
        if not _blank(entry.get("decision")) \
                and not _blank(entry.get("by")):
            return True
    return False


def _tts_exception_complete(ledger):
    exc = ledger.get("tts_exception") if isinstance(ledger, dict) \
        else None
    return isinstance(exc, dict) \
        and not _blank(exc.get("reason")) \
        and not _blank(exc.get("owner_decision"))


def _v118_checks(manifest, stage, errors, warnings,
                 original_manifest=None):
    """Inti v1.18: migrasi, environment_profile+kuota+preflight
    transkripsi, brand, registry attempts, audio_ledger,
    disposisi/exception, dan stage pilot/final. Dipanggil
    check_manifest dengan manifest efektif; plan_hash dihitung
    dari manifest asli sebagaimana tertulis di file (gate
    default turunan mesin bukan bagian hash rencana penulis)."""
    project = manifest.get("project")
    if not isinstance(project, dict):
        project = {}
    clips = [c for c in manifest.get("clips") or []
             if isinstance(c, dict)]
    is_v118 = manifest_is_v118(manifest)
    env = project.get("environment_profile")
    if not is_v118:
        errors.append(
            "migrasi v1.18: manifest lama tanpa field baru; "
            "tambah project.environment_profile {generator, "
            "quota_per_request, quota_per_day, clip_duration_s, "
            "worker_tools[], transcription{engine, model, "
            "preflight_passed}}, project.brand (null sah bila "
            "tanpa brand, atau {name, watermark_text, "
            "credit_text, url}), dan project.schema_version "
            "\"1.18\"; gate relevan lalu default menyala dan "
            "opt-out hanya lewat not_applicable beralasan")
    else:
        if "brand" not in project:
            errors.append(
                "project.brand wajib ada pada manifest v1.18 "
                "(null sah = tanpa watermark/kredit brand; atau "
                "{name, watermark_text, credit_text, url}); "
                "brand tidak pernah diwarisi dari repo")
        if not isinstance(env, dict):
            errors.append(
                "project.environment_profile wajib objek "
                "{generator, quota_per_request, quota_per_day, "
                "clip_duration_s, worker_tools[], "
                "transcription{engine, model, "
                "preflight_passed}} pada manifest v1.18; profil "
                "lingkungan dinyatakan, bukan diasumsikan")
            env = {}

    # --- environment_profile + kuota + transkripsi ---
    quota_per_request = None
    preflight_passed = False
    if isinstance(env, dict) and env:
        if _blank(env.get("generator")) \
                or not isinstance(env.get("generator"), str):
            errors.append(
                "project.environment_profile.generator wajib "
                "string non-kosong (generator yang benar-benar "
                "dipakai proyek ini)")
        for field in ("quota_per_request", "quota_per_day"):
            value = env.get(field)
            if not isinstance(value, int) \
                    or isinstance(value, bool) or value <= 0:
                errors.append(
                    f"project.environment_profile.{field} wajib "
                    f"bilangan bulat >0, dapat {value!r}")
            elif field == "quota_per_request":
                quota_per_request = value
        duration = env.get("clip_duration_s")
        if not isinstance(duration, (int, float)) \
                or isinstance(duration, bool) or duration <= 0:
            errors.append(
                "project.environment_profile.clip_duration_s "
                f"wajib angka >0, dapat {duration!r}")
        elif float(duration) != CLIP_DURATION:
            warnings.append(
                "project.environment_profile.clip_duration_s "
                f"{duration:g} != satuan baku checker "
                f"{CLIP_DURATION:g} detik; clips[].duration_sec "
                "tetap ditegakkan "
                f"{CLIP_DURATION:g} sampai checker mendukung "
                "durasi profil lain")
        tools = env.get("worker_tools")
        if not isinstance(tools, list) or any(
                _blank(t) or not isinstance(t, str) for t in tools):
            errors.append(
                "project.environment_profile.worker_tools wajib "
                "daftar string tool yang benar-benar dimiliki "
                "worker pelaksana (boleh kosong bila dinyatakan "
                "jujur)")
            tools = []
        required_tools = project.get("required_tools")
        if isinstance(required_tools, list):
            missing_tools = [t for t in required_tools
                             if t not in tools]
            if missing_tools:
                errors.append(
                    "project.required_tools tidak dimiliki "
                    f"worker_tools: {missing_tools}; worker tanpa "
                    "tool wajib ditolak lane itu sebelum brief, "
                    "bukan substitusi diam-diam")
        transcription = env.get("transcription")
        if not isinstance(transcription, dict):
            errors.append(
                "project.environment_profile.transcription "
                "wajib objek {engine, model, preflight_passed}")
        else:
            for field in ("engine", "model", "preflight_passed"):
                if field not in transcription:
                    errors.append(
                        "project.environment_profile."
                        f"transcription.{field} wajib ada")
            if not isinstance(transcription.get("preflight_passed"),
                              bool):
                errors.append(
                    "project.environment_profile.transcription."
                    "preflight_passed wajib true/false, dapat "
                    f"{transcription.get('preflight_passed')!r}")
            preflight_passed = \
                transcription.get("preflight_passed") is True
            if preflight_passed and (
                    _blank(transcription.get("engine"))
                    or _blank(transcription.get("model"))):
                errors.append(
                    "project.environment_profile.transcription "
                    "preflight_passed=true wajib menyebut engine "
                    "dan model yang terbukti terpasang")
        if quota_per_request is not None:
            planned = sum(1 for c in clips if _clip_is_generate(c))
            batching = env.get("batching") \
                or project.get("batch_plan")
            if planned > quota_per_request and _blank(batching):
                errors.append(
                    f"kuota lingkungan terlampaui: {planned} klip "
                    "direncanakan generate > "
                    "environment_profile.quota_per_request "
                    f"{quota_per_request} tanpa batching "
                    "tercatat; catat environment_profile."
                    "batching atau project.batch_plan (pembagian "
                    "batch per request) atau kurangi rencana; "
                    "fallback gerak-keyframe tidak boleh menyusup "
                    "berlabel final")
    # Dialog native/hybrid tanpa bukti transkripsi = error plan:
    # ketiadaan model harus diketahui sebelum kuota terbakar.
    native_clips = []
    project_mode = _norm_str(project.get("dialogue_mode"))
    for clip in clips:
        clip_mode = _norm_str(clip.get("dialogue_mode")) \
            or project_mode
        ledger = clip.get("audio_ledger")
        planned_lane = _norm_str(ledger.get("planned_lane")) \
            if isinstance(ledger, dict) else ""
        if clip_mode in ("native", "hybrid", "narator_dialog_asli") \
                or planned_lane in ("native", "hybrid",
                                    "narator_dialog_asli",
                                    "native_dialog"):
            native_clips.append(clip.get("clip_id", "?"))
    if native_clips and not preflight_passed:
        errors.append(
            "dialog native/hybrid tanpa transkripsi terbukti: "
            f"klip {native_clips} memakai dialogue_mode/"
            "planned_lane native|hybrid tetapi "
            "environment_profile.transcription."
            "preflight_passed bukan true; jalankan preflight "
            "transkripsi (engine+model terbukti) sebelum "
            "generate, atau ganti mode dialog")

    # --- brand: wajib dinyatakan, default null, bukan pemilik ---
    brand = project.get("brand")
    if brand is not None:
        if not isinstance(brand, dict):
            errors.append(
                "project.brand wajib null atau objek {name, "
                "watermark_text, credit_text, url}, dapat "
                f"{brand!r}")
        else:
            for field in ("name", "watermark_text", "credit_text",
                          "url"):
                if field not in brand:
                    errors.append(
                        f"project.brand.{field} wajib ada (boleh "
                        "string kosong kecuali name)")
                elif not isinstance(brand[field], str):
                    errors.append(
                        f"project.brand.{field} wajib string, "
                        f"dapat {brand[field]!r}")
            if _blank(brand.get("name")):
                errors.append(
                    "project.brand.name wajib non-kosong bila "
                    "brand bukan null; pakai brand:null bila "
                    "memang tanpa brand")
            if brand.get("owner_profile_explicit") is not True:
                brand_text = json.dumps(
                    brand, ensure_ascii=False).lower()
                for needle in OWNER_BRAND_STRINGS:
                    if needle in brand_text:
                        errors.append(
                            "project.brand mengandung string "
                            f"brand pemilik repo {needle!r}; brand "
                            "proyek tidak diwarisi dari repo, "
                            "ganti dengan brand proyek sendiri "
                            "atau brand:null (hanya profil "
                            "pemilik eksplisit boleh memakai "
                            "brand.owner_profile_explicit=true)")

    # --- disposisi peringatan + exception terstruktur ---
    for field, required in (
            ("warning_dispositions", ("code", "decision", "by")),
            ("exceptions", ("code", "scope", "decision", "by"))):
        entries = manifest.get(field)
        if entries is None:
            continue
        if not isinstance(entries, list):
            errors.append(f"{field} wajib daftar objek "
                          f"{{{', '.join(required)}}}")
            continue
        for i, entry in enumerate(entries):
            if not isinstance(entry, dict) or any(
                    _blank(entry.get(k)) for k in required):
                errors.append(
                    f"{field}[{i}] wajib objek lengkap "
                    f"{{{', '.join(required)}}} non-kosong, "
                    f"dapat {entry!r}")

    # --- registry attempts + audio_ledger per klip ---
    pilot_ids = _pilot_clip_ids(manifest)
    for clip in clips:
        cid = clip.get("clip_id", "?")
        attempts = clip.get("attempts")
        if isinstance(attempts, list):
            seen_takes = set()
            for i, attempt in enumerate(attempts):
                awhere = f"clip {cid} attempts[{i}]"
                if not isinstance(attempt, dict):
                    errors.append(f"{awhere}: wajib objek "
                                  "{take_id, raw_path, sha256, "
                                  "source, status}")
                    continue
                if _blank(attempt.get("take_id")):
                    errors.append(f"{awhere}: take_id wajib "
                                  "non-kosong")
                elif attempt["take_id"] in seen_takes:
                    errors.append(
                        f"{awhere}: take_id duplikat "
                        f"{attempt['take_id']!r} di klip yang sama")
                else:
                    seen_takes.add(attempt["take_id"])
                status = _norm_str(attempt.get("status"))
                if status not in ATTEMPT_STATUSES:
                    errors.append(
                        f"{awhere}: status wajib salah satu "
                        f"{sorted(ATTEMPT_STATUSES)}, dapat "
                        f"{attempt.get('status')!r}")
                elif status != "rejected":
                    for field in ("raw_path", "source"):
                        if _blank(attempt.get(field)):
                            errors.append(
                                f"{awhere}: {field} wajib "
                                f"non-kosong untuk attempt "
                                f"{status} (registry sumber klip)")
                    sha = str(attempt.get("sha256") or "")
                    if not re.fullmatch(r"[0-9a-fA-F]{64}", sha):
                        errors.append(
                            f"{awhere}: sha256 wajib 64 heksa "
                            f"file mentah, dapat {sha!r}")
        ledger = clip.get("audio_ledger")
        if ledger is not None:
            lwhere = f"clip {cid} audio_ledger"
            if not isinstance(ledger, dict):
                errors.append(f"{lwhere}: wajib objek "
                              "{planned_lane, actual_lane, "
                              "transcript, verdict, "
                              "tts_exception}")
            else:
                if _blank(ledger.get("planned_lane")):
                    errors.append(f"{lwhere}.planned_lane wajib "
                                  "non-kosong (jalur audio "
                                  "direncanakan)")
                actual = _norm_str(ledger.get("actual_lane"))
                if actual not in AUDIO_ACTUAL_LANES:
                    errors.append(
                        f"{lwhere}.actual_lane wajib salah satu "
                        f"{sorted(AUDIO_ACTUAL_LANES)}, dapat "
                        f"{ledger.get('actual_lane')!r}; dua "
                        "lapisan suara (native+TTS tempelan) "
                        "tidak punya lane sah")
                verdict = _norm_str(ledger.get("verdict"))
                if verdict not in AUDIO_VERDICTS:
                    errors.append(
                        f"{lwhere}.verdict wajib salah satu "
                        f"{sorted(AUDIO_VERDICTS)}, dapat "
                        f"{ledger.get('verdict')!r}")
                exc = ledger.get("tts_exception")
                if exc is not None and not _tts_exception_complete(
                        ledger):
                    errors.append(
                        f"{lwhere}.tts_exception wajib null atau "
                        "{reason, owner_decision} lengkap "
                        "non-kosong")
                if actual == "tts" and not _tts_exception_complete(
                        ledger):
                    errors.append(
                        f"{lwhere}: actual_lane=tts tanpa "
                        "tts_exception lengkap {reason, "
                        "owner_decision}; TTS tempelan hanya sah "
                        "untuk klip dialog terbukti kosong/salah "
                        "dengan keputusan pemilik tercatat")
                if verdict == "pass" and actual in (
                        "empty", "unverified"):
                    errors.append(
                        f"{lwhere}: verdict=pass bertabrakan "
                        f"dengan actual_lane={actual}; dialog "
                        "kosong/belum terverifikasi bukan lolos")

    # --- stage pilot: bukti audio klip pilot sebelum batch ---
    if stage == "pilot":
        if not pilot_ids:
            errors.append(
                "stage=pilot: tidak ada klip pilot "
                "teridentifikasi; tandai project.pilot_clip_id "
                "atau clips[].is_pilot=true pada klip risiko "
                "terbesar sebelum batch")
        for clip in clips:
            cid = clip.get("clip_id", "?")
            if cid not in pilot_ids:
                continue
            attempts = clip.get("attempts") or []
            if not attempts:
                continue
            if all(isinstance(a, dict)
                   and _norm_str(a.get("status")) == "rejected"
                   for a in attempts):
                errors.append(
                    f"stage=pilot clip {cid}: semua attempts "
                    "rejected; pilot belum lolos, batch dilarang")
            ledger = clip.get("audio_ledger")
            if not isinstance(ledger, dict) \
                    or _norm_str(ledger.get("verdict")) != "pass":
                errors.append(
                    f"stage=pilot clip {cid}: attempts sudah ada "
                    "tetapi audio_ledger.verdict bukan pass "
                    "(audio_ledger hilang/bukan pass); "
                    "dialog pilot wajib terbukti transkrip "
                    "sebelum batch, DILEWATI/AMBIGU bukan lolos")

    # --- stage final: final-label blocker ---
    if stage == "final":
        for clip in clips:
            cid = clip.get("clip_id", "?")
            attempts = [a for a in clip.get("attempts") or []
                        if isinstance(a, dict)]
            accepted = [a for a in attempts
                        if _norm_str(a.get("status")) == "accepted"
                        and "motion_keyframe" not in _norm_str(
                            a.get("source"))]
            degraded = [a for a in attempts
                        if _norm_str(a.get("status")) in (
                            "forced_pass", "motion_keyframe")
                        or (_norm_str(a.get("status"))
                            == "accepted"
                            and "motion_keyframe" in _norm_str(
                                a.get("source")))]
            if not accepted:
                def _degraded_code(a):
                    if "motion_keyframe" in _norm_str(
                            a.get("source")):
                        return "motion_keyframe"
                    return _norm_str(a.get("status"))
                excused = any(
                    _exception_recorded(
                        manifest, cid,
                        {_degraded_code(a),
                         f"{_degraded_code(a)}_exception",
                         "final_label", "final"})
                    for a in degraded)
                if not (degraded and excused):
                    errors.append(
                        f"stage=final clip {cid}: tidak ada "
                        "attempt accepted (video asli lolos); "
                        "motion_keyframe/forced_pass tanpa "
                        "exception tercatat {code, scope, "
                        "decision, by} memblokir label final")
            ledger = clip.get("audio_ledger")
            if not isinstance(ledger, dict):
                errors.append(
                    f"stage=final clip {cid}: audio_ledger "
                    "hilang; label final wajib ledger jalur "
                    "audio per klip")
            else:
                if _norm_str(ledger.get("verdict")) != "pass":
                    errors.append(
                        f"stage=final clip {cid}: "
                        "audio_ledger.verdict wajib pass, dapat "
                        f"{ledger.get('verdict')!r}; "
                        "fail/unverifiable memblokir label final")
                has_dialogue = any(
                    isinstance(beat, dict) and beat.get("dialogue")
                    for beat in clip.get("beats") or [])
                if has_dialogue and _norm_str(
                        ledger.get("actual_lane")) in (
                        "native", "tts") \
                        and _blank(ledger.get("transcript")):
                    errors.append(
                        f"stage=final clip {cid}: klip berdialog "
                        "verdict pass wajib transcript non-kosong "
                        "sebagai bukti kata terucap")
        outputs = manifest.get("outputs")
        if not isinstance(outputs, dict):
            errors.append(
                "stage=final: outputs wajib objek {final_path, "
                "final_sha256, release_verdict{status, "
                "plan_hash}}; label final terikat hash file dan "
                "hash rencana")
        else:
            if _blank(outputs.get("final_path")):
                errors.append("stage=final: outputs.final_path "
                              "wajib non-kosong")
            final_sha = str(outputs.get("final_sha256") or "")
            if not re.fullmatch(r"[0-9a-fA-F]{64}", final_sha):
                errors.append(
                    "stage=final: outputs.final_sha256 wajib 64 "
                    f"heksa file final, dapat {final_sha!r}")
            release = outputs.get("release_verdict")
            if not isinstance(release, dict):
                errors.append(
                    "stage=final: outputs.release_verdict wajib "
                    "objek {status, plan_hash}")
            else:
                status = _norm_str(release.get("status"))
                if status not in RELEASE_VERDICTS:
                    errors.append(
                        "stage=final: outputs.release_verdict."
                        f"status wajib {sorted(RELEASE_VERDICTS)}, "
                        f"dapat {release.get('status')!r}")
                elif status != "pass":
                    errors.append(
                        "stage=final: outputs.release_verdict."
                        f"status={status} memblokir label final; "
                        "hanya pass yang boleh berlabel final")
                expected = plan_hash(original_manifest or manifest)
                if release.get("plan_hash") != expected:
                    errors.append(
                        "stage=final: outputs.release_verdict."
                        "plan_hash tidak cocok dengan rencana "
                        f"sekarang (manifest "
                        f"{release.get('plan_hash')!r}, terhitung "
                        f"{expected}); vonis rilis basi, periksa "
                        "ulang final terhadap rencana ini")

# --- v1.19: pelajaran produksi narasi-led (dialog asli + narator) ---
STAGE_VERDICTS = {"plan": "PLAN_VALID", "pilot": "READY_TO_GENERATE",
                  "final": "READY_TO_RELEASE"}
AUDIO_MAP_LANES = {"native_dialog", "narator", "tts", "ambience",
                   "musik", "hening_terencana"}
VOICE_LANES = {"native_dialog", "narator", "tts"}


def stage_verdict(stage, errors):
    """Nama vonis checker jujur per stage; plan hijau bukan siap
    generate/rilis. Gagal tetap GAGAL_<stage>."""
    if errors:
        return f"GAGAL_{str(stage).upper()}"
    return STAGE_VERDICTS.get(stage, "PLAN_VALID")


def manifest_is_v119(manifest):
    if not isinstance(manifest, dict):
        return False
    project = manifest.get("project")
    if not isinstance(project, dict):
        project = {}
    for value in (project.get("schema_version"),
                  manifest.get("schema_version")):
        version = _schema_version_tuple(value)
        if version is not None and version >= (1, 19):
            return True
    return False


def _verdict_event_ok(event):
    return isinstance(event, dict) and all(
        not _blank(event.get(k)) for k in
        ("by", "at", "scope", "kutipan_vonis", "kanal")) and bool(
        re.fullmatch(r"[0-9a-fA-F]{64}",
                     str(event.get("hash_yang_disetujui") or "")))


def _find_verdict_event(manifest, obj, scopes):
    if isinstance(obj, dict) and _verdict_event_ok(
            obj.get("verdict_event")):
        return True
    project = manifest.get("project") or {}
    for event in (project.get("verdict_events")
                  or manifest.get("verdict_events") or []):
        if _verdict_event_ok(event) and str(
                event.get("scope")).strip() in scopes:
            return True
    return False


def _v119_checks(manifest, stage, errors, warnings,
                 original_manifest=None):
    """Gate v1.19. Ketat penuh bila schema_version>=1.19; field
    baru yang hadir pada manifest lama tetap divalidasi (opt-in
    tidak boleh setengah)."""
    project = manifest.get("project")
    if not isinstance(project, dict):
        project = {}
    clips = [c for c in manifest.get("clips") or []
             if isinstance(c, dict)]
    strict = manifest_is_v119(manifest)
    mode = _norm_str(project.get("dialogue_mode"))
    has_new = any(k in project for k in (
        "narrator", "subtitle_profile", "deliverables", "posting",
        "registry_selected", "konten_sakral")) or any(
        "audio_map" in c or "retention" in c for c in clips) \
        or mode == "narator_dialog_asli"
    if not strict and not has_new:
        # Approval palsu tetap dicegah pada manifest baru v1.18:
        # approved_by contoh wajib berawalan CONTOH-.
        for clip in clips:
            ff = clip.get("first_frame") or {}
            by = str(ff.get("approved_by") or "")
            if by.lower().startswith("contoh") and not by.startswith(
                    "CONTOH-"):
                warnings.append(
                    f"clip {clip.get('clip_id', '?')}: "
                    "first_frame.approved_by placeholder wajib "
                    "berawalan CONTOH- agar tidak terbaca approval "
                    "asli")
        return

    def req(cond, msg):
        if not cond:
            errors.append(msg)

    # --- deliverables: master primary vs discovery ---
    deliverables = project.get("deliverables")
    if strict:
        req(isinstance(deliverables, list) and bool(deliverables),
            "project.deliverables wajib daftar {id, peran, primary, "
            "durasi_target_s, toleransi_s} pada v1.19; master "
            "adalah produk utama, discovery sekunder")
    if isinstance(deliverables, list):
        ids, primaries = set(), 0
        for i, d in enumerate(deliverables):
            where = f"project.deliverables[{i}]"
            if not isinstance(d, dict):
                errors.append(f"{where}: wajib objek deliverable")
                continue
            req(not _blank(d.get("id")), f"{where}.id wajib")
            if d.get("id") in ids:
                errors.append(f"{where}.id duplikat {d.get('id')!r}")
            ids.add(d.get("id"))
            req(_norm_str(d.get("peran")) in
                ("master", "discovery", "teaser"),
                f"{where}.peran wajib master|discovery|teaser")
            for f in ("durasi_target_s", "toleransi_s"):
                v = d.get(f)
                req(isinstance(v, (int, float))
                    and not isinstance(v, bool) and v >= 0
                    and (f == "toleransi_s" or v > 0),
                    f"{where}.{f} wajib angka sah")
            if d.get("primary") is True:
                primaries += 1
                req(_norm_str(d.get("peran")) == "master",
                    f"{where}: primary wajib peran master")
            actual = d.get("durasi_aktual_s")
            if actual is not None and isinstance(
                    d.get("durasi_target_s"), (int, float)):
                req(abs(float(actual) - float(d["durasi_target_s"]))
                    <= float(d.get("toleransi_s") or 0),
                    f"{where}: durasi_aktual_s {actual} di luar "
                    "target±toleransi; perubahan durasi master = "
                    "keputusan pemilik tercatat")
        req(primaries == 1,
            "project.deliverables wajib tepat satu primary:true "
            "(master); discovery tidak boleh jadi produk utama "
            "diam-diam")

    # --- narrator + voice casting gate ---
    narrator = project.get("narrator")
    if mode in ("narator_dialog_asli", "voiceover_finishing") \
            and (strict or mode == "narator_dialog_asli"):
        req(isinstance(narrator, dict),
            "project.narrator wajib {persona, voice_id, "
            "tempo_wpm_target, processing_dilarang, casting} "
            "untuk mode narator/voiceover v1.19")
    if isinstance(narrator, dict):
        for f in ("persona", "voice_id"):
            req(not _blank(narrator.get(f)),
                f"project.narrator.{f} wajib non-kosong")
        tempo = narrator.get("tempo_wpm_target")
        req(isinstance(tempo, list) and len(tempo) == 2
            and all(isinstance(x, (int, float)) for x in tempo)
            and 60 <= tempo[0] <= tempo[1] <= 220,
            "project.narrator.tempo_wpm_target wajib [min,maks] "
            "kata/menit sah")
        casting = narrator.get("casting")
        req(isinstance(casting, dict)
            and isinstance(casting.get("kandidat"), int)
            and casting["kandidat"] >= 3,
            "voice_casting_gate: narrator.casting.kandidat wajib "
            ">=3 kandidat teks uji identik sebelum narasi penuh")
        if isinstance(casting, dict):
            req(bool(re.fullmatch(
                r"[0-9a-fA-F]{64}",
                str(casting.get("vonis_hash") or "")))
                or _verdict_event_ok(casting.get("verdict_event")),
                "voice_casting_gate: casting wajib vonis_hash "
                "sha256 sampel terpilih atau verdict_event "
                "pemilik; ganti voice = casting ulang")
        pitch = narrator.get("pitch_shift_pct")
        if pitch is not None and isinstance(pitch, (int, float)) \
                and abs(float(pitch)) > 5 and not _exception_recorded(
                    manifest, "narrator",
                    {"narrator_pitch_shift", "voice_processing"}):
            errors.append(
                "project.narrator.pitch_shift_pct >±5% dilarang "
                "tanpa exception tercatat; serak/berwibawa dari "
                "pemilihan voice + naskah jeda, bukan DSP robot")

    # --- subtitle profile ---
    profile = project.get("subtitle_profile")
    if strict:
        req(isinstance(profile, dict),
            "project.subtitle_profile wajib {chunk_max_kata, "
            "all_caps, active_word_only, alignment, "
            "posisi_y_persen, timing_sumber} pada v1.19")
    if isinstance(profile, dict):
        chunk = profile.get("chunk_max_kata")
        req(isinstance(chunk, int) and 1 <= chunk <= 4,
            "subtitle_profile.chunk_max_kata wajib 1..4 "
            "(default vertikal narasi-led 3)")
        req(_norm_str(profile.get("alignment")) == "center",
            "subtitle_profile.alignment wajib center "
            "(margin kiri=kanan, merge tengah)")
        ml, mr = profile.get("margin_l"), profile.get("margin_r")
        if ml is not None or mr is not None:
            req(ml == mr,
                "subtitle_profile margin_l wajib = margin_r")
        pos = profile.get("posisi_y_persen")
        req(isinstance(pos, (int, float)) and 50 <= pos <= 95,
            "subtitle_profile.posisi_y_persen wajib 50..95 "
            "(default vertikal 83)")
        timing = _norm_str(profile.get("timing_sumber"))
        req(timing in ("word_timestamp", "alignment",
                       "interpolasi_draft"),
            "subtitle_profile.timing_sumber wajib "
            "word_timestamp|alignment|interpolasi_draft")
        if stage == "final":
            req(timing in ("word_timestamp", "alignment"),
                "stage=final: subtitle interpolasi dari naskah "
                "dilarang; timing wajib word_timestamp/alignment "
                "audio terucap terverifikasi (UNVERIFIABLE "
                "memblokir label final)")

    # --- audio_map + preservasi dialog asli + retention ---
    tanpa_wajah_run = 0
    seen_actions = {}
    for clip in clips:
        cid = clip.get("clip_id", "?")
        duration = float(clip.get("duration_sec") or CLIP_DURATION)
        has_dialogue = any(isinstance(b, dict) and b.get("dialogue")
                           for b in clip.get("beats") or [])
        amap = clip.get("audio_map")
        if mode == "narator_dialog_asli":
            req(isinstance(amap, list) and bool(amap),
                f"clip {cid}: audio_map wajib pada mode "
                "narator_dialog_asli (segmen lane bertimestamp; "
                "satu jendela satu jalur suara)")
        native_segments = []
        if isinstance(amap, list):
            voice_segments = []
            for i, seg in enumerate(amap):
                where = f"clip {cid} audio_map[{i}]"
                if not isinstance(seg, dict):
                    errors.append(f"{where}: wajib objek segmen")
                    continue
                lane = _norm_str(seg.get("lane"))
                req(lane in AUDIO_MAP_LANES,
                    f"{where}.lane wajib {sorted(AUDIO_MAP_LANES)}")
                start, end = seg.get("start_s"), seg.get("end_s")
                req(isinstance(start, (int, float))
                    and isinstance(end, (int, float))
                    and 0 <= start < end <= duration + 0.01,
                    f"{where}: start_s<end_s dalam durasi klip")
                if lane in VOICE_LANES and isinstance(
                        start, (int, float)):
                    voice_segments.append((float(start), float(end),
                                           lane))
                if lane == "native_dialog":
                    native_segments.append(seg)
                    req(_norm_str(seg.get("transcript_status")) in
                        ("terverifikasi", "unverifiable"),
                        f"{where}.transcript_status wajib "
                        "terverifikasi|unverifiable")
                    if stage == "final":
                        req(_norm_str(seg.get("transcript_status"))
                            == "terverifikasi",
                            f"stage=final {where}: dialog asli "
                            "unverifiable memblokir label final; "
                            "subtitle tidak boleh dari naskah "
                            "rencana")
                        kor = seg.get("korelasi_waveform")
                        req(isinstance(kor, (int, float))
                            and float(kor) >= 0.90,
                            f"stage=final {where}: "
                            "korelasi_waveform dialog asli vs "
                            "sumber native wajib >=0.90 sebagai "
                            "bukti dialog tidak dihapus/diganti")
            for a in range(len(voice_segments)):
                for b in range(a + 1, len(voice_segments)):
                    overlap = min(voice_segments[a][1],
                                  voice_segments[b][1]) - max(
                        voice_segments[a][0], voice_segments[b][0])
                    if overlap > 0.15:
                        errors.append(
                            f"clip {cid}: audio_map lane suara "
                            f"{voice_segments[a][2]} tumpang tindih "
                            f"{voice_segments[b][2]} {overlap:.2f} "
                            "dtk >0.15; narator wajib diam selama "
                            "dialog asli (tidak dicampur)")
        if mode == "narator_dialog_asli" and has_dialogue \
                and isinstance(amap, list) and not native_segments \
                and not _exception_recorded(
                    manifest, cid,
                    {"native_dialog_preservation",
                     "hapus_dialog_asli"}):
            errors.append(
                f"clip {cid}: klip berdialog tanpa segmen "
                "native_dialog di audio_map; menghapus/mengganti "
                "dialog asli wajib exception pemilik menyebut "
                "klip ini (dialog asli adalah jiwa film)")
        ledger = clip.get("audio_ledger") or {}
        if native_segments and _norm_str(
                ledger.get("actual_lane")) in ("tts", "empty") \
                and not _exception_recorded(
                    manifest, cid,
                    {"native_dialog_preservation",
                     "hapus_dialog_asli"}):
            errors.append(
                f"clip {cid}: audio_ledger.actual_lane="
                f"{ledger.get('actual_lane')} bertabrakan segmen "
                "native_dialog; dialog asli terhapus tanpa "
                "exception")
        # retention
        retention = clip.get("retention")
        if strict:
            req(isinstance(retention, dict),
                f"clip {cid}: retention wajib {{face_visible, "
                "pattern_interrupt} pada v1.19")
        if isinstance(retention, dict):
            face = _norm_str(retention.get("face_visible"))
            req(face in ("ya", "profil", "tangan", "tanpa_wajah"),
                f"clip {cid}: retention.face_visible wajib "
                "ya|profil|tangan|tanpa_wajah")
            req(not _blank(retention.get("pattern_interrupt")),
                f"clip {cid}: retention.pattern_interrupt wajib "
                "konkret")
            if face == "tanpa_wajah":
                tanpa_wajah_run += 1
                if tanpa_wajah_run > 2 and _blank(
                        retention.get("kompensasi")):
                    errors.append(
                        f"clip {cid}: >2 klip berurutan tanpa "
                        "wajah wajib retention.kompensasi tertulis "
                        "(dialog asli/motif benda/gerakan "
                        "foreground/discovery melewati)")
            else:
                tanpa_wajah_run = 0
        # duplikasi isi + skala close-up (kualitas, bukan field)
        if strict:
            for beat in clip.get("beats") or []:
                if not isinstance(beat, dict):
                    continue
                action = _norm_str(beat.get("action"))
                if len(action) >= 12:
                    if action in seen_actions and \
                            seen_actions[action] != cid:
                        errors.append(
                            f"clip {cid}: beat action duplikat "
                            f"persis dengan clip "
                            f"{seen_actions[action]}; beat generik/"
                            "berulang bukan rencana siap generate")
                    seen_actions.setdefault(action, cid)
                if _norm_str(beat.get("framing")) in (
                        "close-up", "insert-close-up", "macro") \
                        and isinstance(beat.get("scale_pct"),
                                       (int, float)) \
                        and float(beat["scale_pct"]) <= 45:
                    errors.append(
                        f"clip {cid}: framing close-up dengan "
                        f"scale_pct {beat['scale_pct']} <=45 "
                        "tidak cocok; skala subjek wajib sesuai "
                        "shot size")

    # --- approval hanya lewat verdict_event ---
    for clip in clips:
        cid = clip.get("clip_id", "?")
        ff = clip.get("first_frame") or {}
        if _norm_str(ff.get("status")) == "approved":
            by = str(ff.get("approved_by") or "")
            if by.startswith("CONTOH-"):
                if strict:
                    errors.append(
                        f"clip {cid}: first_frame approved_by "
                        "CONTOH- adalah placeholder contoh, bukan "
                        "approval; status wajib planned sampai "
                        "vonis pemilik asli")
            elif strict or "verdict_event" in ff:
                req(_find_verdict_event(
                    manifest, ff,
                    {str(cid), f"{cid}:keyframe", "keyframe"}),
                    f"clip {cid}: first_frame approved tanpa "
                    "verdict_event {by, at, scope, "
                    "hash_yang_disetujui, kutipan_vonis, kanal}; "
                    "approved_by string bebas bisa dikarang agent "
                    "dan bukan bukti vonis")

    # --- music bible / lisensi / konten sakral ---
    music = project.get("music_bible")
    if isinstance(music, dict) and music:
        sumber = _norm_str(music.get("sumber"))
        if strict or sumber:
            req(sumber in ("orisinal_sintetis",
                           "rekaman_berlisensi", "stok",
                           "generate_sendiri"),
                "music_bible.sumber wajib orisinal_sintetis|"
                "rekaman_berlisensi|stok")
        if sumber in ("rekaman_berlisensi", "stok"):
            lisensi = music.get("lisensi")
            req(isinstance(lisensi, dict)
                and not _blank(lisensi.get("nama"))
                and not _blank(lisensi.get("url_ketentuan"))
                and bool(lisensi.get("kredit_wajib")),
                "music_bible.lisensi wajib {nama, url_ketentuan, "
                "kredit_wajib[]} untuk audio pihak ketiga; "
                "sumber tak jelas + monetisasi = error")
        if _norm_str(music.get("klaim_tanpa_lisensi")) \
                and not music.get("bukti_pencarian_lisensi"):
            errors.append(
                "music_bible klaim lisensi tidak ada wajib "
                "bukti_pencarian_lisensi {sumber_ketentuan, "
                "tanggal}; agent tidak boleh menolak/memakai "
                "audio berlisensi tanpa bukti")
    sakral = project.get("konten_sakral") or (
        music.get("konten_sakral") if isinstance(music, dict)
        else None)
    if sakral:
        req(isinstance(sakral, dict)
            and sakral.get("utuh") is True
            and sakral.get("tts") is False
            and _norm_str(sakral.get("posisi")) == "sesudah_cta"
            and not _blank(sakral.get("peninjau"))
            and bool(sakral.get("kredit_wajib")),
            "konten_sakral wajib {utuh:true, tts:false, "
            "posisi:sesudah_cta, peninjau, kredit_wajib[]}; "
            "teks suci tidak jadi wallpaper di bawah narasi/"
            "dialog dan tidak disintesis TTS")

    # --- posting profile ---
    posting = project.get("posting")
    if posting is not None:
        entries = posting if isinstance(posting, list) else [posting]
        for i, entry in enumerate(entries):
            where = f"project.posting[{i}]"
            if not isinstance(entry, dict):
                errors.append(f"{where}: wajib objek per platform")
                continue
            req(not _blank(entry.get("platform")),
                f"{where}.platform wajib")
            req(_norm_str(entry.get("tujuan")) in
                ("profil", "page", "channel", "grup"),
                f"{where}.tujuan wajib profil|page|channel|grup")
            caption = str(entry.get("caption_final") or "")
            for url in entry.get("tautan_wajib_di_caption") or []:
                req(str(url) in caption,
                    f"{where}: tautan {url} wajib di dalam teks "
                    "caption_final, bukan kartu terpisah")
            keywords = entry.get("kata_kunci_episode") or []
            if keywords and caption:
                req(any(str(k).lower() in caption.lower()
                        for k in keywords),
                    f"{where}: caption_final tidak memuat kata "
                    "kunci episode; caption genre lain tertempel "
                    "ke episode ini")
            thumb = entry.get("thumbnail") or {}
            if thumb:
                teks = str(thumb.get("teks_3_kata") or "")
                req(0 < len(teks.split()) <= 3,
                    f"{where}.thumbnail.teks_3_kata wajib <=3 kata")
                req(bool(re.fullmatch(
                    r"[0-9a-fA-F]{64}",
                    str(thumb.get("sha256") or ""))),
                    f"{where}.thumbnail.sha256 wajib 64 heksa")

    # --- registry selected ---
    registry = project.get("registry_selected") \
        or manifest.get("registry_selected")
    if registry is not None:
        req(isinstance(registry, list),
            "registry_selected wajib daftar aset terpilih")
        if isinstance(registry, list):
            selected_ids = set()
            for i, entry in enumerate(registry):
                where = f"registry_selected[{i}]"
                if not isinstance(entry, dict):
                    errors.append(f"{where}: wajib objek")
                    continue
                req(not _blank(entry.get("id"))
                    and not _blank(entry.get("file")),
                    f"{where} wajib {{id, file, sha256, selected}}")
                req(bool(re.fullmatch(
                    r"[0-9a-fA-F]{64}",
                    str(entry.get("sha256") or ""))),
                    f"{where}.sha256 wajib 64 heksa")
                if entry.get("selected") is True:
                    req(entry.get("id") not in selected_ids,
                        f"{where}: id {entry.get('id')!r} punya "
                        ">1 selected; satu registry terpilih per "
                        "aset, sisanya superseded")
                    selected_ids.add(entry.get("id"))


def check_manifest(manifest, manifest_path=None, stage="plan"):
    """Kembalikan (errors, warnings) untuk stage plan|pilot|final;
    errors non-kosong = gagal gerbang pada stage itu."""
    errors, warnings = [], []

    def err(msg):
        errors.append(msg)

    def require(obj, field, where):
        if not isinstance(obj, dict) or _blank(obj.get(field)):
            err(f"{where}: field wajib kosong/hilang: {field}")
            return False
        return True

    if not isinstance(manifest, dict):
        return ["manifest: hilang/bukan objek"], []
    project = manifest.get("project")
    assets = manifest.get("assets")
    clips = manifest.get("clips")
    if not isinstance(project, dict):
        err("project: hilang/bukan objek"); project = {}
    if not isinstance(assets, dict) or not assets:
        err("assets: hilang/kosong"); assets = {}
    if not isinstance(clips, list) or not clips:
        err("clips: hilang/kosong"); clips = []
    for _i, _c in enumerate(clips):
        if not isinstance(_c, dict):
            err(f"clips[{_i}]: bukan objek")
    clips = [c for c in clips if isinstance(c, dict)]
    # v1.18: stage + gate default menyala + inti universal.
    # Manifest efektif (gate relevan menyala) dipakai seluruh
    # checker dan renderer; manifest asli dipertahankan untuk
    # plan_hash. Stage tak dikenal = error jelas, bukan crash.
    if stage not in CHECK_STAGES:
        err(f"stage {stage!r} tidak dikenal; pilih salah satu "
            f"{list(CHECK_STAGES)}")
        stage = "plan"
    original_manifest = manifest
    manifest, _gate_errors = effective_manifest(manifest,
                                                stage=stage)
    errors.extend(_gate_errors)
    project = manifest.get("project") or {}
    if not isinstance(project, dict):
        project = {}
    assets = manifest.get("assets") or {}
    if not isinstance(assets, dict):
        assets = {}
    clips = [c for c in manifest.get("clips") or []
             if isinstance(c, dict)]
    _v118_checks(manifest, stage, errors, warnings,
                 original_manifest=original_manifest)
    _v119_checks(manifest, stage, errors, warnings,
                 original_manifest=original_manifest)
    pilot_clip_ids = set(_pilot_clip_ids(manifest))

    require(project, "title", "project")
    require(project, "style_lock", "project")
    # Format: string enum baru ATAU objek lama (kompatibel mundur;
    # contoh lama memakai objek dan tidak boleh jadi error baru).
    fmt_raw = project.get("format", {})
    if isinstance(fmt_raw, str):
        fmt_name = fmt_raw.strip().lower()
        if fmt_name not in PROJECT_FORMATS:
            err(f"project.format {fmt_raw!r} di luar enum "
                f"{sorted(PROJECT_FORMATS)} (atau objek lama "
                "{aspect_ratio, clip_duration_sec, language})")
            fmt = {}
        else:
            fmt = {"aspect_ratio": PROJECT_FORMATS[fmt_name],
                   "clip_duration_sec": CLIP_DURATION}
    elif isinstance(fmt_raw, dict):
        fmt = fmt_raw
        require(fmt, "aspect_ratio", "project.format")
        if fmt.get("aspect_ratio") is not None \
                and fmt.get("aspect_ratio") not in ASPECT_RATIOS:
            err(f"project.format.aspect_ratio "
                f"{fmt.get('aspect_ratio')!r} di luar enum "
                f"{sorted(ASPECT_RATIOS)}")
        if fmt.get("clip_duration_sec") != CLIP_DURATION:
            err(f"project.format.clip_duration_sec harus "
                f"{CLIP_DURATION:g} (satuan baku pemilik), dapat "
                f"{fmt.get('clip_duration_sec')!r}")
    else:
        err("project.format: wajib string enum "
            f"{sorted(PROJECT_FORMATS)} atau objek lama "
            "{aspect_ratio, clip_duration_sec, language}")
        fmt = {}
    tempur_gate = bool(project.get("tempur_dialog_gate"))
    # [DIGANTI 2026-12-19: gerbang dialog dipisah dari rasio
    # tempur] dialogue_gate_5pintu menegakkan kualitas dialog saja;
    # rasio tempur bercerita hanya menyala lewat tempur_dialog_gate
    # atau genre tempur/horor_aksi. Drama tanpa perkelahian tidak
    # lagi dipaksa rasio kontak. Field wajib kosong = error;
    # manifest lama tanpa gate = peringatan.
    # Genre lintas genre: genre_primary + genre_secondary[].
    # Legacy project.genre tetap diterima dan dipetakan jadi
    # primer bila genre_primary kosong. Keduanya terisi tetapi
    # berbeda = error (sumber kebenaran bertabrakan).
    def _enum_norm(value, field, allowed):
        if value is None or (isinstance(value, str)
                              and not value.strip()):
            return ""
        if not isinstance(value, str):
            err(f"{field} wajib string enum {sorted(allowed)}, "
                f"dapat {value!r}")
            return ""
        norm = value.strip().lower()
        if norm not in allowed:
            err(f"{field} {norm!r} di luar enum {sorted(allowed)}")
            return ""
        return norm

    legacy_genre = _enum_norm(project.get("genre"),
                              "project.genre", GENRES)
    genre_primary = _enum_norm(project.get("genre_primary"),
                               "project.genre_primary", GENRES)
    if legacy_genre and genre_primary \
            and legacy_genre != genre_primary:
        err(f"project.genre {legacy_genre!r} bertabrakan dengan "
            f"project.genre_primary {genre_primary!r}; pakai satu "
            "sumber (genre_primary) dan hapus genre lama")
    genre = genre_primary or legacy_genre
    genre_secondary = []
    secondary_raw = project.get("genre_secondary")
    if secondary_raw is not None:
        if not isinstance(secondary_raw, list):
            err("project.genre_secondary wajib daftar enum genre "
                "(boleh kosong)")
        else:
            for item in secondary_raw:
                norm = _enum_norm(item, "project.genre_secondary",
                                  GENRES)
                if norm:
                    genre_secondary.append(norm)
            if len(genre_secondary) != len(set(genre_secondary)):
                err("project.genre_secondary mengandung duplikat: "
                    f"{genre_secondary}")
            if genre and genre in genre_secondary:
                err(f"project.genre_secondary mengandung genre "
                    f"primer {genre!r}; sekunder wajib genre lain")
    genre_all = ({genre} if genre else set()) | set(genre_secondary)
    combat_ratio = tempur_gate or bool(
        genre_all & {"tempur", "horor_aksi"})
    gate5 = bool(project.get("dialogue_gate_5pintu")) or tempur_gate
    episode_baru = gate5

    # not_applicable eksplisit: {nama_gate: alasan non-kosong}.
    # Nama tak dikenal / alasan kosong = error. Hanya menekan
    # peringatan gate-mati; error tidak pernah ditekan.
    na_suppressed = set()
    na_raw = project.get("not_applicable")
    if na_raw is not None:
        if not isinstance(na_raw, dict):
            err("project.not_applicable wajib objek "
                "{nama_gate: alasan}")
        else:
            for gate_name, reason in na_raw.items():
                if gate_name not in NOT_APPLICABLE_GATES:
                    err(f"project.not_applicable.{gate_name}: gate "
                        f"tidak dikenal; pilih dari "
                        f"{sorted(NOT_APPLICABLE_GATES)}")
                elif _blank(reason) or not isinstance(reason, str):
                    err(f"project.not_applicable.{gate_name}: alasan "
                        "wajib string non-kosong")
                else:
                    na_suppressed.add(gate_name)

    def warn_gate(gate_name, msg):
        """Peringatan gate-mati; ditekan hanya oleh not_applicable."""
        if gate_name not in na_suppressed:
            warnings.append(msg)

    def wajib(msg, gate=None):
        """Wajib episode baru: error bila gate, peringatan bila lama.

        Error tidak pernah ditekan not_applicable; peringatan
        ditekan bila gate-nya dinyatakan tidak berlaku."""
        if episode_baru:
            err(msg)
        elif gate:
            warn_gate(gate, msg)
        else:
            warnings.append(msg)

    # --- Gate realisme fotorealistik (keyframe-first) ---
    # Error reference_file/sha256 tokoh klip dilaporkan di sini;
    # blok character_lock di bawah melewati aset yang sama agar
    # tidak dobel. Verifikasi file reference_file tetap loop aset.
    _realism_errors, _realism_warnings, realism_ref_reported = \
        _realism_gate(manifest, manifest_path=manifest_path,
                      na_suppressed=na_suppressed,
                      check_reference_files=False)
    errors.extend(_realism_errors)
    warnings.extend(_realism_warnings)
    character_lock_on = character_lock_effective(manifest)

    # --- Gate IP P0: hak atas tokoh/IP vs niat publikasi ---
    ip_status = _enum_norm(project.get("ip_status"),
                           "project.ip_status", IP_STATUSES)
    publish_intent = _enum_norm(project.get("publish_intent"),
                                "project.publish_intent",
                                PUBLISH_INTENTS)
    if not ip_status and genre_primary:
        warnings.append(
            "project.ip_status kosong pada manifest baru "
            "(genre_primary terisi); nyatakan orisinal / "
            "lisensi_dimiliki / berlisensi_tanpa_hak / "
            "tidak_diketahui sebelum generate")

    def _ip_rule(status, where):
        if not status or status in ("orisinal", "lisensi_dimiliki"):
            return
        if publish_intent == "monetisasi":
            err(f"{where}: ip_status={status} + "
                "publish_intent=monetisasi dilarang (gate IP P0); "
                "monetisasi hanya untuk orisinal/lisensi_dimiliki")
        elif publish_intent == "publikasi_nonkomersial":
            warnings.append(
                f"PERINGATAN KERAS gate IP: {where} "
                f"ip_status={status} diterbitkan nonkomersial; "
                "risiko hak tetap ada, jangan monetisasi dan "
                "siapkan takedown")
        elif not publish_intent:
            warnings.append(
                f"{where}: ip_status={status} tanpa "
                "project.publish_intent; nyatakan monetisasi / "
                "publikasi_nonkomersial / internal agar gate IP "
                "bisa menilai")
        # publish_intent=internal: riset internal, tanpa peringatan.

    _ip_rule(ip_status, "project")
    characters = manifest.get("characters")
    if characters is not None:
        if isinstance(characters, dict):
            char_items = [(str(k), v) for k, v in characters.items()]
        elif isinstance(characters, list):
            char_items = [(str(c.get("id") or c.get("name")
                                or f"characters[{i}]"), c)
                          if isinstance(c, dict)
                          else (f"characters[{i}]", c)
                          for i, c in enumerate(characters)]
        else:
            err("characters wajib daftar tokoh (boleh kosong)")
            char_items = []
        for label, char in char_items:
            if not isinstance(char, dict):
                err(f"characters.{label}: bukan objek tokoh")
                continue
            char_ip = _enum_norm(
                char.get("ip_status"),
                f"characters.{label}.ip_status", IP_STATUSES)
            _ip_rule(char_ip, f"characters.{label}")

    # --- Kuota generate dikunci mesin (generate_budget) ---
    # Hitungan proksi yang jujur: 1 per klip yang direncanakan
    # digenerate (clips[].generate != false dan mode bukan
    # still/statis). Status tidak mengurangi hitungan: klip yang
    # sudah approved tetap menghabiskan 1 generate sukses dalam
    # instruksi ini. attempts tidak ditambah karena tidak ada
    # field sukses per attempt (kuota hanya menghitung sukses);
    # retake sukses di luar hitungan, jadi budget wajib menyisakan
    # ruang retake. Default 6 hanya berlaku bila pemicu manifest
    # baru ada (genre_primary terisi) atau budget diisi eksplisit;
    # manifest/contoh lama tanpa keduanya tidak ditegakkan agar
    # tidak rusak retroaktif.
    budget_raw = project.get("generate_budget")
    budget = None
    if budget_raw is not None:
        if not isinstance(budget_raw, int) \
                or isinstance(budget_raw, bool) or budget_raw <= 0:
            err("project.generate_budget wajib bilangan bulat >0, "
                f"dapat {budget_raw!r}")
        else:
            budget = budget_raw
    elif genre_primary:
        budget = DEFAULT_GENERATE_BUDGET
    if budget is not None:
        need = sum(1 for c in clips
                   if c.get("generate") is not False
                   and str(c.get("mode") or "").strip().lower()
                   not in STATIC_MODES)
        if need > budget:
            err(f"project.generate_budget terlampaui: {need} klip "
                f"butuh generate > budget {budget} per instruksi "
                "pemilik (still tidak terhitung; pecah instruksi "
                "atau naikkan budget secara eksplisit)")

    capability = project.get("capability", {})
    if not isinstance(capability, dict):
        err("project.capability: bukan objek"); capability = {}
    max_chars = capability.get("max_prompt_chars")
    if max_chars is None:
        wajib("project.capability.max_prompt_chars kosong; episode baru "
              f"wajib eksplisit <={MAX_PROMPT_CHARS_NEW} (terukur Ep.3)")
        max_chars = DEFAULT_MAX_PROMPT_CHARS
    elif not isinstance(max_chars, int) or isinstance(max_chars, bool) \
            or max_chars <= 0:
        err("project.capability.max_prompt_chars harus bilangan positif")
        max_chars = DEFAULT_MAX_PROMPT_CHARS
    elif episode_baru and max_chars > MAX_PROMPT_CHARS_NEW:
        err(f"project.capability.max_prompt_chars {max_chars} melebihi "
            f"{MAX_PROMPT_CHARS_NEW} untuk episode baru (terukur Ep.3)")
    # Kemampuan generator vs rasio target (Ep.7: generator 3:4
    # di-crop tengah ke 4:5 tetapi rencana crop tidak tercatat).
    native_aspect = capability.get("native_aspect")
    if native_aspect is not None and native_aspect not in ASPECT_RATIOS:
        err(f"project.capability.native_aspect {native_aspect!r} "
            f"di luar enum {sorted(ASPECT_RATIOS)}")
    crop_plan = capability.get("crop_plan")
    if crop_plan is not None:
        if not isinstance(crop_plan, dict):
            err("project.capability.crop_plan wajib objek "
                "{native_aspect, target_aspect, method, safe_zone_pct}")
        else:
            for key in ("native_aspect", "target_aspect"):
                if crop_plan.get(key) is not None \
                        and crop_plan[key] not in ASPECT_RATIOS:
                    err(f"project.capability.crop_plan.{key} "
                        f"{crop_plan[key]!r} di luar enum "
                        f"{sorted(ASPECT_RATIOS)}")
            if crop_plan.get("target_aspect") is not None \
                    and fmt.get("aspect_ratio") is not None \
                    and crop_plan["target_aspect"] != fmt["aspect_ratio"]:
                err("project.capability.crop_plan.target_aspect "
                    f"{crop_plan['target_aspect']!r} != "
                    f"format.aspect_ratio {fmt['aspect_ratio']!r}")
            if crop_plan.get("method") is not None \
                    and crop_plan["method"] not in CROP_METHODS:
                err(f"project.capability.crop_plan.method "
                    f"{crop_plan['method']!r} di luar enum "
                    f"{sorted(CROP_METHODS)}")
            safe_zone = crop_plan.get("safe_zone_pct")
            if safe_zone is not None and (
                    not isinstance(safe_zone, (int, float))
                    or isinstance(safe_zone, bool)
                    or not 50 <= safe_zone <= 100):
                err("project.capability.crop_plan.safe_zone_pct wajib "
                    f"angka 50-100, dapat {safe_zone!r}")
    hero_gate = bool(project.get("hero_kilat_gate"))
    if not hero_gate and (combat_ratio or genre in ("horor", "")):
        warn_gate("hero_kilat_gate",
            "project.hero_kilat_gate belum menyala; ledger Hero Kilat "
            "(hero_impacts/monster_kills/casualty_ledger/dll) tidak "
            "ditegakkan checker. Episode horor-aksi baru wajib "
            "hero_kilat_gate=true (pelajaran Ep.7)")
    # Jarak tempur J0-J4 (2026-12-20): episode mode pahlawan atau
    # project.combat_distance_gate=true wajib field combat_distance
    # per klip tempur; musuh berdekatan tanpa penanda konflik =
    # error. Manifest lama tanpa gate hanya divalidasi bila field ada.
    distance_gate = bool(project.get("combat_distance_gate")
                         or project.get("superhero_mode"))
    for _clip in clips:
        _cid = _clip.get("clip_id", "?")
        _dist = _clip.get("combat_distance")
        if _dist is None:
            if distance_gate and str(_clip.get("mode") or "").strip().lower() in COMBAT_MODES:
                err(f"clip {_cid}: combat_distance wajib saat "
                    "combat_distance_gate/superhero_mode menyala "
                    "(zona J0-J4, sebab perubahan, tension_marker)")
            continue
        if not isinstance(_dist, dict):
            err(f"clip {_cid}: combat_distance wajib objek")
            continue
        for _field in ("in", "out"):
            if _dist.get(_field) not in ("J0", "J1", "J2", "J3", "J4"):
                err(f"clip {_cid}: combat_distance.{_field} wajib "
                    f"J0-J4, dapat {_dist.get(_field)!r}")
        if _dist.get("in") != _dist.get("out") and _blank(
                _dist.get("distance_change_cause")):
            err(f"clip {_cid}: perubahan jarak tempur wajib "
                "distance_change_cause yang terlihat")
        if _dist.get("out") in ("J0", "J1") and _dist.get(
                "tension_marker") not in ("kontak", "senjata_terarah",
                                          "kuda_kuda_tatapan"):
            err(f"clip {_cid}: jarak rapat {_dist.get('out')} wajib "
                "tension_marker kontak/senjata_terarah/"
                "kuda_kuda_tatapan; musuh berdekatan santai dilarang")
    ledger_flag_missing = 0
    ledger_cumulative_missing = 0
    prev_cumulative = {"bitten": 0, "transformed": 0, "killed": 0}
    # max_dialogue_turns [DIGANTI rasio tempur bercerita untuk episode
    # baru]: diabaikan bila gate menyala; manifest lama tanpa gate
    # tetap batas 12 (atau nilai eksplisitnya).
    max_turns = project.get("max_dialogue_turns",
                            DEFAULT_MAX_DIALOGUE_TURNS)
    if not isinstance(max_turns, int) or isinstance(max_turns, bool) \
            or max_turns <= 0:
        err("project.max_dialogue_turns harus bilangan positif")
        max_turns = DEFAULT_MAX_DIALOGUE_TURNS
    if episode_baru and "max_dialogue_turns" in project:
        warnings.append("project.max_dialogue_turns diabaikan untuk "
                        "episode baru; total baris diatur rasio tempur "
                        "bercerita, hapus field ini")
    style_text = str(project.get("style_lock", "")).lower()
    negatives = project.get("negative_lock")
    if not isinstance(negatives, list) or not negatives:
        err("project.negative_lock: wajib daftar non-kosong")
        negatives = []

    for asset_id, asset in assets.items():
        where = f"assets.{asset_id}"
        m = re.fullmatch(r"([CSP])\d+", asset_id)
        if not m:
            err(f"{where}: ID harus pola C01/S01/P01")
            continue
        if asset.get("type") != ASSET_TYPES[m.group(1)]:
            err(f"{where}: type harus {ASSET_TYPES[m.group(1)]!r}")
        for field in ("name", "reference_role", "passport"):
            require(asset, field, where)
        if not isinstance(asset.get("do_not_inherit"), list):
            err(f"{where}: do_not_inherit wajib daftar (boleh kosong)")
        if asset.get("type") == "character":
            require(asset, "voice_passport", where)
            require(asset, "action_signature", where)
        if asset.get("type") == "location":
            require(asset, "geography_lock", where)
        ref_file = asset.get("reference_file")
        if ref_file is not None:
            if _blank(ref_file) or not isinstance(ref_file, str):
                err(f"{where}: reference_file harus path string non-kosong")
            elif manifest_path is None:
                warnings.append(
                    f"{where}: reference_file tidak terverifikasi "
                    "(manifest_path tidak diberikan ke checker)")
            else:
                ref_path = Path(manifest_path).resolve().parent / ref_file
                if not ref_path.is_file():
                    err(f"{where}: reference_file tidak ditemukan: {ref_file}")
                elif asset.get("sha256"):
                    digest = hashlib.sha256(
                        ref_path.read_bytes()).hexdigest()
                    if digest != str(asset["sha256"]).lower():
                        err(f"{where}: sha256 reference_file tidak cocok "
                            f"(manifest {asset['sha256']}, file {digest})")
            if ref_file and not asset.get("sha256"):
                warnings.append(f"{where}: reference_file tanpa sha256; "
                                "sheet bisa berganti tanpa terdeteksi")

    clip_ids = [c.get("clip_id") for c in clips if isinstance(c, dict)]
    if len(clip_ids) != len(set(clip_ids)):
        err("clips: clip_id duplikat")
    line_ids = set()
    prev_clip = None
    total_dialogue_turns = 0
    seen_line_texts = {}
    combat_clips = 0
    dialogue_clips = 0
    filler_streak = 0
    max_filler_streak = 0
    prev_new_info = ""
    clips_by_id = {c.get("clip_id"): c for c in clips
                   if isinstance(c, dict)}

    for clip in clips:
        if not isinstance(clip, dict):
            err("clips: entri bukan objek"); continue
        cid = clip.get("clip_id", "?")
        where = f"clip {cid}"
        require(clip, "clip_id", where)
        require(clip, "function", where)
        if clip.get("duration_sec") != CLIP_DURATION:
            err(f"{where}: duration_sec harus {CLIP_DURATION:g}, "
                f"dapat {clip.get('duration_sec')!r}")
        if clip.get("status") not in STATUSES:
            err(f"{where}: status {clip.get('status')!r} di luar enum {sorted(STATUSES)}")
        if not isinstance(clip.get("attempts"), list):
            err(f"{where}: attempts wajib daftar (boleh kosong)")
        cut_policy = clip.get("cut_policy")
        if cut_policy is None:
            wajib(f"{where}: cut_policy belum diisi "
                  "(continuous|cut_on_impact); renderer "
                  "menganggap continuous", gate="cut_gate")
            cut_policy = "continuous"
        elif cut_policy not in CUT_POLICIES:
            err(f"{where}: cut_policy {cut_policy!r} di luar enum "
                f"{sorted(CUT_POLICIES)}")
        transition = clip.get("transition")
        if transition is None:
            wajib(f"{where}: transition belum diisi "
                  "(match_action|match_impact|match_object)",
                  gate="transition_gate")
        elif transition not in TRANSITIONS:
            err(f"{where}: transition {transition!r} di luar enum "
                f"{sorted(TRANSITIONS)}")
        if cut_policy == "cut_on_impact" and any(
                p in style_text for p in STYLE_NO_CUT):
            err(f"{where}: cut_policy cut_on_impact bertabrakan dengan "
                "style_lock yang melarang potongan (no cuts/continuous "
                "take); ubah salah satu")
        if cut_policy == "continuous" and any(
                p in style_text for p in STYLE_CUT) and not any(
                q in style_text for q in STYLE_CUT_QUALIFIER):
            err(f"{where}: cut_policy continuous bertabrakan dengan "
                "style_lock yang memerintahkan potongan (cut on impact); "
                "beri kualifikasi cut_policy di style_lock atau ubah klip")
        if clip.get("dialogue"):
            err(f"{where}: dialogue di level klip tidak sah dan tidak "
                "dirender; pindahkan ke beats[].dialogue[] "
                "(satu-satunya lokasi sah)")
        mode = str(clip.get("mode", "")).strip().lower()
        if episode_baru:
            if not mode:
                err(f"{where}: mode kosong; episode baru wajib satu mode "
                    f"per klip dari {sorted(MODE_ENUM)}")
            elif mode not in MODE_ENUM:
                err(f"{where}: mode {mode!r} di luar enum "
                    f"{sorted(MODE_ENUM)}")
        is_gang = bool(clip.get("gang")) or mode in GANG_MODES
        is_combat_label = is_gang or bool(clip.get("combat")) \
            or mode in COMBAT_MODES
        is_static = bool(clip.get("static")) or mode in STATIC_MODES
        if (isinstance(clip.get("state_in"), dict)
                and clip.get("state_in")
                and clip.get("state_in") == clip.get("state_out")
                and not is_static):
            err(f"{where}: state_out identik state_in (kontinuitas palsu); "
                "catat perubahan posisi/prop/open_loop yang nyata, atau "
                "tandai mode statis bila memang diam")
        refs = clip.get("asset_refs")
        if not isinstance(refs, list) or not refs:
            err(f"{where}: asset_refs wajib daftar non-kosong"); refs = []
        for ref in refs:
            if ref not in assets:
                err(f"{where}: aset tak terdaftar direferensikan: {ref}")
        for dep in clip.get("depends_on", []):
            if dep not in clip_ids:
                err(f"{where}: depends_on tak dikenal: {dep}")
            if dep == cid:
                err(f"{where}: depends_on menunjuk diri sendiri")
        # Pelajaran Ep.4: cerita terasa tidak urut bila klip dependen
        # digenerate tanpa frame akhir klip sebelumnya sebagai acuan.
        cont = clip.get("continuity") or {}
        if clip.get("depends_on") and not cont.get("first_frame_ref"):
            wajib(f"{where}: depends_on tanpa continuity.first_frame_ref "
                  "(frame akhir klip sebelumnya); risiko cerita tidak nyambung")
        if (clip.get("depends_on") or episode_baru) \
                and not cont.get("cause_effect"):
            wajib(f"{where}: continuity.cause_effect kosong; tulis rantai "
                  "sebab-akibat dari klip sebelumnya (karena itu/tetapi)")
        if (clip.get("depends_on") or episode_baru) \
                and not cont.get("screen_direction"):
            wajib(f"{where}: continuity.screen_direction kosong; arah "
                  "perjalanan layar wajib konsisten mengikuti rute")
        for state_name in ("state_in", "state_out"):
            if not isinstance(clip.get(state_name), dict) or not clip[state_name]:
                err(f"{where}: {state_name} wajib objek non-kosong")

        beats = clip.get("beats")
        if not isinstance(beats, list) or not beats:
            err(f"{where}: beats wajib daftar non-kosong"); beats = []
        if is_combat_label:
            res = clip.get("resistance") or {}
            for field in ("hero_counter", "near_win", "enemy_cost", "hero_dignity"):
                if not res.get(field):
                    wajib(f"{where}: klip tempur tanpa resistance.{field}; "
                          "hero kalah wajib melawan sengit, nyaris menang, "
                          "dan musuh membayar harga")
        if episode_baru and mode in MODE_BEATS:
            lo, hi = MODE_BEATS[mode]
            if not lo <= len(beats) <= hi:
                err(f"{where}: mode {mode} wajib {lo}-{hi} beat manifest "
                    f"per 10 detik, dapat {len(beats)}")
        elif is_gang and len(beats) < 5:
            err(f"{where}: klip gang/tempur wajib >=5 beat pertukaran "
                f"nyata per 10 detik, dapat {len(beats)}")
        elif len(beats) > 4 and not is_gang:
            warnings.append(f"{where}: {len(beats)} beat besar; baku maks 4 segmen per 10 detik")
        cursor = 0.0
        dialogue_turns = 0
        action_text = []
        prop_transitions = set()
        contact_times = []       # detik kontak nyata klip ini
        total_exchanges = 0      # pertukaran tuntas (beats[].exchanges)
        clip_line_ids = []
        dialogue_windows = []  # cek kontak pasca-loop semua beat
        dialogue_line_words = []  # anggaran timing dialog 10 dtk
        for beat in beats:
            bwhere = f"{where} beat {beat.get('id', '?')}"
            for field in ("id", "function", "framing", "camera", "action"):
                require(beat, field, bwhere)
            start, end = beat.get("start_sec"), beat.get("end_sec")
            if not isinstance(start, (int, float)) or not isinstance(end, (int, float)):
                err(f"{bwhere}: start_sec/end_sec wajib angka"); continue
            if end <= start:
                err(f"{bwhere}: end_sec <= start_sec")
            if abs(start - cursor) > 1e-9:
                kind = "celah" if start > cursor else "tumpang tindih"
                err(f"{bwhere}: timeline {kind} di {cursor:g}s -> {start:g}s")
            cursor = end
            action_text.append(str(beat.get("action", "")))
            action_text.extend(str(s) for s in beat.get("sound", []))
            facts = beat.get("physical_facts") or []
            if not facts:
                wajib(f"{bwhere}: tanpa physical_facts "
                      "(wajib >=1, target 3 fakta fisik)")
            elif episode_baru and len(facts) < 3:
                warnings.append(f"{bwhere}: physical_facts {len(facts)} "
                                "fakta; target 3")
            # Framing enum tertutup (episode baru); insert ditentukan
            # field framing persis, bukan substring action.
            framing_norm = re.sub(r"[\s_]+", "-",
                                  str(beat.get("framing", "")).strip().lower())
            if episode_baru and framing_norm not in FRAMING_ENUM:
                err(f"{bwhere}: framing {beat.get('framing')!r} di luar "
                    f"enum {sorted(FRAMING_ENUM)}")
            is_insert = framing_norm in INSERT_FRAMINGS
            # Pelajaran Ep.4: skala tokoh wajib angka, bukan kata sifat.
            scale = beat.get("scale_pct")
            if scale is None:
                wajib(f"{bwhere}: tanpa scale_pct (tinggi tokoh % frame); "
                      "wajib <=30 extreme-wide, <=45 wide/medium",
                      gate="scale_gate")
            elif not isinstance(scale, (int, float)) \
                    or isinstance(scale, bool):
                err(f"{bwhere}: scale_pct wajib angka 5-100, "
                    f"dapat {scale!r}")
            elif not 5 <= scale <= 100:
                err(f"{bwhere}: scale_pct {scale:g} di luar 5-100")
            elif framing_norm == "extreme-wide" and scale > 30:
                wajib(f"{bwhere}: scale_pct {scale:g} >30 pada "
                      "extreme-wide; tokoh menelan geografi",
                      gate="scale_gate")
            elif not is_insert and scale > 55:
                wajib(f"{bwhere}: scale_pct {scale:g} >55 di luar "
                      "insert/close-up; cacat skala, retake",
                      gate="scale_gate")
            elif not is_insert and scale > 45:
                warn_gate("scale_gate",
                          f"{bwhere}: scale_pct {scale:g} >45 di luar "
                          "insert/close-up; tokoh terlalu besar, medan "
                          "terpotong")
            # Pertukaran & kontak nyata per beat.
            exchanges = beat.get("exchanges")
            if episode_baru and is_combat_label and exchanges is None:
                err(f"{bwhere}: exchanges kosong; jumlah pertukaran "
                    "tuntas beat ini wajib ditulis (0 untuk beat "
                    "dialog/jeda napas)")
                exchanges = 0
            if exchanges is not None:
                if not isinstance(exchanges, int) \
                        or isinstance(exchanges, bool) or exchanges < 0:
                    err(f"{bwhere}: exchanges wajib bilangan bulat >=0, "
                        f"dapat {exchanges!r}")
                    exchanges = 0
                total_exchanges += exchanges
            beat_contacts = beat.get("contact_at_sec") or []
            if not isinstance(beat_contacts, list):
                err(f"{bwhere}: contact_at_sec wajib daftar detik")
                beat_contacts = []
            for ct in beat_contacts:
                if not isinstance(ct, (int, float)) \
                        or isinstance(ct, bool):
                    err(f"{bwhere}: contact_at_sec wajib angka, "
                        f"dapat {ct!r}")
                elif not start <= ct <= end:
                    err(f"{bwhere}: contact_at_sec {ct:g} di luar beat "
                        f"{start:g}-{end:g}s")
                else:
                    contact_times.append(float(ct))
            if episode_baru and exchanges and not beat_contacts \
                    and "near-miss" not in str(beat.get("action", "")).lower() \
                    and "near miss" not in str(beat.get("action", "")).lower():
                err(f"{bwhere}: exchanges={exchanges} tanpa bukti kontak "
                    "(contact_at_sec atau near-miss di action); beat "
                    "tanpa kontak tidak dihitung pertukaran")
            framing_action = f"{beat.get('framing', '')} {beat.get('action', '')}".lower()
            if "close-up" in framing_action and ("full body" in framing_action
                                                 or "badan penuh" in framing_action):
                err(f"{bwhere}: konflik framing close-up vs badan penuh")
            for trans in beat.get("prop_transitions", []):
                prop_transitions.add(trans.get("prop_id"))
            for line in beat.get("dialogue", []):
                # Dialog bergerak (skill tempo-gerak-aksi, v1.10.0):
                # bark kontak <=3 kata adalah kategori sendiri, bukan
                # turn dialog; dialog penuh tetap J3/J4 tetapi wajib
                # bergerak (2 dari 3: pembicara, lawan, kamera).
                line_kind = str(line.get("kind") or "dialog").strip().lower()
                if line_kind != "bark":
                    dialogue_turns += 1
                lwhere = f"{bwhere} dialog {line.get('line_id', '?')}"
                if line.get("line_id") in line_ids:
                    err(f"{lwhere}: line_id duplikat")
                line_ids.add(line.get("line_id"))
                if line_kind != "bark":
                    total_dialogue_turns += 1
                norm_text = " ".join(normalize_tokens(
                    str(line.get("text", ""))))
                if norm_text and not line.get("allow_repeat"):
                    if norm_text in seen_line_texts:
                        err(f"{lwhere}: dialog duplikat dalam episode, "
                            f"sama dengan {seen_line_texts[norm_text]}: "
                            f"{line.get('text')!r}; dialog warisan cukup "
                            "sekali per episode (allow_repeat=true bila "
                            "pengulangan disengaja)")
                    else:
                        seen_line_texts[norm_text] = lwhere
                for field in ("line_id", "speaker_id", "text", "language", "delivery"):
                    require(line, field, lwhere)
                clip_line_ids.append(line.get("line_id"))
                # Dialog nyambung 5 pintu (pemilik 2026-12-18):
                # frasa template terlarang = error selalu (varian
                # kapital/tanda baca tertangkap normalisasi); field
                # pemicu/sasaran/akibat kosong = error episode baru
                # (gate5), peringatan manifest lama.
                if any(rx.search(norm_text) for rx in FORBIDDEN_DIALOGUE):
                    err(f"{lwhere}: dialog terlarang pemilik "
                        f"{line.get('text')!r}; one-liner template "
                        "tanpa sebab-akibat, tulis ulang terikat adegan")
                for field in ("trigger", "target_id", "effect"):
                    if not line.get(field):
                        wajib(f"{lwhere}: field dialog nyambung "
                              f"{field} kosong (uji 5 pintu)")
                if episode_baru:
                    if line_kind in ("dialog", "bark") and \
                            line.get("target_visible") is not True:
                        err(f"{lwhere}: target_visible wajib true "
                            "(sasaran hadir terlihat saat baris diucapkan)")
                    if _blank(line.get("eyeline")):
                        err(f"{lwhere}: eyeline kosong; arah tatap "
                            "pembicara ke sasaran wajib tertulis")
                    if line.get("face_to_face") is not True:
                        err(f"{lwhere}: face_to_face wajib true; "
                            "pembicara menghadap lawan bicara "
                            "(wajah+badan+eyeline ke target), "
                            "non-pembicara mulut tertutup bereaksi")
                    delivery = str(line.get("delivery", "")).strip().lower()
                    if delivery not in DELIVERY_RATES:
                        err(f"{lwhere}: delivery {line.get('delivery')!r} "
                            f"di luar enum {sorted(DELIVERY_RATES)}")
                target = line.get("target_id")
                if target and target not in refs:
                    err(f"{lwhere}: target_id dialog absen dari "
                        f"asset_refs klip: {target}")
                elif target and episode_baru and target in assets \
                        and assets[target].get("type") != "character":
                    # Sasaran bukan tokoh hanya sah bila benda itu
                    # disebut persis di teks baris.
                    tname = str(assets[target].get("name", "")).lower()
                    if assets[target].get("type") != "prop" or not any(
                            tok in norm_text.split()
                            for tok in normalize_tokens(tname)):
                        err(f"{lwhere}: target_id {target} bukan tokoh "
                            "dan tidak disebut di teks; sasaran dialog "
                            "wajib tokoh hadir (atau benda yang disebut)")
                speaker = line.get("speaker_id")
                if speaker not in assets:
                    err(f"{lwhere}: pembicara tak terdaftar: {speaker}")
                elif assets[speaker].get("type") != "character":
                    err(f"{lwhere}: pembicara bukan tokoh: {speaker}")
                elif speaker not in refs:
                    err(f"{lwhere}: pembicara absen dari asset_refs klip: {speaker}")
                for non in line.get("non_speakers", []):
                    if non == speaker:
                        err(f"{lwhere}: pembicara juga tercatat non-speaker")
                    elif non not in refs:
                        err(f"{lwhere}: non-speaker absen dari asset_refs: {non}")
                # v1.18 non_speakers turunan mesin: tokoh hadir
                # (asset_refs/ensemble tier A+B/line asset_refs,
                # non-crowd) minus pembicara wajib tercatat
                # lengkap agar perintah mulut tertutup per nama
                # bisa dirender; yang hilang disebut per line_id.
                present = _present_character_ids(manifest, clip,
                                                 line)
                if len(present) > 1:
                    declared = line.get("non_speakers")
                    if not isinstance(declared, list):
                        declared = []
                    missing_non = [aid for aid in present
                                   if aid != speaker
                                   and aid not in declared]
                    if missing_non:
                        err(f"{lwhere}: non_speakers tidak lengkap "
                            f"untuk line_id "
                            f"{line.get('line_id', '?')}; tokoh "
                            f"hadir {present}, pembicara "
                            f"{speaker}, non-speaker hilang "
                            f"{missing_non} (turunan mesin: hadir "
                            "minus pembicara; mulut mereka wajib "
                            "tertutup bereaksi)")
                ls, le = line.get("start_sec"), line.get("end_sec")
                if not isinstance(ls, (int, float)) or not isinstance(le, (int, float)):
                    err(f"{lwhere}: jendela dialog wajib angka")
                else:
                    if ls < start or le > end or le <= ls:
                        err(f"{lwhere}: jendela {ls:g}-{le:g}s di luar beat {start:g}-{end:g}s")
                    est = estimate_speech(line.get("text", ""), line.get("delivery", "normal"))
                    # Jendela episode baru = estimasi + 0,3 dtk reaksi.
                    need = est["seconds"] + (REACTION_SEC if episode_baru else 0.0)
                    if need > (le - ls):
                        err(f"{lwhere}: estimasi tuturan {est['seconds']}s "
                            f"({est['syllables']} suku kata)"
                            + (f" + {REACTION_SEC:g}s reaksi" if episode_baru else "")
                            + f" melebihi jendela {le - ls:g}s; "
                            "pendekkan baris, jangan percepat delivery")
                    if episode_baru:
                        words = est["words"]
                        if is_combat_label and words > 8:
                            err(f"{lwhere}: baris tempur {words} kata "
                                "melebihi maks 8 kata")
                        if is_combat_label and est["seconds"] > 2.0:
                            err(f"{lwhere}: baris tempur estimasi "
                                f"{est['seconds']}s melebihi maks 2,0s")
                        if not is_combat_label and words > 12:
                            err(f"{lwhere}: baris {words} kata melebihi "
                                "maks 12 kata (baris pendek)")
                        if not is_combat_label and 9 <= words <= 12 \
                                and (le - ls) < 2.4:
                            err(f"{lwhere}: baris {words} kata wajib "
                                f"jendela >=2,4s, dapat {le - ls:g}s")
                        if line_kind == "bark" and words > 3:
                            err(f"{lwhere}: bark kontak {words} kata "
                                "melebihi maks 3 kata (dialog bergerak)")
                        if line_kind != "bark":
                            dialogue_windows.append((lwhere, ls, le))
                            dialogue_line_words.append(words)
                if project.get("tempo_gate"):
                    _motions = {"mengitari", "menyerang", "menghindar",
                                "grapple", "kejar_sejajar", "terlempar",
                                "meluncur", "jatuh", "hold", "aksi_penuh"}
                    if line_kind not in ("dialog", "bark", "batin",
                                         "komunikasi"):
                        err(f"{lwhere}: kind dialog bergerak wajib "
                            "dialog|bark|batin|komunikasi, dapat "
                            f"{line.get('kind')!r}")
                    if _blank(line.get("kind")):
                        err(f"{lwhere}: kind wajib saat tempo_gate=true "
                            "(dialog bergerak)")
                    if line.get("motion") not in _motions:
                        err(f"{lwhere}: motion dialog bergerak wajib "
                            f"salah satu {sorted(_motions)} (diam "
                            f"dilarang), dapat {line.get('motion')!r}")
                    _moving = line.get("moving_elements")
                    if not isinstance(_moving, list) or len(
                            set(_moving) & {"pembicara", "lawan",
                                            "kamera"}) < 2:
                        err(f"{lwhere}: moving_elements dialog bergerak "
                            "wajib >=2 dari pembicara|lawan|kamera "
                            "(aturan 2 dari 3 bergerak)")
                    if _blank(line.get("camera_motion")):
                        err(f"{lwhere}: camera_motion wajib saat "
                            "tempo_gate=true (dialog bergerak)")
                    _dist_line = line.get("distance")
                    if line_kind == "dialog" and _dist_line not in (
                            "J3", "J4"):
                        err(f"{lwhere}: dialog penuh wajib jarak J3/J4 "
                            f"sambil bergerak, dapat {_dist_line!r}")
                    if line_kind == "bark" and _dist_line not in (
                            "J0", "J1", "J2", "J3", "J4"):
                        err(f"{lwhere}: bark wajib jarak J0-J4, dapat "
                            f"{_dist_line!r}")
                    if line_kind == "bark" and len(normalize_tokens(
                            str(line.get("text", "")))) > 3:
                        err(f"{lwhere}: bark kontak melebihi maks 3 "
                            "kata (dialog bergerak)")
        if beats and abs(cursor - CLIP_DURATION) > 1e-9:
            err(f"{where}: timeline berakhir {cursor:g}s, harus tepat {CLIP_DURATION:g}s")
        # Anggaran timing dialog 10 dtk (kalibrasi pilot folklore
        # 2026-12-20): bukan angka kaku 2 baris. 3 baris pendek
        # (<=8 kata/baris) sah bila estimator+reaksi muat jendelanya;
        # >3 baris atau 3 baris kepanjangan ditolak. Tempur tetap
        # 1-2 baris pendek (aturan baris tempur di atas).
        if dialogue_turns > 3:
            wajib(f"{where}: {dialogue_turns} turn dialog; maks 3 "
                  "baris pendek per klip 10 dtk dalam anggaran "
                  "timing terukur")
        if dialogue_turns == 3 and dialogue_line_words and \
                max(dialogue_line_words) > 8:
            wajib(f"{where}: 3 baris dialog wajib pendek <=8 "
                  f"kata/baris, dapat {dialogue_line_words}; "
                  "pendekkan baris, jangan percepat delivery")
        _wins = sorted(dialogue_windows, key=lambda w: w[1])
        for (pw, ps, pe), (nw, ns, ne) in zip(_wins, _wins[1:]):
            if ns < pe:  # reaksi 0,3s di dalam jendela = jeda napas
                err(f"{nw}: jendela dialog {ns:g}-{ne:g}s menimpa/"
                    f"terlalu rapat dengan {pw} {ps:g}-{pe:g}s; "
                    "jendela wajib berurutan, reaksi 0,3s di dalamnya adalah jeda napas antarbaris")
        # Dialog vs kontak nyata: jendela baris tidak boleh menimpa
        # kontak +-0,2 dtk (episode baru; kontak dari contact_at_sec).
        if episode_baru:
            for lwhere, ls, le in dialogue_windows:
                for ct in contact_times:
                    if ls - CONTACT_GUARD_SEC <= ct <= le + CONTACT_GUARD_SEC:
                        err(f"{lwhere}: dialog {ls:g}-{le:g}s menimpa "
                            f"kontak {ct:g}s (+-{CONTACT_GUARD_SEC:g}s); "
                            "dialog hanya di jeda napas antar-pertukaran")
                        break
            if is_combat_label and mode in MODE_EXCHANGES:
                lo, hi = MODE_EXCHANGES[mode]
                if not lo <= total_exchanges <= hi:
                    err(f"{where}: mode {mode} wajib {lo}-{hi} pertukaran "
                        f"tuntas (jumlah beats[].exchanges), dapat "
                        f"{total_exchanges}")
        # Ledger Hero Kilat vs Monster Kejam (opt-in hero_kilat_gate;
        # Ep.7 membuktikan aturan prosa tanpa validasi = audit manual).
        if hero_gate:
            for field in LEDGER_FIELDS:
                if field not in clip or _blank(clip.get(field)) \
                        and clip.get(field) != 0:
                    err(f"{where}: field ledger Hero Kilat wajib "
                        f"kosong/hilang: {field}")
            impacts = clip.get("hero_impacts")
            if impacts is not None:
                if not isinstance(impacts, int) \
                        or isinstance(impacts, bool) or impacts < 0:
                    err(f"{where}: hero_impacts wajib bilangan bulat "
                        f">=0, dapat {impacts!r}")
                elif impacts != len(contact_times):
                    err(f"{where}: hero_impacts {impacts} != total "
                        f"contact_at_sec {len(contact_times)}; ledger "
                        "kontak wajib sama bukti timestamp kontak")
            positions = clip.get("hero_positions")
            if positions is not None and not (
                    (isinstance(positions, list) and positions)
                    or (isinstance(positions, int)
                        and not isinstance(positions, bool)
                        and positions > 0)
                    or (isinstance(positions, str) and positions.strip())):
                err(f"{where}: hero_positions wajib daftar posisi "
                    f"non-kosong, dapat {positions!r}")
            kills = clip.get("monster_kills")
            if kills is not None and (not isinstance(kills, int)
                                      or isinstance(kills, bool)
                                      or kills < 0):
                err(f"{where}: monster_kills wajib bilangan bulat "
                    f">=0, dapat {kills!r}")
            hero_flag = clip.get("hero_kilat")
            if hero_flag is None:
                ledger_flag_missing += 1
            elif not isinstance(hero_flag, bool):
                err(f"{where}: hero_kilat wajib true/false, "
                    f"dapat {hero_flag!r}")
            elif hero_flag and not 6 <= len(contact_times) <= 9:
                err(f"{where}: klip hero_kilat wajib 6-9 kontak "
                    f"terbaca, dapat {len(contact_times)} "
                    "(contact_at_sec); tandai hero_kilat:false + "
                    "ledger_exempt_reason bila klip napas/cliffhanger")
            elif not hero_flag and len(
                    str(clip.get("ledger_exempt_reason", "")).split()) < 3:
                err(f"{where}: klip pengecualian hero_kilat:false wajib "
                    "ledger_exempt_reason >=3 kata (alasan klip ini "
                    "bukan klip Hero Kilat 6-9 kontak)")
            is_horde = bool(clip.get("horde")) or hero_flag is True \
                or (hero_flag is None and is_combat_label)
            if is_horde and not (isinstance(kills, int) and kills > 0) \
                    and _blank(clip.get("destruction")):
                err(f"{where}: klip horde/hero_kilat tanpa "
                    "monster_kills>0 dan tanpa destruction; monster "
                    "wajib membunuh/merusak terbaca per klip horde")
            cumulative = clip.get("ledger_cumulative")
            if cumulative is None:
                ledger_cumulative_missing += 1
            elif not isinstance(cumulative, dict):
                err(f"{where}: ledger_cumulative wajib objek "
                    "{bitten, transformed, killed}")
            else:
                for key in ("bitten", "transformed", "killed"):
                    value = cumulative.get(key)
                    if not isinstance(value, int) \
                            or isinstance(value, bool) or value < 0:
                        err(f"{where}: ledger_cumulative.{key} wajib "
                            f"bilangan bulat >=0, dapat {value!r}")
                        continue
                    if value < prev_cumulative[key]:
                        err(f"{where}: ledger_cumulative.{key} mundur "
                            f"{prev_cumulative[key]} -> {value}; ledger "
                            "korban kumulatif wajib monoton naik")
                for key, field in (("bitten", "neck_bites"),
                                   ("transformed",
                                    "zombie_transformations")):
                    value, delta = cumulative.get(key), clip.get(field)
                    if isinstance(value, int) \
                            and not isinstance(value, bool) \
                            and isinstance(delta, int) \
                            and not isinstance(delta, bool) \
                            and value - prev_cumulative[key] != delta:
                        err(f"{where}: selisih ledger_cumulative.{key} "
                            f"{value - prev_cumulative[key]} != {field} "
                            f"klip ini {delta}; ledger kumulatif tidak "
                            "konsisten dengan gigitan/transformasi klip")
                for key in prev_cumulative:
                    if isinstance(cumulative.get(key), int) \
                            and not isinstance(cumulative[key], bool):
                        prev_cumulative[key] = cumulative[key]
        # Klip kontak dihitung dari bukti, bukan label saja: episode
        # baru wajib combat_evidence menunjuk beat+detik kontak nyata.
        is_combat = is_combat_label
        if episode_baru and is_combat_label:
            ev = clip.get("combat_evidence") or {}
            ev_beat = ev.get("beat_id") if isinstance(ev, dict) else None
            ev_at = ev.get("at_sec") if isinstance(ev, dict) else None
            beat_ids = {b.get("id") for b in beats if isinstance(b, dict)}
            if ev_beat not in beat_ids or not isinstance(ev_at, (int, float)) \
                    or isinstance(ev_at, bool):
                err(f"{where}: combat_evidence wajib "
                    "{beat_id, at_sec} menunjuk beat kontak pertama; "
                    "label combat/mode saja tidak dihitung klip kontak")
                is_combat = False
            elif not any(abs(ct - ev_at) <= CONTACT_GUARD_SEC
                         for ct in contact_times):
                err(f"{where}: combat_evidence.at_sec {ev_at:g} tidak "
                    "cocok contact_at_sec mana pun (+-0,2s)")
                is_combat = False
        if is_combat:
            combat_clips += 1
        if dialogue_turns:
            dialogue_clips += 1
        story = clip.get("story") or {}
        missing_story = [f for f in ("new_info", "carrier", "consequence")
                         if _blank(story.get(f))]
        if missing_story:
            wajib(f"{where}: story.{'/'.join(missing_story)} kosong "
                  "(tempur bercerita: info baru, pembawa dialog/visual, "
                  "akibat wajib tertulis)", gate="story_gate")
        if episode_baru and not _blank(story.get("carrier")):
            carrier = str(story["carrier"]).strip()
            visual = re.match(r"^(visual|overlay|subtitle):\s*(.+)$",
                              carrier, re.IGNORECASE)
            if carrier in clip_line_ids:
                pass  # pembawa = baris dialog nyata di klip ini
            elif visual and len(visual.group(2).split()) >= 3:
                pass  # pembawa visual/overlay/subtitle + deskripsi
            elif carrier.lower() in ("visual", "overlay", "subtitle") \
                    and len(str(story.get("carrier_desc", "")).split()) >= 3:
                pass
            else:
                err(f"{where}: story.carrier {carrier!r} tidak sah; wajib "
                    "line_id dialog di klip ini, atau "
                    "'visual:/overlay:/subtitle: <deskripsi >=3 kata>'")
        # Filler = info kosong ATAU sama persis klip sebelumnya.
        new_info_norm = " ".join(normalize_tokens(
            str(story.get("new_info", ""))))
        is_filler = is_combat and (not new_info_norm
                                   or new_info_norm == prev_new_info)
        if is_filler:
            filler_streak += 1
            max_filler_streak = max(max_filler_streak, filler_streak)
        else:
            filler_streak = 0
        prev_new_info = new_info_norm

        # Prop teleport: rantai state_in -> prop_states tiap beat -> state_out;
        # tiap perubahan wajib prop_transitions pada beat penyebabnya.
        props_in = (clip.get("state_in") or {}).get("props", {})
        props_out = (clip.get("state_out") or {}).get("props", {})
        if isinstance(props_in, dict) and isinstance(props_out, dict):
            current = dict(props_in)
            for beat in beats:
                declared = beat.get("prop_states") or {}
                beat_trans = {t.get("prop_id")
                              for t in beat.get("prop_transitions", [])}
                for prop_id, new_state in declared.items():
                    if current.get(prop_id) != new_state \
                            and prop_id not in beat_trans:
                        err(f"{where} beat {beat.get('id', '?')}: prop {prop_id} "
                            "berubah state tanpa prop_transitions (teleport)")
                    current[prop_id] = new_state
            for prop_id in set(current) | set(props_out):
                if current.get(prop_id) != props_out.get(prop_id):
                    err(f"{where}: prop {prop_id} di state_out berbeda dari "
                        "rantai beat tanpa transisi tercatat (teleport)")

        # Konflik negative sederhana.
        neg_text = " ".join(negatives).lower()
        act_text = " ".join(action_text).lower()
        if any(p in neg_text for p in ("no dialogue", "tanpa dialog")) and dialogue_turns:
            err(f"{where}: negative melarang dialog tetapi klip punya dialog")
        for neg_phrases, triggers in NEGATIVE_CONFLICTS:
            if any(p in neg_text for p in neg_phrases) \
                    and any(t in act_text for t in triggers):
                err(f"{where}: negative {neg_phrases[0]!r} bertentangan "
                    "dengan aksi/suara klip")

        # Rantai state mengikuti depends_on (induk state = depends_on
        # terakhir), bukan urutan daftar; branch paralel sah.
        break_reason = clip.get("state_break_reason")
        if episode_baru and break_reason:
            br = break_reason if isinstance(break_reason, dict) else {}
            br_type = br.get("type") or str(break_reason).split(":")[0].strip()
            br_note = br.get("note") or (str(break_reason).split(":", 1)[1]
                                         if ":" in str(break_reason) else "")
            if br_type not in STATE_BREAK_TYPES \
                    or len(str(br_note).split()) < 3:
                err(f"{where}: state_break_reason wajib "
                    f"'<{'|'.join(sorted(STATE_BREAK_TYPES))}>: "
                    "<kalimat >=3 kata>' (atau objek {type, note})")
        deps = [d for d in clip.get("depends_on", []) if d in clips_by_id]
        if episode_baru and prev_clip is not None and not deps \
                and not break_reason:
            err(f"{where}: klip bukan pertama tanpa depends_on dan tanpa "
                "state_break_reason; akar rantai baru wajib dinyatakan")
        parent = clips_by_id.get(deps[-1]) if deps else (
            None if episode_baru else prev_clip)
        if parent is not None and parent is not clip \
                and not break_reason:
            prev_out = parent.get("state_out") or {}
            cur_in = clip.get("state_in") or {}
            if prev_out != cur_in:
                changed = sorted(k for k in set(prev_out) | set(cur_in)
                                 if prev_out.get(k) != cur_in.get(k))
                err(f"{where}: state_in != state_out induk "
                    f"({parent.get('clip_id')}); kunci berubah: {changed}. "
                    "Samakan, atau isi state_break_reason bila lompatan disengaja")
        prev_clip = clip

        # Panjang prompt hasil render.
        try:
            prompt = render_clip(manifest, clip)
            if len(prompt) > max_chars:
                err(f"{where}: prompt hasil render {len(prompt)} karakter "
                    f"melebihi batas capability {max_chars}")
            else:
                margin = max_chars - len(prompt)
                # v1.18: margin <100 error klip generate/pilot
                # (prompt-nya dibakar ke generator; guard/adapter
                # compiler tidak boleh dibuang diam-diam).
                # Klip non-generate tetap peringatan: prompt-nya
                # tidak dikirim ke generator.
                if margin < PROMPT_MARGIN_ERROR and (
                        _clip_is_generate(clip)
                        or cid in pilot_clip_ids):
                    err(f"{where}: margin prompt hanya {margin} "
                        f"karakter ({len(prompt)}/{max_chars}) di "
                        f"bawah minimum {PROMPT_MARGIN_ERROR} "
                        "untuk klip generate/pilot; padatkan "
                        "prompt sebelum approval, margin tipis "
                        "menjebol budget saat guard ditambah")
                elif margin < PROMPT_MARGIN_WARN \
                        or margin < max_chars * PROMPT_MARGIN_WARN_PCT:
                    warnings.append(
                        f"{where}: margin prompt hanya {margin} karakter "
                        f"({len(prompt)}/{max_chars}); revisi kecil "
                        "menjebol budget, padatkan sebelum approval")
        except Exception as exc:  # render gagal = manifest rusak
            err(f"{where}: render prompt gagal: {exc}")

    if hero_gate and ledger_flag_missing:
        warnings.append(
            f"episode: {ledger_flag_missing} klip belum menyatakan "
            "hero_kilat true/false eksplisit; aturan 6-9 kontak dan "
            "ledger_exempt_reason belum ditegakkan per klip itu "
            "(migrasi manifest lama)")
    if hero_gate and ledger_cumulative_missing:
        warnings.append(
            f"episode: {ledger_cumulative_missing} klip belum punya "
            "ledger_cumulative {{bitten, transformed, killed}}; "
            "monoton/selisih ledger belum terverifikasi (migrasi "
            "manifest lama)")
    if not episode_baru and total_dialogue_turns > max_turns:
        err(f"episode: total {total_dialogue_turns} turn dialog melebihi "
            f"batas {max_turns} (project.max_dialogue_turns; manifest "
            "lama tanpa gate)")

    # Rasio tempur bercerita, skala proporsional dari baku 12 klip:
    # kontak >=8, klip dialog >=10, tanpa dialog <=2, baris 12-16.
    n = len(clips)
    if n:
        def ratio_err(msg):
            if episode_baru:
                err(msg)
            else:
                warnings.append(msg + " (gate episode baru belum menyala)")
        min_combat = math.ceil(n * 2 / 3)
        min_dialogue_clips = math.ceil(n * 5 / 6)
        max_silent = n - min_dialogue_clips
        min_lines = n
        # Drama dialog-led: maks 1,5 baris/klip rata-rata (18/12);
        # tempur: maks 4/3 agar ceramah tidak mengalahkan kontak.
        # Micro-drama non-tempur adalah pengecualian genre yang
        # lebih spesifik: tepat 2 baris/klip (narasi-micro-drama),
        # jadi plafonnya 2n, bukan 1,5n.
        if n < 4:
            # Pilot/klip pendek: anggaran timing per klip yang
            # berlaku (maks 3 baris pendek), bukan rasio episode.
            max_lines = 3 * n
        elif combat_ratio:
            max_lines = math.ceil(n * 4 / 3)
        elif genre == "micro_drama":
            max_lines = 2 * n
        else:
            max_lines = math.ceil(n * 3 / 2)
        if combat_ratio and combat_clips < min_combat:
            ratio_err(f"episode: klip tempur/kontak {combat_clips}/{n} "
                      f"di bawah rasio tempur bercerita >={min_combat}")
        if dialogue_clips < min_dialogue_clips:
            ratio_err(f"episode: klip berdialog {dialogue_clips}/{n} "
                      f"di bawah rasio >={min_dialogue_clips}; penonton "
                      "kehilangan narasi di tengah pertempuran")
        if n - dialogue_clips > max_silent:
            ratio_err(f"episode: klip tanpa dialog {n-dialogue_clips} "
                      f"melebihi maks {max_silent}")
        if total_dialogue_turns < min_lines:
            ratio_err(f"episode: total dialog {total_dialogue_turns} baris "
                      f"di bawah {min_lines}; dialog pembawa alur kurang")
        if total_dialogue_turns > max_lines:
            ratio_err(f"episode: total dialog {total_dialogue_turns} baris "
                      f"melebihi {max_lines}; "
                      + ("ceramah mengalahkan tempur" if combat_ratio
                         else "dialog drama melebihi 1,5 baris/klip"))
        if max_filler_streak > 1:
            ratio_err(f"episode: {max_filler_streak} klip tempur filler "
                      "berturut-turut tanpa info baru (maks 1)")

    if project.get("cinema_director_gate"):
        _SCREEN_DIRS = {
            "left_to_right", "right_to_left", "toward_camera",
            "away_from_camera", "locked_axis",
        }
        for idx, clip in enumerate(clips, 1):
            cid = clip.get("clip_id") or f"clip_{idx}"
            if len(str(clip.get("causal_link") or "").strip()) < 6:
                errors.append(
                    f"{cid}: wajib causal_link (>=6 karakter, pola Oleh karena itu/Tetapi) saat cinema_director_gate=true"
                )
            dl = clip.get("depth_layers")
            if not isinstance(dl, dict) or not all(
                str(dl.get(k) or "").strip()
                for k in ("foreground", "midground", "background")
            ):
                errors.append(
                    f"{cid}: wajib depth_layers {{foreground, midground, background}} non-kosong saat cinema_director_gate=true"
                )
            sd = str(
                clip.get("screen_direction")
                or (clip.get("continuity") or {}).get("screen_direction")
                or ""
            ).strip()
            if sd not in _SCREEN_DIRS:
                errors.append(
                    f"{cid}: screen_direction '{sd}' tidak valid; pilih salah satu {sorted(_SCREEN_DIRS)}"
                )
            if not str(clip.get("color_mood") or "").strip():
                errors.append(
                    f"{cid}: wajib color_mood (resep Color Script 3 Babak) saat cinema_director_gate=true"
                )

    canon_lock = project.get("canon_state_lock")
    if isinstance(canon_lock, dict) and canon_lock and clips:
        first_clip = clips[0]
        first_cid = first_clip.get("clip_id") or "C01"
        state_in = first_clip.get("state_in") or {}
        if not first_clip.get("state_break"):
            for k, expected in canon_lock.items():
                if state_in.get(k) != expected:
                    errors.append(
                        f"{first_cid}: canon_state_lock drift pada '{k}' "
                        f"(terbaca {state_in.get(k)!r}, terkunci {expected!r}); "
                        "perbaiki state_in atau catat state_break yang disetujui pemilik"
                    )

    if character_lock_on:
        for aid, asset in assets.items():
            if not isinstance(asset, dict) or asset.get("type") != "character":
                continue
            role = str(asset.get("reference_role") or "").lower()
            if "crowd" in role or "silhouette" in role:
                continue
            sheet = (asset.get("reference_file") or asset.get("group_sheet")
                     or asset.get("character_sheet"))
            if aid not in realism_ref_reported:
                if not str(sheet or "").strip():
                    errors.append(
                        f"assets.{aid}: wajib reference_file/group_sheet (sheet tokoh) saat character_lock_gate=true"
                    )
                if not str(asset.get("sha256") or "").strip():
                    errors.append(
                        f"assets.{aid}: wajib sha256 sheet tokoh saat character_lock_gate=true"
                    )
            passport_words = len(str(asset.get("passport") or "").split())
            if passport_words < 6:
                errors.append(
                    f"assets.{aid}: passport terlalu pendek ({passport_words} kata, min 6 kata jangkar wajah/kostum/properti) saat character_lock_gate=true"
                )

    # Gerbang ensemble hidup (P0 2026-12-19, arahan pemilik: peran
    # pembantu/pendukung wajib, episode 3 orang terasa hambar):
    # matriks elemen per klip, cast registry ber-ID REF-*, first-frame
    # storyboard per klip, pilot ensemble beban tertinggi. Opt-in
    # project.ensemble_gate=true; manifest lama tanpa gate hanya
    # peringatan agar tidak rusak retroaktif.
    if project.get("ensemble_gate"):
        _TIERS = {"A", "B", "C"}
        _B_FUNCTIONS = {"saksi", "penolong", "penghalang",
                        "pembawa_info", "cermin_moral"}
        ref_ids = {}
        tier_counts = {"A": 0, "B": 0, "C": 0}
        c_headcount = 0
        asset_clip_count = {}
        for clip in clips:
            if isinstance(clip, dict):
                for ref in clip.get("asset_refs", []) or []:
                    asset_clip_count[ref] = asset_clip_count.get(ref, 0) + 1
        for aid, asset in assets.items():
            if not isinstance(asset, dict):
                continue
            where = f"assets.{aid}"
            ref_id = str(asset.get("ref_id") or "")
            if not re.fullmatch(r"REF-[A-Z0-9]+(?:-[A-Z0-9]+)*", ref_id):
                err(f"{where}: ref_id {ref_id!r} tidak sah; cast "
                    "registry wajib ID pola REF-NAMA saat "
                    "ensemble_gate=true")
            elif ref_id in ref_ids:
                err(f"{where}: ref_id {ref_id} duplikat dengan "
                    f"assets.{ref_ids[ref_id]}")
            else:
                ref_ids[ref_id] = aid
            if asset_clip_count.get(aid, 0) >= 2:
                if _blank(asset.get("reference_file")):
                    err(f"{where}: tampil di "
                        f"{asset_clip_count[aid]} klip tanpa "
                        "reference_file; entitas berulang wajib "
                        "sheet/referensi saat ensemble_gate=true")
                if _blank(asset.get("sha256")):
                    err(f"{where}: tampil berulang tanpa sha256 "
                        "referensi saat ensemble_gate=true")
            if asset.get("type") != "character":
                continue
            tier = str(asset.get("ensemble_tier") or "").strip().upper()
            if tier not in _TIERS:
                err(f"{where}: ensemble_tier {tier!r} tidak sah; "
                    "tokoh wajib lapis A/B/C saat ensemble_gate=true")
                continue
            tier_counts[tier] += 1
            if tier in ("A", "B"):
                if _blank(asset.get("reference_file")):
                    err(f"{where}: tokoh lapis {tier} wajib "
                        "reference_file (character sheet) saat "
                        "ensemble_gate=true")
                if _blank(asset.get("sha256")):
                    err(f"{where}: tokoh lapis {tier} wajib sha256 "
                        "sheet saat ensemble_gate=true")
            if tier == "B":
                fn = str(asset.get("story_function") or "").strip()
                if fn not in _B_FUNCTIONS:
                    err(f"{where}: story_function {fn!r} tidak sah; "
                        f"pendukung wajib fungsi {sorted(_B_FUNCTIONS)}")
                if len(str(asset.get("removal_test") or "").split()) < 5:
                    err(f"{where}: removal_test wajib >=5 kata; tulis "
                        "apa yang hilang dari adegan bila pendukung "
                        "ini dihapus (uji hapus)")
            if tier == "C":
                head = asset.get("headcount", 1)
                if not isinstance(head, int) or isinstance(head, bool) \
                        or head < 1:
                    err(f"{where}: headcount figuran wajib bilangan "
                        f"bulat >=1, dapat {head!r}")
                    head = 1
                c_headcount += head
                if len(str(asset.get("group_lock") or "").split()) < 4:
                    err(f"{where}: group_lock figuran wajib >=4 kata "
                        "(seragam/warna/aktivitas kelompok terkunci)")
        if not 1 <= tier_counts["A"] <= 3:
            err(f"episode: tokoh lapis A {tier_counts['A']} di luar "
                "1-3 saat ensemble_gate=true")
        if not 2 <= tier_counts["B"] <= 4:
            err(f"episode: pendukung lapis B {tier_counts['B']} di "
                "luar 2-4; peran pendukung wajib ada dan berfungsi "
                "saat ensemble_gate=true")
        if not 3 <= c_headcount <= 8:
            err(f"episode: figuran lapis C total {c_headcount} orang "
                "di luar 3-8 saat ensemble_gate=true")

        def _tier_of(aid):
            return str((assets.get(aid) or {}).get("ensemble_tier")
                       or "").strip().upper()

        b_dialogue = {}
        reaction_total = 0
        witness_clips = 0
        zone_blocking = {}
        clip_load = {}
        pilot_flags = []
        for idx, clip in enumerate(clips, 1):
            if not isinstance(clip, dict):
                continue
            cid = clip.get("clip_id") or f"clip_{idx}"
            ens = clip.get("ensemble")
            if not isinstance(ens, dict) or not ens:
                err(f"{cid}: ensemble (matriks elemen) kosong; wajib "
                    "{zone, tier_a[], tier_b[], tier_c_headcount, "
                    "readable_faces, visible_people, blocking_lock} "
                    "saat ensemble_gate=true")
                continue
            zone = str(ens.get("zone") or "").strip()
            if not zone:
                err(f"{cid}: ensemble.zone kosong")
            blocking = str(ens.get("blocking_lock") or "").strip()
            if len(blocking.split()) < 6:
                err(f"{cid}: ensemble.blocking_lock wajib >=6 kata "
                    "(posisi kiri/tengah/kanan + arah hadap per lapis)")
            elif zone:
                if zone in zone_blocking and \
                        zone_blocking[zone] != blocking:
                    err(f"{cid}: blocking_lock zona {zone!r} berbeda "
                        "dari klip lain zona sama; wajib verbatim "
                        "identik per zona")
                zone_blocking.setdefault(zone, blocking)
            refs = clip.get("asset_refs", []) or []
            listed = {}
            for tier in ("A", "B"):
                ids = ens.get(f"tier_{tier.lower()}")
                if not isinstance(ids, list):
                    err(f"{cid}: ensemble.tier_{tier.lower()} wajib "
                        "daftar ID tokoh")
                    ids = []
                listed[tier] = ids
                for aid in ids:
                    if aid not in refs:
                        err(f"{cid}: ensemble tier_{tier.lower()} "
                            f"{aid} absen dari asset_refs klip")
                    elif _tier_of(aid) != tier:
                        err(f"{cid}: ensemble tier_{tier.lower()} "
                            f"{aid} lapisnya {_tier_of(aid)!r}, "
                            "bukan " + tier)
            for ref in refs:
                if _tier_of(ref) in ("A", "B") and \
                        ref not in listed["A"] + listed["B"]:
                    err(f"{cid}: tokoh {ref} lapis {_tier_of(ref)} di "
                        "asset_refs tetapi absen dari matriks ensemble")
            c_head = ens.get("tier_c_headcount")
            if not isinstance(c_head, int) or isinstance(c_head, bool) \
                    or c_head < 0:
                err(f"{cid}: ensemble.tier_c_headcount wajib bilangan "
                    f"bulat >=0, dapat {c_head!r}")
                c_head = 0
            visible = ens.get("visible_people")
            readable = ens.get("readable_faces")
            for field, value in (("visible_people", visible),
                                 ("readable_faces", readable)):
                if not isinstance(value, int) \
                        or isinstance(value, bool) or value < 0:
                    err(f"{cid}: ensemble.{field} wajib bilangan "
                        f"bulat >=0, dapat {value!r}")
            if isinstance(visible, int) and not isinstance(visible, bool):
                expect = len(listed["A"]) + len(listed["B"]) + c_head
                if visible != expect:
                    err(f"{cid}: ensemble.visible_people {visible} != "
                        f"lapis A+B+figuran {expect}; matriks harus "
                        "jujur agar QC hitung orang bisa memeriksa")
                if visible > 6:
                    err(f"{cid}: ensemble.visible_people {visible} >6; "
                        "beban frame ensemble maksimum 6 orang")
            if isinstance(readable, int) \
                    and not isinstance(readable, bool):
                if readable > 4:
                    err(f"{cid}: ensemble.readable_faces {readable} "
                        ">4; wajah terbaca maksimum 4 per frame")
                if isinstance(visible, int) and readable > visible:
                    err(f"{cid}: ensemble.readable_faces {readable} "
                        f"> visible_people {visible}")
            speakers = []
            for beat in clip.get("beats", []) or []:
                if isinstance(beat, dict):
                    for line in beat.get("dialogue", []) or []:
                        if isinstance(line, dict):
                            speakers.append(line.get("speaker_id"))
            uniq_speakers = sorted({s for s in speakers if s})
            if len(uniq_speakers) > 2:
                err(f"{cid}: {len(uniq_speakers)} pembicara berbeda "
                    f"{uniq_speakers}; maks 2 wajah aktif berbicara "
                    "per klip ensemble")
            for spk in uniq_speakers:
                if spk not in listed["A"] + listed["B"]:
                    err(f"{cid}: pembicara {spk} absen dari matriks "
                        "ensemble lapis A/B")
                if _tier_of(spk) == "B":
                    b_dialogue[spk] = b_dialogue.get(spk, 0) + \
                        speakers.count(spk)
                if _tier_of(spk) == "C":
                    err(f"{cid}: figuran lapis C {spk} berbicara; "
                        "dialog kunci hanya lapis A/B")
            reactions = ens.get("reaction_beats") or []
            if not isinstance(reactions, list):
                err(f"{cid}: ensemble.reaction_beats wajib daftar")
                reactions = []
            for rb in reactions:
                if not isinstance(rb, dict):
                    err(f"{cid}: reaction_beats entri bukan objek")
                    continue
                reaction_total += 1
                if rb.get("asset_id") not in listed["B"]:
                    err(f"{cid}: reaction_beats asset_id "
                        f"{rb.get('asset_id')!r} wajib pendukung "
                        "lapis B yang tampil di klip ini")
                if len(str(rb.get("reaction") or "").split()) < 3:
                    err(f"{cid}: reaction_beats reaction wajib >=3 "
                        "kata terbaca tanpa dialog")
            if ens.get("witness_required"):
                witness_clips += 1
                if ens.get("witness_id") not in listed["B"]:
                    err(f"{cid}: witness_required=true tetapi "
                        f"witness_id {ens.get('witness_id')!r} bukan "
                        "pendukung lapis B yang tampil; penghinaan/"
                        "taruhan/payoff wajib disaksikan pendukung")
            ff = clip.get("first_frame")
            if not isinstance(ff, dict) or not ff:
                err(f"{cid}: first_frame kosong; wajib {{prompt, "
                    "status planned|approved, asset_refs}} "
                    "storyboard frame awal saat ensemble_gate=true")
            else:
                if len(str(ff.get("prompt") or "").split()) < 8:
                    err(f"{cid}: first_frame.prompt wajib >=8 kata "
                        "komposisi frame awal yang bisa digenerate "
                        "sebagai still")
                if ff.get("status") not in ("planned", "approved"):
                    err(f"{cid}: first_frame.status "
                        f"{ff.get('status')!r} tidak sah; pilih "
                        "planned|approved")
                ff_refs = ff.get("asset_refs")
                if not isinstance(ff_refs, list) or \
                        sorted(ff_refs) != sorted(listed["A"] +
                                                   listed["B"]):
                    err(f"{cid}: first_frame.asset_refs wajib sama "
                        "persis tokoh lapis A/B matriks ensemble")
                if ff.get("status") == "approved":
                    ff_file = _keyframe_file(ff)
                    if _blank(ff_file):
                        err(f"{cid}: first_frame approved wajib "
                            "keyframe_file/reference_file still "
                            "yang disetujui")
                    elif manifest_path is not None:
                        ff_path = Path(manifest_path).resolve().parent \
                            / str(ff_file)
                        if not ff_path.is_file():
                            err(f"{cid}: first_frame.keyframe_file "
                                f"tidak ditemukan: {ff_file}")
            load = (visible if isinstance(visible, int) else 0) + \
                (readable if isinstance(readable, int) else 0) + \
                2 * len(uniq_speakers)
            clip_load[cid] = load
            if clip.get("is_pilot"):
                pilot_flags.append(cid)
        for aid, count in sorted(b_dialogue.items()):
            if count > 2:
                err(f"episode: pendukung {aid} {count} baris dialog "
                    ">2; pendukung maks 2 baris per episode")
        if reaction_total < 2:
            err(f"episode: beat reaksi pendukung {reaction_total} "
                "<2; wajib minimal 2 reaksi pendukung terbaca "
                "saat ensemble_gate=true")
        if witness_clips < 1:
            err("episode: belum ada klip witness_required=true; "
                "penghinaan/taruhan/payoff wajib disaksikan "
                "pendukung lapis B saat ensemble_gate=true")
        pilot_id = project.get("pilot_clip_id")
        if _blank(pilot_id):
            err("project.pilot_clip_id kosong; pilot ensemble wajib "
                "dinyatakan saat ensemble_gate=true")
        elif pilot_id not in clip_load:
            err(f"project.pilot_clip_id {pilot_id!r} bukan klip "
                "dengan matriks ensemble")
        else:
            top = max(clip_load.values()) if clip_load else 0
            if clip_load[pilot_id] < top:
                err(f"project.pilot_clip_id {pilot_id} beban "
                    f"ensemble {clip_load[pilot_id]} bukan tertinggi "
                    f"({top}); pilot wajib klip ensemble beban "
                    "tertinggi (orang+wajah terbaca+2xpembicara)")
            if pilot_flags != [pilot_id]:
                err(f"episode: is_pilot wajib tepat satu klip "
                    f"{pilot_id}, dapat {pilot_flags}")
            pilot_clip = clips_by_id.get(pilot_id) or {}
            if (pilot_clip.get("first_frame") or {}).get("status") \
                    != "approved":
                err(f"{pilot_id}: first_frame pilot ensemble wajib "
                    "status approved sebelum generate batch")
    elif clips:
        warn_gate("ensemble_gate",
            "project.ensemble_gate belum menyala; matriks elemen, "
            "cast registry REF-*, first-frame per klip, dan pilot "
            "ensemble tidak ditegakkan checker. Episode micro-drama "
            "baru wajib ensemble_gate=true (P0 2026-12-19)")

    # P1 ensemble (2026-12-19): sheet multi-angle lapis A/B, plate
    # lokasi multi-view + denah zona, continuity ledger per klip,
    # rencana QC hitung orang/drift wajah, acting+voice lock
    # pendukung. Menempel pada ensemble_gate yang sama agar satu
    # flag menyalakan seluruh arsitektur ensemble.
    if project.get("ensemble_gate"):
        def _tier1(aid):
            return str((assets.get(aid) or {}).get("ensemble_tier")
                       or "").strip().upper()

        def _check_ref_file(where, label, ref_file, sha):
            if _blank(ref_file):
                err(f"{where}: {label} wajib reference_file saat "
                    "ensemble_gate P1")
                return
            if _blank(sha):
                err(f"{where}: {label} wajib sha256 saat "
                    "ensemble_gate P1")
            if manifest_path is not None:
                path = Path(manifest_path).resolve().parent / \
                    str(ref_file)
                if not path.is_file():
                    err(f"{where}: {label} reference_file tidak "
                        f"ditemukan: {ref_file}")
                elif sha and hashlib.sha256(
                        path.read_bytes()).hexdigest() != \
                        str(sha).lower():
                    err(f"{where}: {label} sha256 tidak cocok")

        voice_seen = {}
        for aid, asset in assets.items():
            if not isinstance(asset, dict) or \
                    asset.get("type") != "character":
                continue
            where = f"assets.{aid}"
            voice = " ".join(str(asset.get("voice_passport") or "")
                             .lower().split())
            if voice:
                if voice in voice_seen:
                    err(f"{where}: voice_passport identik dengan "
                        f"assets.{voice_seen[voice]}; voice lock "
                        "tiap tokoh wajib berbeda")
                voice_seen.setdefault(voice, aid)
            if _tier1(aid) in ("A", "B"):
                angles = asset.get("reference_angles")
                if not isinstance(angles, dict):
                    err(f"{where}: reference_angles kosong; tokoh "
                        "lapis A/B wajib sheet multi-angle "
                        "{front, three_quarter, profile} saat "
                        "ensemble_gate P1")
                    angles = {}
                for angle in ("front", "three_quarter", "profile"):
                    entry = angles.get(angle)
                    if not isinstance(entry, dict):
                        err(f"{where}: reference_angles.{angle} "
                            "wajib objek {reference_file, sha256}")
                        continue
                    _check_ref_file(
                        where, f"reference_angles.{angle}",
                        entry.get("reference_file"),
                        entry.get("sha256"))
            if _tier1(aid) == "B":
                if len(str(asset.get("acting_lock") or "")
                       .split()) < 6:
                    err(f"{where}: acting_lock pendukung wajib >=6 "
                        "kata (perilaku khas, bukan label emosi) "
                        "saat ensemble_gate P1")
                if len(str(asset.get("reaction_signature") or "")
                       .split()) < 4:
                    err(f"{where}: reaction_signature pendukung "
                        "wajib >=4 kata reaksi khas yang kontras "
                        "dengan pendukung lain")

        zone_plans = {}
        for aid, asset in assets.items():
            if not isinstance(asset, dict) or \
                    asset.get("type") != "location":
                continue
            plan = asset.get("zone_plan")
            if not isinstance(plan, dict) or not plan:
                err(f"assets.{aid}: zone_plan kosong; lokasi wajib "
                    "denah zona {zona: {plate_file, sha256, "
                    "camera_side, blocking_lock}} saat "
                    "ensemble_gate P1")
                continue
            for zone, entry in plan.items():
                where = f"assets.{aid}.zone_plan.{zone}"
                if not isinstance(entry, dict):
                    err(f"{where}: wajib objek denah zona")
                    continue
                _check_ref_file(where, "plate zona",
                                entry.get("plate_file"),
                                entry.get("sha256"))
                if _blank(entry.get("camera_side")):
                    err(f"{where}: camera_side kosong; sisi kamera "
                        "sumbu 180 derajat wajib terkunci")
                if len(str(entry.get("blocking_lock") or "")
                       .split()) < 6:
                    err(f"{where}: blocking_lock denah wajib >=6 kata")
                if zone in zone_plans:
                    err(f"{where}: zona {zone!r} dideklarasikan dua "
                        "lokasi; satu zona satu denah")
                zone_plans[zone] = entry

        prev_ledger = {}
        for idx, clip in enumerate(clips, 1):
            if not isinstance(clip, dict):
                continue
            cid = clip.get("clip_id") or f"clip_{idx}"
            ens = clip.get("ensemble") or {}
            zone = str(ens.get("zone") or "").strip()
            if zone and zone not in zone_plans:
                err(f"{cid}: ensemble.zone {zone!r} tidak ada di "
                    "zone_plan lokasi mana pun; denah zona wajib "
                    "mendahului klip")
            elif zone and ens.get("blocking_lock") and \
                    zone_plans[zone].get("blocking_lock") != \
                    ens.get("blocking_lock"):
                err(f"{cid}: ensemble.blocking_lock != "
                    f"zone_plan[{zone!r}].blocking_lock; denah "
                    "adalah sumber verbatim tunggal")
            listed_ab = (ens.get("tier_a") or []) + \
                (ens.get("tier_b") or [])
            ledger = clip.get("continuity_ledger")
            if not isinstance(ledger, dict) or not ledger:
                err(f"{cid}: continuity_ledger kosong; wajib "
                    "{characters: {ID: {position, costume_state, "
                    "emotion_physical}}, props: {}, "
                    "movement_events[]} saat ensemble_gate P1")
                ledger = {}
            chars = ledger.get("characters")
            if not isinstance(chars, dict):
                err(f"{cid}: continuity_ledger.characters wajib objek")
                chars = {}
            for aid in listed_ab:
                entry = chars.get(aid)
                if not isinstance(entry, dict):
                    err(f"{cid}: continuity_ledger.characters.{aid} "
                        "hilang; tokoh tampil wajib tercatat state-nya")
                    continue
                for field in ("position", "costume_state",
                              "emotion_physical"):
                    if _blank(entry.get(field)):
                        err(f"{cid}: continuity_ledger.{aid}.{field} "
                            "kosong")
                prev = prev_ledger.get(aid)
                if prev:
                    changed = [f for f in ("position",
                                           "costume_state")
                               if prev.get(f) != entry.get(f)]
                    events = ledger.get("movement_events") or []
                    if changed and not any(
                            isinstance(e, dict) and
                            e.get("asset_id") == aid and
                            len(str(e.get("event") or "").split()) >= 3
                            for e in events):
                        err(f"{cid}: continuity_ledger {aid} berubah "
                            f"{changed} dari klip tampil sebelumnya "
                            "tanpa movement_events tercatat; "
                            "perpindahan/kostum tidak boleh teleport")
                prev_ledger[aid] = entry
            props = ledger.get("props") or {}
            if not isinstance(props, dict):
                err(f"{cid}: continuity_ledger.props wajib objek")
            else:
                for prop_id in props:
                    if prop_id not in (clip.get("asset_refs") or []):
                        err(f"{cid}: continuity_ledger.props.{prop_id} "
                            "absen dari asset_refs klip")
            qc = clip.get("qc_plan")
            if not isinstance(qc, dict) or not qc:
                err(f"{cid}: qc_plan kosong; wajib "
                    "{person_count_expected, "
                    "face_drift_checkpoints_sec, identity_assets} "
                    "saat ensemble_gate P1")
            else:
                if qc.get("person_count_expected") != \
                        ens.get("visible_people"):
                    err(f"{cid}: qc_plan.person_count_expected "
                        f"{qc.get('person_count_expected')!r} != "
                        f"ensemble.visible_people "
                        f"{ens.get('visible_people')!r}; QC hitung "
                        "orang memeriksa angka matriks")
                points = qc.get("face_drift_checkpoints_sec")
                if not isinstance(points, list) or \
                        sorted(points) != [0, 5, 10]:
                    err(f"{cid}: qc_plan.face_drift_checkpoints_sec "
                        "wajib [0, 5, 10] (QC identitas 3 titik)")
                if sorted(qc.get("identity_assets") or []) != \
                        sorted(listed_ab):
                    err(f"{cid}: qc_plan.identity_assets wajib sama "
                        "persis tokoh lapis A/B matriks ensemble")
                # Pelajaran drift K05 (2026-12-19): meja jangkar hilang
                # saat tokoh duduk karena generator me-reframe. Prop
                # jangkar zona wajib dideklarasikan dan diperiksa QC.
                anchors = qc.get("prop_anchors")
                if not isinstance(anchors, list) or not anchors:
                    err(f"{cid}: qc_plan.prop_anchors wajib daftar "
                        "prop jangkar zona yang harus tetap terlihat "
                        "sepanjang klip (pelajaran drift meja K05)")
                else:
                    for a in anchors:
                        if not isinstance(a, dict) or \
                                len(str(a.get("name") or "").split()) < 2 or \
                                len(str(a.get("frame_position") or "").split()) < 3:
                            err(f"{cid}: qc_plan.prop_anchors tiap item "
                                "wajib {{name >=2 kata, frame_position "
                                ">=3 kata}}")
                if qc.get("contact_sheet_sec") != [0, 3, 6, 9]:
                    err(f"{cid}: qc_plan.contact_sheet_sec wajib "
                        "[0, 3, 6, 9] untuk QC persistensi prop")


    # Kematangan produksi (2026-12-19, riset 49 repo GitHub):
    # shot coverage/difficulty, binding slot referensi ber-peran,
    # anti-amalgamation, sumbu kamera, profil generator, metrik
    # retensi terukur, ledger take berkode kegagalan.
    if project.get("ensemble_gate"):
        profile = str(project.get("generator_profile")
                      or "").strip().lower()
        if profile and profile not in GENERATOR_PROFILES:
            err(f"project.generator_profile {profile!r} di luar "
                f"enum {sorted(GENERATOR_PROFILES)}")
        native_max = {"veo": 8, "hailuo": 10, "kling": 15,
                      "seedance": 15, "runway": 16, "wan": 10}
        if profile in native_max and \
                CLIP_DURATION > native_max[profile]:
            err(f"klip {CLIP_DURATION:g} detik melebihi durasi "
                f"native {profile} maks {native_max[profile]} "
                "detik; rencanakan chain/extend atau ganti profil")
        flags = project.get("generator_flags") or {}
        for flag in ("prompt_optimizer", "prompt_extend",
                     "prompt_enhancement"):
            if flags.get(flag):
                warnings.append(
                    f"project.generator_flags.{flag}=true menulis "
                    "ulang prompt compiler; matikan kecuali "
                    "keputusan tercatat")
        animatic = project.get("animatic") or {}
        if animatic.get("status") != "approved":
            warn_gate("animatic_gate",
                "project.animatic belum approved; buat animatic "
                "murah (tools/animatic.py) dan setujui pacing/hook "
                "sebelum pilot video")
        retention = project.get("retention_ledger") or {}
        hook_sec = retention.get("hook_sec")
        if hook_sec is not None and not (
                isinstance(hook_sec, (int, float))
                and not isinstance(hook_sec, bool)
                and 0 < hook_sec <= 2):
            err("project.retention_ledger.hook_sec wajib 0-2 detik")
        twist = retention.get("twist_position_pct")
        if twist is not None and not (
                isinstance(twist, (int, float))
                and not isinstance(twist, bool)
                and 50 <= twist <= 90):
            err("project.retention_ledger.twist_position_pct "
                "wajib 50-90 persen durasi episode")
        failure_counts = {}
        for entry in project.get("take_ledger") or []:
            if not isinstance(entry, dict):
                err("project.take_ledger entri bukan objek")
                continue
            fclass = entry.get("failure_class")
            if fclass and fclass not in FAILURE_CLASSES:
                err(f"project.take_ledger failure_class {fclass!r} "
                    f"di luar enum {sorted(FAILURE_CLASSES)}")
            if entry.get("verdict") == "fail" and not fclass:
                err("project.take_ledger take gagal wajib "
                    "failure_class berkode")
            if fclass:
                key = (entry.get("clip_id"), fclass)
                failure_counts[key] = failure_counts.get(key, 0) + 1
        for (cid, fclass), count in failure_counts.items():
            if count >= 3:
                err(f"{cid}: {count}x gagal kelas {fclass}; "
                    "rencanakan ulang staging, jangan retry prompt "
                    "yang sama")
        for idx, clip in enumerate(clips, 1):
            cid = clip.get("clip_id") or f"clip_{idx}"
            ens = clip.get("ensemble") or {}
            shot = clip.get("shot")
            if not isinstance(shot, dict) or not shot:
                err(f"{cid}: shot kosong; wajib {{story_information, "
                    "coverage_role, difficulty_score, retry_budget, "
                    "axis_side} (coverage sebagai keputusan)")
                shot = {}
            if len(str(shot.get("story_information") or "")
                   .split()) < 4:
                err(f"{cid}: shot.story_information wajib >=4 kata "
                    "info baru penonton")
            if shot.get("coverage_role") not in COVERAGE_ROLES:
                err(f"{cid}: shot.coverage_role "
                    f"{shot.get('coverage_role')!r} di luar enum "
                    f"{sorted(COVERAGE_ROLES)}")
            diff = shot.get("difficulty_score")
            if not isinstance(diff, int) or isinstance(diff, bool) \
                    or not 1 <= diff <= 5:
                err(f"{cid}: shot.difficulty_score wajib 1-5")
            budget = shot.get("retry_budget")
            if not isinstance(budget, int) \
                    or isinstance(budget, bool) \
                    or not 0 <= budget <= 2:
                err(f"{cid}: shot.retry_budget wajib 0-2 "
                    "(retake maks 2 sebelum eskalasi)")
            if shot.get("axis_side") not in (
                    "left", "right", "locked"):
                err(f"{cid}: shot.axis_side wajib left|right|locked "
                    "(sisi sumbu 180 derajat tercatat)")
            slots = clip.get("reference_slots")
            if not isinstance(slots, list) or not slots:
                err(f"{cid}: reference_slots kosong; wajib daftar "
                    "terurut {slot, role, asset_id} agar referensi "
                    "tidak dirata-rata model")
                slots = []
            if len(slots) > 5:
                err(f"{cid}: reference_slots {len(slots)} melebihi "
                    "plafon 5 referensi terpilih per klip")
            seen_slots = set()
            identity_assets = set()
            for entry in slots:
                if not isinstance(entry, dict):
                    err(f"{cid}: reference_slots entri bukan objek")
                    continue
                slot = entry.get("slot")
                if slot in seen_slots:
                    err(f"{cid}: reference_slots slot {slot!r} ganda")
                seen_slots.add(slot)
                if entry.get("role") not in REF_ROLES:
                    err(f"{cid}: reference_slots role "
                        f"{entry.get('role')!r} di luar enum "
                        f"{sorted(REF_ROLES)}")
                if entry.get("role") == "identity":
                    identity_assets.add(entry.get("asset_id"))
                if entry.get("asset_id") not in assets:
                    err(f"{cid}: reference_slots asset "
                        f"{entry.get('asset_id')!r} tidak terdaftar")
            matrix_ab = set(ens.get("tier_a") or []) | \
                set(ens.get("tier_b") or [])
            if slots and identity_assets != matrix_ab:
                err(f"{cid}: slot identity {sorted(identity_assets)} "
                    f"!= tokoh A/B matriks {sorted(matrix_ab)}; "
                    "tepat satu aset wajah kanonik per tokoh tampil")
            if (ens.get("readable_faces") or 0) >= 2 and len(
                    str(clip.get("spatial_separation") or "")
                    .split()) < 5:
                err(f"{cid}: spatial_separation wajib >=5 kata "
                    "bila >=2 wajah terbaca (anti-amalgamation: "
                    "pisah spasial, tanpa kontak wajah-ke-wajah)")

    # P2 ensemble (2026-12-19): arc pendukung antar-episode dan
    # ledger retensi sebagai field manifest yang dicek, bukan
    # catatan bebas yang hilang antar-sesi.
    if project.get("ensemble_gate"):
        arc = project.get("supporting_arc_ledger")
        if not isinstance(arc, list) or not arc:
            err("project.supporting_arc_ledger kosong; wajib daftar "
                "{asset_id, debt_or_change, payoff_episode} agar "
                "pendukung kembali dengan utang budi/perubahan "
                "sikap antar-episode")
            arc = []
        arc_assets = set()
        for entry in arc:
            if not isinstance(entry, dict):
                err("project.supporting_arc_ledger entri bukan objek")
                continue
            aid = entry.get("asset_id")
            arc_assets.add(aid)
            if str((assets.get(aid) or {}).get("ensemble_tier")
                   or "").strip().upper() != "B":
                err(f"project.supporting_arc_ledger {aid!r} bukan "
                    "pendukung lapis B terdaftar")
            if len(str(entry.get("debt_or_change") or "")
                   .split()) < 5:
                err(f"project.supporting_arc_ledger {aid}: "
                    "debt_or_change wajib >=5 kata")
            if _blank(entry.get("payoff_episode")):
                err(f"project.supporting_arc_ledger {aid}: "
                    "payoff_episode kosong; utang pendukung wajib "
                    "punya episode pembayaran")
        b_assets = {aid for aid, a in assets.items()
                    if isinstance(a, dict) and
                    str(a.get("ensemble_tier") or "").strip().upper()
                    == "B"}
        for aid in sorted(b_assets - arc_assets):
            err(f"project.supporting_arc_ledger: pendukung {aid} "
                "belum punya arc antar-episode")
        retention = project.get("retention_ledger")
        if not isinstance(retention, dict) or not retention:
            err("project.retention_ledger kosong; wajib {hook, "
                "reaction_beats_planned, cliffhanger} agar pola "
                "penahan penonton tercatat")
        else:
            for field in ("hook", "cliffhanger"):
                if len(str(retention.get(field) or "").split()) < 4:
                    err(f"project.retention_ledger.{field} wajib "
                        ">=4 kata spesifik episode ini")
            planned = retention.get("reaction_beats_planned")
            if not isinstance(planned, int) or \
                    isinstance(planned, bool) or planned < 2:
                err("project.retention_ledger."
                    "reaction_beats_planned wajib bilangan >=2")

    # Gerbang kontinuitas antar klip (riset repo 2026-12-19, keluhan
    # transisi Episode 10): Join Contract per sambungan, mode
    # chain/storyboard, continuity lock ber-ID, start/end state,
    # safety insert. Episode baru menyalakan continuity_gate=true;
    # manifest lama tanpa gate hanya peringatan.
    if project.get("continuity_gate"):
        locks = project.get("continuity_locks")
        if not isinstance(locks, dict) or not locks:
            err("project.continuity_locks: wajib objek non-kosong "
                "{LOCK-ID: frasa terkunci verbatim} saat "
                "continuity_gate=true")
            locks = {}
        for lock_id, phrase in locks.items():
            if not str(lock_id).startswith("LOCK-"):
                err(f"project.continuity_locks.{lock_id}: ID wajib "
                    "berawalan LOCK-")
            if len(str(phrase or "").split()) < 4:
                err(f"project.continuity_locks.{lock_id}: frasa "
                    "terkunci terlalu pendek (min 4 kata verbatim)")
        inserts = project.get("safety_inserts")
        if not isinstance(inserts, list) or not inserts:
            err("project.safety_inserts: wajib daftar insert "
                "pengaman terencana saat continuity_gate=true")
        for idx, clip in enumerate(clips, 1):
            cid = clip.get("clip_id") or f"clip_{idx}"
            mode = clip.get("continuity_mode")
            if mode not in ("chain", "storyboard"):
                err(f"{cid}: continuity_mode {mode!r} tidak valid; "
                    "pilih chain (satu lokasi, frame akhir klip "
                    "sebelumnya jadi jangkar) atau storyboard "
                    "(ganti zona)")
            for field in ("start_state", "end_state"):
                if len(str(clip.get(field) or "").split()) < 4:
                    err(f"{cid}: wajib {field} deklaratif >=4 kata "
                        "saat continuity_gate=true")
            for lock_id in clip.get("continuity_locks", []) or []:
                if lock_id not in locks:
                    err(f"{cid}: continuity_locks merujuk {lock_id!r} "
                        "yang tidak ada di project.continuity_locks")
        joins = manifest.get("joins")
        expected_joins = max(len(clips) - 1, 0)
        if not isinstance(joins, list) or len(joins) != expected_joins:
            err(f"joins: wajib {expected_joins} Join Contract "
                f"(satu per pasangan klip bersebelahan), dapat "
                f"{len(joins) if isinstance(joins, list) else 'bukan daftar'}")
            joins = joins if isinstance(joins, list) else []
        _JOIN_FIELDS = ("from_clip", "to_clip", "end_state",
                        "start_state", "delta", "risk", "hard_cut",
                        "bridge", "sound_bridge", "fallback")
        for j, join in enumerate(joins, 1):
            where = f"joins[{j}]"
            if not isinstance(join, dict):
                err(f"{where}: wajib objek Join Contract")
                continue
            for field in _JOIN_FIELDS:
                if _blank(join.get(field)):
                    err(f"{where}: field Join Contract kosong: {field}")
            if join.get("risk") not in ("low", "medium", "high",
                                        "forbidden-hard-cut"):
                err(f"{where}: risk {join.get('risk')!r} tidak valid; "
                    "pilih low/medium/high/forbidden-hard-cut")
            if j <= expected_joins:
                want_from = clips[j - 1].get("clip_id")
                want_to = clips[j].get("clip_id")
                if join.get("from_clip") != want_from or \
                        join.get("to_clip") != want_to:
                    err(f"{where}: from/to harus {want_from}->{want_to}, "
                        f"dapat {join.get('from_clip')}->"
                        f"{join.get('to_clip')}")
    elif clips:
        warn_gate("continuity_gate",
            "project.continuity_gate belum menyala; Join Contract, "
            "mode chain/storyboard, dan continuity lock tidak "
            "ditegakkan checker. Episode baru wajib "
            "continuity_gate=true (riset kontinuitas 2026-12-19)")

    # --- Gerbang dialog hidup (evaluasi 2026-12-20: 12 slogan
    # satu arah = dialog benar tetapi belum hidup) ---
    if project.get("dialogue_alive_gate"):
        _all_lines = [(c, l) for c in clips
                      for b in (c.get("beats") or []) if isinstance(b, dict)
                      for l in (b.get("dialogue") or []) if isinstance(l, dict)]
        _exchange = any(
            len({l.get("speaker_id") for b in (c.get("beats") or [])
                 if isinstance(b, dict)
                 for l in (b.get("dialogue") or []) if isinstance(l, dict)}) >= 2
            for c in clips)
        if len(clips) >= 6 and not _exchange:
            errors.append("dialogue_alive_gate: tidak ada satu pun klip "
                          "pertukaran dua pembicara; dialog satu arah "
                          "adalah slogan, bukan percakapan")
        if len(clips) >= 6 and not any(
                (c.get("story") or {}).get("ordinary_line") for c in clips):
            errors.append("dialogue_alive_gate: wajib >=1 baris biasa/"
                          "manusiawi (story.ordinary_line) sebelum baris "
                          "besar agar kontras bekerja")
        if len(clips) >= 6 and not any(l.get("subtext") for _, l in _all_lines):
            warnings.append("dialogue_alive_gate: tidak ada baris ber-subteks; "
                            "yang dikatakan selalu sama dengan yang dimaksud")

    # --- Gerbang finishing + skor film (riset 2026-12-20) ---
    if project.get("finishing_gate"):
        fin = project.get("finishing") or {}
        for key in ("subtitle_berjalan", "watermark", "kredit",
                    "backsound"):
            if not fin.get(key):
                errors.append(f"finishing_gate: finishing.{key} wajib "
                              "dinyatakan (atau penolakan tertulis pemilik "
                              "di finishing.penolakan)")
        cues = [(c.get("story") or {}).get("score_cue") for c in clips]
        if clips and not any(cues):
            errors.append("finishing_gate: tidak ada cue sheet skor "
                          "(story.score_cue) per klip")
        intensities = [c.get("intensity") for c in cues
                       if isinstance(c, dict) and c.get("intensity") is not None]
        if len(intensities) >= 6 and len(set(intensities)) == 1:
            errors.append("finishing_gate: intensitas skor datar di semua "
                          "klip; skor harus mengikuti emosi adegan")
        if fin.get("backsound") and not (project.get("music_bible") or {}).get("license"):
            errors.append("finishing_gate: music_bible.license wajib "
                          "(rute generate + status komersial)")

    # --- Gerbang Attention War L0 (otak strategi pemilik) ---
    if project.get("attention_gate"):
        att = project.get("attention") or {}
        if not isinstance(att, dict):
            err("attention_gate: project.attention wajib objek brief")
            att = {}
        for key in ("audience", "promise", "hook_type", "friction",
                    "discussion_question", "metric"):
            if not att.get(key):
                errors.append(f"attention_gate: attention.{key} wajib "
                              "(brief fase 0 sebelum bible)")
        if att.get("hook_type") and att["hook_type"] not in (
                "curiosity", "contradiction", "benefit", "warning",
                "story", "mystery", "specificity", "question"):
            errors.append("attention_gate: hook_type di luar perpustakaan hook")
        for key in ("anchor_line", "next_episode_title"):
            if not att.get(key):
                errors.append(f"attention_gate: attention.{key} wajib "
                              "(jangkar hashtag + janji episode berikut)")
        bc = att.get("binary_choice") or {}
        if not (bc.get("a") and bc.get("b") and bc.get("payoff")):
            errors.append("attention_gate: binary_choice a/b/payoff wajib "
                          "(friction lahir dari dilema, dibayar episode berikut)")
        if att.get("friction") and att["friction"] not in (
                "trade_off", "experience_gap", "resource_gap",
                "interpretation_gap", "expectation_gap"):
            errors.append("attention_gate: friction di luar lima sumber gesekan")
        # Field Attention War baru (Fase 1 P0): celah rasa ingin
        # tahu, payoff yang membayar janji, pemicu komentar,
        # paket distribusi wajib; rencana multiplication dan
        # pengukuran diperingatkan bila hilang. Tipe longgar:
        # string/daftar/objek non-kosong diterima (distribution_
        # pack boleh objek/array/string), kosong = hilang.
        def _att_filled(value):
            if isinstance(value, str):
                return bool(value.strip())
            if isinstance(value, (list, dict)):
                return bool(value)
            return False

        for key in ATTENTION_REQUIRED_NEW:
            if not _att_filled(att.get(key)):
                errors.append(
                    f"attention_gate: attention.{key} wajib "
                    "non-kosong (Attention War: curiosity_gap, "
                    "reward_payoff, comment_trigger, "
                    "distribution_pack)")
        for key in ATTENTION_WARN_NEW:
            if not _att_filled(att.get(key)):
                warnings.append(
                    f"attention_gate: attention.{key} kosong; "
                    "rencanakan turunan konten dan pengukuran "
                    "sebelum rilis")


    # --- Gerbang HOTNEWS (v1.26): brief berita viral di dalam
    # manifest menegakkan checker HOTNEWS yang sama; brief
    # kedaluwarsa atau berisiko merah memblokir generate.
    if project.get("hotnews_gate"):
        news = project.get("news_attention")
        if not isinstance(news, dict):
            err("hotnews_gate: project.news_attention wajib objek brief")
        else:
            try:
                from check_hotnews import check_brief, parse_time
            except ImportError:  # dipanggil sebagai modul paket
                from tools.check_hotnews import check_brief, parse_time
            stage = project.get("hotnews_stage") or "preflight"
            now = parse_time(project.get("hotnews_now")) \
                if project.get("hotnews_now") else None
            hn_errors, hn_warnings = check_brief(
                news, stage=stage, now=now)
            for message in hn_errors:
                err(f"hotnews_gate: {message}")
            for message in hn_warnings:
                warnings.append(f"hotnews_gate: {message}")

    # --- Gerbang bible + kejelasan cerita (evaluasi episode blockbuster,
    # 2026-12-20): master bible & character sheet sebelum naskah,
    # aturan dunia + keadilan antagonis dibawa dialog awal, ledger
    # luka berakibat, keraguan hero, kemenangan pendukung. Opt-in
    # project.bible_gate / project.story_clarity_gate.
    if project.get("bible_gate"):
        bible = project.get("master_bible")
        if not isinstance(bible, dict) or _blank(bible.get("file")):
            err("project.master_bible.file wajib saat bible_gate=true; "
                "master bible dibuat sebelum naskah/manifest")
        for aid, asset in assets.items():
            if not isinstance(asset, dict):
                continue
            sheet = (asset.get("reference_file") or asset.get("group_sheet")
                     or asset.get("location_sheet") or asset.get("prop_sheet")
                     or asset.get("character_sheet"))
            if _blank(sheet):
                err(f"assets.{aid}: wajib sheet (character/group/location/"
                    "prop) saat bible_gate=true; sheet dibuat sebelum generate")
            elif _blank(asset.get("sha256")):
                err(f"assets.{aid}: wajib sha256 sheet saat bible_gate=true")
    if project.get("story_clarity_gate"):
        early_lines = {}
        for ci, clip in enumerate(clips[:3]):
            for beat in clip.get("beats", []) or []:
                if isinstance(beat, dict):
                    for line in beat.get("dialogue", []) or []:
                        if isinstance(line, dict) and line.get("line_id"):
                            early_lines[line["line_id"]] = ci
        for field in ("world_rule", "antagonist_justice"):
            spec = project.get(field)
            if not isinstance(spec, dict) or _blank(spec.get("statement")):
                err(f"project.{field}.statement wajib saat "
                    "story_clarity_gate=true")
            elif spec.get("carrier_line_id") not in early_lines:
                err(f"project.{field}.carrier_line_id "
                    f"{spec.get('carrier_line_id')!r} wajib dialog di "
                    "3 klip pertama; aturan tersirat visual tidak cukup")
        doubt = [c for c in clips if isinstance(c.get("story"), dict)
                 and c["story"].get("hero_doubt_beat")]
        if not doubt:
            err("story_clarity_gate: wajib >=1 klip story.hero_doubt_beat; "
                "hero yang tak pernah ragu membuat pilihan tak terasa berat")
        wins = [c for c in clips if isinstance(c.get("story"), dict)
                and c["story"].get("supporting_win_beat")]
        if len(clips) >= 6 and not wins:
            err("story_clarity_gate: episode >=6 klip wajib >=1 "
                "story.supporting_win_beat; pendukung tanpa kemenangan "
                "terasa dekorasi")
        if _blank(project.get("audio_motif")):
            warnings.append("project.audio_motif kosong; tanpa motif musik "
                            "emosi klimaks bertumpu efek saja")
    # Ledger luka/kerusakan: monoton antar-klip bila dinyatakan.
    _prev_state = {}
    for clip in clips:
        state = clip.get("character_state")
        if not isinstance(state, dict):
            continue
        healed = set()
        for beat in clip.get("beats", []) or []:
            if isinstance(beat, dict):
                for h in beat.get("heals", []) or []:
                    healed.add(str(h))
        for aid, spec in state.items():
            if not isinstance(spec, dict):
                continue
            for kind in ("injuries", "damage"):
                now = set(spec.get(kind) or [])
                gone = _prev_state.get((aid, kind), set()) - now
                for item in sorted(gone):
                    if item not in healed and f"{aid}:{item}" not in healed:
                        err(f"clip {clip.get('clip_id')}: {kind} {item!r} "
                            f"pada {aid} hilang tanpa beat heals; luka "
                            "wajib berakibat/berlanjut")
                _prev_state[(aid, kind)] = now
    # Jumlah figuran persis.
    for aid, asset in assets.items():
        if isinstance(asset, dict) and isinstance(asset.get("group_lock"), dict):
            n = asset["group_lock"].get("headcount_exact")
            if n is not None and (not isinstance(n, int) or isinstance(n, bool) or n <= 0):
                err(f"assets.{aid}: group_lock.headcount_exact wajib bilangan positif")
            elif isinstance(n, int) and f"exactly {n}" not in str(asset.get("passport") or "").lower():
                warnings.append(f"assets.{aid}: passport belum memuat 'exactly {n}' "
                                "sesuai group_lock.headcount_exact")
    # Jembatan geografis antar-zona.
    for j, join in enumerate(manifest.get("joins") or [], 1):
        if isinstance(join, dict) and join.get("zone_change"):
            bridge = str(join.get("bridge") or "").lower()
            if "establishing" not in bridge and _blank(join.get("sound_bridge")):
                err(f"joins[{j}]: zone_change wajib bridge establishing "
                    "atau sound_bridge; lompatan zona tanpa jembatan "
                    "membingungkan orientasi")
    if episode_baru and fmt.get("aspect_ratio") == "16:9" and not capability.get("crop_plan"):
        warn_gate("crop_plan",
                  "format 16:9 tanpa capability.crop_plan; safe-zone "
                  "vertikal 9:16 belum direncanakan/diuji")

    # Tempo gerak aksi (skill tempo-gerak-aksi, v1.9.0; DIALOG
    # KILAT v1.11.0; TEMPUR UDARA v1.12.0 dari vonis klip 1
    # pemilik: manusia super bertarung di atas sambil terbang/
    # meluncur, bukan muter-muter di tanah). tempo_gate menyala =
    # segmen bertimestamp menutup durasi, min 4 dampak/10 dtk,
    # 6-9 kontak, segmen dialog sangat_cepat ber-impact ber-udara,
    # min 2 segmen udara/klip tempur, mengitari tanah maks 1
    # segmen, hold maks 1,5 dtk; manifest lama tanpa gate hanya
    # peringatan migrasi.
    tempo_gate = bool(project.get("tempo_gate"))
    if not tempo_gate and genre_all & {"tempur", "horor_aksi"}:
        warn_gate("tempo_gate",
            "project.tempo_gate belum menyala; tempo gerak aksi "
            "(dialog kilat: min 4 dampak/klip, segmen dialog "
            "sangat_cepat ber-impact, hold maks 1,5 dtk) tidak "
            "ditegakkan checker. "
            "Episode aksi baru wajib tempo_gate=true "
            "(skill tempo-gerak-aksi)")
    if tempo_gate:
        _tempo_modes = COMBAT_MODES | {"hook", "cliffhanger"}
        _speeds = {"lambat", "normal", "cepat", "sangat_cepat"}
        _static_cam = {"diam", "static", "locked", "locked_off",
                       "tripod_diam", "statis"}
        for clip in clips:
            cid = clip.get("clip_id", "?")
            mode = str(clip.get("mode") or "").strip().lower()
            tempo = clip.get("tempo")
            if tempo is None:
                if mode in _tempo_modes:
                    err(f"clip {cid}: tempo wajib saat tempo_gate=true "
                        "(segments bertimestamp: aksi, kecepatan, "
                        "kamera, skala, dampak/hold, pose awal-akhir)")
                continue
            if not isinstance(tempo, dict) or not isinstance(
                    tempo.get("segments"), list) or not tempo["segments"]:
                err(f"clip {cid}: tempo.segments wajib daftar segmen "
                    "non-kosong saat tempo_gate=true")
                continue
            duration = clip.get("duration_sec")
            duration = float(duration) if isinstance(
                duration, (int, float)) and not isinstance(
                duration, bool) else 10.0
            segments = [s for s in tempo["segments"]
                        if isinstance(s, dict)]
            if len(segments) != len(tempo["segments"]):
                err(f"clip {cid}: tempo.segments wajib objek semua")
            impacts = 0
            prev_end = None
            for i, seg in enumerate(segments, 1):
                where = f"clip {cid} tempo.segments[{i}]"
                start, end = seg.get("start_sec"), seg.get("end_sec")
                if not all(isinstance(v, (int, float)) and not
                           isinstance(v, bool) for v in (start, end)):
                    err(f"{where}: start_sec/end_sec wajib angka")
                    continue
                if start < 0 or end <= start or end > duration + 0.01:
                    err(f"{where}: rentang {start}-{end} di luar "
                        f"durasi klip 0-{duration:g}")
                if prev_end is None and start > 0.5:
                    err(f"{where}: tempo mulai {start:g} dtk, celah "
                        "awal klip tidak terjelaskan (maks 0,5 dtk)")
                if prev_end is not None and start - prev_end > 0.5:
                    err(f"{where}: celah tempo {prev_end:g}-{start:g} "
                        "dtk tidak terjelaskan (maks 0,5 dtk)")
                if prev_end is not None and start < prev_end - 0.01:
                    err(f"{where}: segmen tempo tumpang tindih "
                        f"({start:g} < {prev_end:g})")
                prev_end = max(prev_end or 0, end)
                if end - start > 3.5:
                    err(f"{where}: segmen {end - start:g} dtk tanpa "
                        "perubahan skala/angle (maks 3 dtk + toleransi "
                        "0,5; skill tempo-gerak-aksi)")
                if seg.get("hold"):
                    # DIALOG KILAT: hold tempur maks 1,5 dtk;
                    # keheningan cerita tertulis boleh s.d. 3 dtk.
                    hold_max = (3.0 if seg.get("silence_story_beat")
                                else 1.5)
                    if end - start > hold_max:
                        err(f"{where}: hold {end - start:g} dtk "
                            f"melebihi maks {hold_max:g} dtk "
                            "(dialog kilat; >1,5 dtk wajib "
                            "silence_story_beat tertulis)")
                if seg.get("impact"):
                    impacts += 1
                for field in ("action", "camera", "scale",
                              "pose_in", "pose_out"):
                    if _blank(seg.get(field)):
                        err(f"{where}: field wajib kosong: {field}")
                if seg.get("speed") not in _speeds:
                    err(f"{where}: speed wajib salah satu "
                        f"{sorted(_speeds)}, dapat {seg.get('speed')!r}")
                if mode in _tempo_modes and seg.get("altitude") \
                        not in ("tanah", "udara", "jatuh"):
                    err(f"{where}: altitude wajib tanah|udara|jatuh "
                        "di klip tempur tempo_gate (tempur udara "
                        f"v1.12.0), dapat {seg.get('altitude')!r}")
                if str(seg.get("camera") or "").strip().lower() \
                        in _static_cam:
                    err(f"{where}: kamera diam dilarang di klip aksi "
                        "tempo_gate (kamera selalu bergerak, sekecil "
                        "push/orbit pelan)")
            if segments and prev_end is not None \
                    and duration - prev_end > 0.5:
                err(f"clip {cid}: tempo berhenti {prev_end:g} dtk, "
                    f"sisa klip sampai {duration:g} dtk tidak "
                    "terjelaskan")
            # DIALOG KILAT v1.11.0 [DIGANTI: min 2 dampak/klip]:
            # klip aksi min 4 dampak per 10 dtk, diskalakan durasi.
            min_impacts = max(1, math.ceil(duration * 4 / 10))
            if mode in _tempo_modes and impacts < min_impacts:
                err(f"clip {cid}: dampak tempo {impacts} di bawah "
                    f"minimum {min_impacts} per klip {duration:g} dtk "
                    "(dialog kilat: min 4 dampak/10 dtk)")
            if mode in _tempo_modes:
                # 6-9 kontak terbaca per klip tempur (selaras
                # tempur-sinematik); kontak != pertukaran tuntas.
                contacts = [ct for beat in clip.get("beats", [])
                            if isinstance(beat, dict)
                            for ct in (beat.get("contact_at_sec")
                                       or [])]
                if not 6 <= len(contacts) <= 9:
                    err(f"clip {cid}: kontak tempo {len(contacts)} "
                        "di luar 6-9 kontak terbaca per klip "
                        "tempur (dialog kilat)")
                # TEMPUR UDARA v1.12.0: ruang vertikal wajib.
                aerial = [s for s in segments
                          if s.get("altitude") == "udara"]
                if len(aerial) < 2:
                    err(f"clip {cid}: segmen udara tempo "
                        f"{len(aerial)} di bawah minimum 2 per "
                        "klip tempur (tempur udara manusia super: "
                        "terbang/meluncur/benturan udara, bukan "
                        "muter-muter di tanah)")
                circling_ground = [
                    s for s in segments
                    if s.get("altitude") == "tanah"
                    and any(w in str(s.get("action", "")).lower()
                            for w in ("mengitari", "circling",
                                      "melingkar"))]
                if len(circling_ground) > 1:
                    err(f"clip {cid}: segmen mengitari tanah "
                        f"{len(circling_ground)} melebihi maks 1 "
                        "transisi singkat (tempur udara: pola "
                        "utama dialog adalah meluncur di udara)")
                # Segmen dialog: sangat_cepat + impact di segmen
                # yang sama, delivery cepat, kamera tidak pelan.
                # Instan kontak tetap di luar jendela baris +-0,2
                # dtk (kejelasan ucap); dampak segmen membingkai
                # baris sebelum/sesudahnya.
                for beat in clip.get("beats", []):
                    if not isinstance(beat, dict):
                        continue
                    for line in beat.get("dialogue", []) or []:
                        if not isinstance(line, dict):
                            continue
                        kind = str(line.get("kind")
                                   or "dialog").strip().lower()
                        if kind not in ("dialog", "bark"):
                            continue
                        ls, le = (line.get("start_sec"),
                                  line.get("end_sec"))
                        if not all(isinstance(v, (int, float))
                                   and not isinstance(v, bool)
                                   for v in (ls, le)):
                            continue
                        lwhere = (f"clip {cid} dialog "
                                  f"{line.get('line_id', '?')}")
                        overlap = [
                            s for s in segments
                            if isinstance(s.get("start_sec"),
                                          (int, float))
                            and isinstance(s.get("end_sec"),
                                           (int, float))
                            and s["start_sec"] < le
                            and s["end_sec"] > ls]
                        if not overlap:
                            err(f"{lwhere}: dialog kilat tanpa "
                                "segmen tempo tumpang tindih")
                            continue
                        if any(s.get("speed") != "sangat_cepat"
                               for s in overlap):
                            err(f"{lwhere}: segmen dialog tempo "
                                "wajib speed sangat_cepat "
                                "(dialog kilat; dialog tidak "
                                "menurunkan tempo)")
                        if not any(s.get("impact")
                                   for s in overlap):
                            err(f"{lwhere}: segmen dialog tempo "
                                "tanpa impact (dialog kilat: "
                                "dialog menumpang pertukaran, "
                                "bukan menggantikannya)")
                        if not any(s.get("altitude") in
                                   ("udara", "jatuh")
                                   for s in overlap):
                            err(f"{lwhere}: segmen dialog tempo "
                                "tanpa gerak udara/jatuh (tempur "
                                "udara: dialog kilat wajib "
                                "terbang/meluncur, bukan mengitari "
                                "di tanah)")
                        if kind == "dialog" and str(
                                line.get("delivery", "")
                                ).strip().lower() != "cepat":
                            err(f"{lwhere}: delivery dialog tempo "
                                "wajib cepat (dialog kilat), "
                                f"dapat {line.get('delivery')!r}")
                        cam_text = " ".join(
                            [str(line.get("camera_motion", ""))]
                            + [str(s.get("camera", ""))
                               for s in overlap]).lower()
                        if "pelan" in cam_text or "slow" in cam_text:
                            err(f"{lwhere}: kamera dialog tempo "
                                "tidak boleh pelan (dialog kilat: "
                                "orbit/tracking cepat selama "
                                "dialog)")


    # VFX REALISM + DIALOG-TEMPUR SIMULTAN (v1.17.0, vonis
    # pemilik 2026-12-20 20:42-20:44: pilot komedi-laga dan
    # anime-laga efek tempelan game/kartun tidak realistis;
    # dialog jangan menghentikan aksi tempur). Menyala lewat
    # project.vfx_realism_gate, atau episode baru fotorealistik
    # genre tempur. Klip tempur wajib vfx_realism live_action
    # lengkap + aksi kontinu selama dialog: beat berdialog
    # wajib action_continues=true, kontak membingkai baris
    # (di luar jendela +-0,2 dtk), min 4 kontak/dampak per
    # klip 10 dtk berdialog. Beat diam untuk bicara = error.
    _rmode, _rexplicit, _rinvalid = realism_mode_of(manifest)
    vfx_gate = bool(project.get("vfx_realism_gate")) or (
        episode_baru and _rmode == "fotorealistik"
        and bool(genre_all & COMBAT_VFX_GENRES))
    if vfx_gate:
        for clip in clips:
            cid = clip.get("clip_id", "?")
            mode = str(clip.get("mode") or "").strip().lower()
            if mode not in COMBAT_MODES:
                continue
            vfx = clip.get("vfx_realism")
            if not isinstance(vfx, dict):
                err(f"clip {cid}: vfx_realism wajib objek saat "
                    "vfx_realism_gate (efek tempur live-action, "
                    "bukan tempelan game/kartun)")
                vfx = {}
            if str(vfx.get("mode") or "").strip().lower() \
                    != "live_action":
                err(f"clip {cid}: vfx_realism.mode wajib "
                    f"live_action, dapat {vfx.get('mode')!r}")
            for _f in VFX_REALISM_FIELDS:
                if vfx.get(_f) is not True:
                    err(f"clip {cid}: vfx_realism.{_f} wajib "
                        "true (interaksi fisik efek: cahaya "
                        "memantul kulit/pakaian/tanah, debu/"
                        "kerikil/angin, getaran kamera, motion "
                        "blur, efek tidak bersih sempurna, "
                        "keyframe dokumenter bukan wow bersih)")
            if clip.get("combat_dialogue_continuous") is not True:
                err(f"clip {cid}: combat_dialogue_continuous "
                    "wajib true (dialog sambil bertarung, "
                    "aksi tidak berhenti untuk bicara)")
            _contacts = [ct for beat in clip.get("beats", [])
                         if isinstance(beat, dict)
                         for ct in (beat.get("contact_at_sec")
                                    or [])]
            _has_dialogue = any(
                isinstance(beat, dict) and beat.get("dialogue")
                for beat in clip.get("beats", []))
            if _has_dialogue and len(_contacts) < 4:
                err(f"clip {cid}: kontak {len(_contacts)} di "
                    "bawah 4 per klip tempur berdialog "
                    "(dialog menumpang tempo tempur, bukan "
                    "menggantikan pertukaran)")
            for beat in clip.get("beats", []):
                if not isinstance(beat, dict):
                    continue
                if beat.get("dialogue") and beat.get(
                        "action_continues") is not True:
                    err(f"clip {cid} beat {beat.get('id','?')}: "
                        "action_continues wajib true pada beat "
                        "berdialog (tokoh diam bicara = dialog "
                        "menghentikan tempur, dilarang)")
                for line in beat.get("dialogue", []) or []:
                    if not isinstance(line, dict):
                        continue
                    ls, le = (line.get("start_sec"),
                              line.get("end_sec"))
                    if not all(isinstance(v, (int, float))
                               and not isinstance(v, bool)
                               for v in (ls, le)):
                        continue
                    for ct in _contacts:
                        if ls - CONTACT_GUARD_SEC <= ct \
                                <= le + CONTACT_GUARD_SEC:
                            err(f"clip {cid} dialog "
                                f"{line.get('line_id','?')}: "
                                f"kontak {ct:g} menimpa jendela "
                                "dialog +-0,2 dtk (kontak "
                                "membingkai baris, kata kunci "
                                "tidak tertimpa)")

    for c in clips:
        text = (c.get("prompt_text") or "").lower()
        for slop in ("8k", "masterpiece", "ultra realistic",
                     "ultra-realistic"):
            if slop in text:
                warnings.append(f"anti-slop {c.get('id')}: '{slop}' kata "
                                "sifat kosong; pakai parameter optik nyata")
    return errors, warnings


def normalize_tokens(text):
    return re.findall(r"[a-z0-9]+", text.lower())


def manifest_dialogue(manifest, clip_id=None):
    """Daftar baris dialog terkunci urut klip/beat: (clip, line dict)."""
    out = []
    for clip in manifest.get("clips", []):
        if clip_id and clip.get("clip_id") != clip_id:
            continue
        for beat in clip.get("beats", []):
            for line in beat.get("dialogue", []):
                out.append((clip.get("clip_id"), line))
    return out


if __name__ == "__main__":
    raise SystemExit("manifest_lib adalah pustaka; pakai check_prompts.py / "
                     "compile_prompts.py")
