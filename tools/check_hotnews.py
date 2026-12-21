#!/usr/bin/env python3
"""Checker brief HOTNEWS: gerbang mesin sebelum berita viral masuk film.

Pakai:
  python3 tools/check_hotnews.py BRIEF.json [--stage brief|preflight|posting]
                                        [--now 2026-12-21T10:00:00+07:00]
                                        [--json]

Brief adalah objek JSON, boleh dibungkus kunci ``news_attention``.
Vonis: HOTNEWS_LOLOS, HOTNEWS_LOLOS_DENGAN_PERINGATAN, atau
HOTNEWS_GAGAL. Keluar 0 bila lolos (peringatan tetap 0), 1 bila gagal.

Checker ini menegakkan bentuk dan gerbang yang dapat dihitung:
ledger klaim berstatus dan bersumber, bantahan material, skor,
kedaluwarsa, mode jarak, peta alegori, red team, dan rencana
koreksi. Ia tidak membuktikan klaim benar; kebenaran tetap dinilai
manusia dari sumber primer.
"""
import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

STATUSES = {"terbukti", "resmi_dugaan", "bantahan", "dilaporkan",
            "belum_terverifikasi", "hoaks_terbantah"}
MODES = {"jurnalistik", "alegori_folklor", "satire_jelas",
         "opini_influencer"}
STAGES = {"brief", "preflight", "posting"}
LIFECYCLE = {"intake", "ledger_locked", "scored", "red_teamed",
             "preflight", "published", "monitoring", "corrected",
             "closed", "killed"}
TRIAGE_WINDOW_HOURS = {"kilat": 6, "berkembang": 24, "musiman": 168,
                       "evergreen": 720}
EVIDENCE_TIERS = {"S0", "S1", "S2", "S3", "S4"}
GUILT_PHRASES = ("pasti bersalah", "terbukti bersalah",
                 "pasti berbohong", "sudah pasti pelakunya")
REQUIRED_TEXT = ["issue", "checked_at", "berlaku_sampai", "mode",
                 "friction_question", "promise", "hook_0_3",
                 "curiosity_gap", "reward_payoff", "comment_trigger",
                 "distribution_pack", "correction_plan"]
SCORE_GROUPS = ["momentum", "bukti", "adaptasi", "risiko"]
FORBIDDEN_FLAGS = ["uses_real_likeness", "uses_real_voice",
                   "contains_private_data", "reenacts_death_or_suicide"]


def parse_time(value):
    """Parse ISO-8601; tanggal saja dianggap tengah malam UTC."""
    if not isinstance(value, str) or not value.strip():
        return None
    text = value.strip().replace("Z", "+00:00")
    try:
        parsed = datetime.fromisoformat(text)
    except ValueError:
        return None
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)
    return parsed


def assets_present(brief):
    assets = brief.get("visual_evidence")
    return isinstance(assets, list) and bool(assets)


def is_text(value):
    return isinstance(value, str) and bool(value.strip())


def check_brief(brief, stage="brief", now=None):
    """Kembalikan (errors, warnings) untuk satu brief HOTNEWS."""
    errors, warnings = [], []
    if stage not in STAGES:
        return [f"stage tidak dikenal: {stage}"], warnings
    if not isinstance(brief, dict):
        return ["brief harus objek JSON"], warnings
    if isinstance(brief.get("news_attention"), dict):
        brief = brief["news_attention"]

    for field in REQUIRED_TEXT:
        if not is_text(brief.get(field)):
            errors.append(f"field wajib kosong: {field}")

    mode = brief.get("mode")
    if is_text(mode) and mode not in MODES:
        errors.append(f"mode tidak dikenal: {mode}")

    checked_at = parse_time(brief.get("checked_at"))
    berlaku_sampai = parse_time(brief.get("berlaku_sampai"))
    if is_text(brief.get("checked_at")) and checked_at is None:
        errors.append("checked_at bukan tanggal-jam ISO-8601 yang sah")
    if is_text(brief.get("berlaku_sampai")) and berlaku_sampai is None:
        errors.append("berlaku_sampai bukan tanggal-jam ISO-8601 yang sah")
    if checked_at and berlaku_sampai and berlaku_sampai <= checked_at:
        errors.append("berlaku_sampai harus sesudah checked_at")
    moment = now or datetime.now(timezone.utc)
    if berlaku_sampai and moment > berlaku_sampai:
        errors.append("brief kedaluwarsa: nilai ulang ledger sebelum lanjut")

    claims = brief.get("claims")
    if not isinstance(claims, list) or not claims:
        errors.append("claims wajib daftar tidak kosong")
        claims = []
    sources = set()
    has_denial = False
    has_core = False
    for index, claim in enumerate(claims, start=1):
        label = f"claims[{index}]"
        if not isinstance(claim, dict):
            errors.append(f"{label} harus objek")
            continue
        for field in ("claim", "status", "source", "source_at",
                      "changes_if"):
            if not is_text(claim.get(field)):
                errors.append(f"{label}.{field} wajib tidak kosong")
        status = claim.get("status")
        if is_text(status) and status not in STATUSES:
            errors.append(f"{label}.status tidak dikenal: {status}")
        if is_text(claim.get("source_at")) and \
                parse_time(claim.get("source_at")) is None:
            errors.append(f"{label}.source_at bukan ISO-8601 yang sah")
        if is_text(claim.get("source")):
            sources.add(claim["source"].strip().lower())
        if status == "bantahan":
            has_denial = True
        if claim.get("core_claim") is True:
            has_core = True
            if status in ("belum_terverifikasi", "hoaks_terbantah"):
                errors.append(
                    f"{label}: klaim inti tidak boleh berstatus {status}")
            if status == "dilaporkan":
                warnings.append(
                    f"{label}: klaim inti baru dilaporkan, bukan fondasi vonis")
        tier = claim.get("evidence_tier")
        if tier not in EVIDENCE_TIERS:
            errors.append(f"{label}.evidence_tier wajib S0-S4")
        if not is_text(claim.get("claim_id")):
            errors.append(f"{label}.claim_id wajib tidak kosong")
        if not is_text(claim.get("independent_source_group")):
            errors.append(f"{label}.independent_source_group wajib")
        if status == "terbukti" and tier != "S4":
            errors.append(f"{label}: status terbukti wajib evidence_tier S4")
        if status in ("resmi_dugaan", "bantahan") and \
                tier not in ("S3", "S4"):
            errors.append(f"{label}: status {status} wajib S3 atau S4")
        if claim.get("core_claim") is True and tier in ("S0", "S1"):
            errors.append(f"{label}: klaim inti tidak boleh S0/S1")
    if claims and not has_core:
        errors.append("minimal satu klaim wajib ditandai core_claim=true")
    if claims and len(sources) < 2:
        warnings.append("ledger hanya memakai satu nama sumber; "
                        "periksa independensi sumber")
    if not has_denial and not is_text(brief.get("denial_checked")):
        errors.append("bantahan material belum tercatat: tambah klaim "
                      "status bantahan atau field denial_checked")

    scores = brief.get("scores")
    if not isinstance(scores, dict):
        errors.append("scores wajib objek momentum/bukti/adaptasi/risiko")
        scores = {}
    for group in SCORE_GROUPS:
        value = scores.get(group)
        if not isinstance(value, int) or isinstance(value, bool) \
                or not 1 <= value <= 5:
            errors.append(f"scores.{group} wajib bilangan bulat 1-5")
    risk = scores.get("risiko")
    if isinstance(risk, int) and not isinstance(risk, bool):
        if risk >= 5:
            errors.append("scores.risiko=5 merah: tunda, ganti sudut, atau batal")
        elif risk == 4 and not is_text(brief.get("risk_mitigation")):
            errors.append("scores.risiko=4 wajib field risk_mitigation")
        elif risk == 4:
            warnings.append("risiko kuning: mitigasi wajib dibaca ulang "
                            "sebelum generate dan posting")
    if scores.get("momentum") == 5 and scores.get("bukti") in (1, 2):
        warnings.append("momentum maksimum dengan bukti lemah: "
                        "rawan mempercepat rumor")

    if mode == "alegori_folklor":
        allegory = brief.get("allegory_map")
        if not isinstance(allegory, list) or not allegory:
            errors.append("mode alegori_folklor wajib allegory_map tidak kosong")
        else:
            for index, row in enumerate(allegory, start=1):
                if not isinstance(row, dict):
                    errors.append(f"allegory_map[{index}] harus objek")
                    continue
                for field in ("mechanism", "fiction", "distance"):
                    if not is_text(row.get(field)):
                        errors.append(
                            f"allegory_map[{index}].{field} wajib tidak kosong")

    if mode == "opini_influencer":
        for field in ("creator_persona", "opinion_statement",
                      "disclosure"):
            if not is_text(brief.get(field)):
                errors.append(f"mode opini_influencer wajib {field}")
        questions = brief.get("critical_questions")
        if not isinstance(questions, list) or not questions or \
                not all(is_text(q) for q in questions):
            errors.append("mode opini_influencer wajib critical_questions "
                          "daftar teks tidak kosong")
        elif len(questions) > 3:
            warnings.append("critical_questions lebih dari tiga: "
                            "opini kehilangan fokus")
        if brief.get("opinion_labeled") is not True:
            errors.append("mode opini_influencer wajib opinion_labeled=true")
        if not is_text(brief.get("changes_mind_if")):
            warnings.append("opini tanpa changes_mind_if: sikap terlihat "
                            "tidak dapat diuji bukti")
    for flag in FORBIDDEN_FLAGS:
        if brief.get(flag) is True:
            errors.append(f"{flag}=true dilarang untuk film HOTNEWS")
        elif flag not in brief:
            warnings.append(f"flag keamanan belum dinyatakan: {flag}")



    # --- pengetatan v1.24 ---
    for field in ("brief_id", "lifecycle_state", "triage_class"):
        if not is_text(brief.get(field)):
            errors.append(f"field wajib kosong: {field}")
    state = brief.get("lifecycle_state")
    if is_text(state) and state not in LIFECYCLE:
        errors.append(f"lifecycle_state tidak dikenal: {state}")
    if state == "killed":
        errors.append("brief killed: kill switch aktif, produksi berhenti")
    if stage == "posting" and state in ("intake", "ledger_locked",
                                        "scored", "red_teamed"):
        errors.append("stage posting wajib lifecycle_state minimal preflight")
    if not isinstance(brief.get("brief_version"), int) or \
            isinstance(brief.get("brief_version"), bool) or \
            brief.get("brief_version", 0) < 1:
        errors.append("brief_version wajib bilangan bulat minimal 1")
    triage = brief.get("triage_class")
    if triage == "berbahaya":
        errors.append("triage berbahaya: berhenti sampai fakta dan "
                      "risiko turun")
    elif is_text(triage) and triage not in TRIAGE_WINDOW_HOURS:
        errors.append(f"triage_class tidak dikenal: {triage}")
    elif checked_at and berlaku_sampai and triage in TRIAGE_WINDOW_HOURS:
        window = (berlaku_sampai - checked_at).total_seconds() / 3600
        if window > TRIAGE_WINDOW_HOURS[triage]:
            errors.append(
                f"jendela brief {window:.0f} jam melebihi triase "
                f"{triage} maks {TRIAGE_WINDOW_HOURS[triage]} jam")
    reasons = brief.get("score_reasons")
    if not isinstance(reasons, dict):
        errors.append("score_reasons wajib objek alasan tiap skor")
    else:
        for group in SCORE_GROUPS:
            if not is_text(reasons.get(group)):
                errors.append(f"score_reasons.{group} wajib tidak kosong")
    bukti = scores.get("bukti")
    if isinstance(bukti, int) and bukti <= 2 and \
            mode in ("jurnalistik", "opini_influencer"):
        errors.append("bukti <=2 hanya boleh alegori pertanyaan, "
                      "bukan mode yang menyebut pihak nyata")
    adaptasi = scores.get("adaptasi")
    if isinstance(adaptasi, int) and adaptasi < 3:
        warnings.append("adaptasi di bawah 3: simpan atau ganti sudut")
    roles = brief.get("roles")
    if not isinstance(roles, dict):
        errors.append("roles wajib objek verifier/red_team/owner_approval")
    else:
        for field in ("verifier", "red_team", "owner_approval"):
            if not is_text(roles.get(field)):
                errors.append(f"roles.{field} wajib tidak kosong")
        if isinstance(risk, int) and risk >= 4 and \
                is_text(roles.get("verifier")) and \
                roles.get("verifier") == roles.get("red_team"):
            errors.append("risiko kuning: verifier dan red team wajib "
                          "berbeda")
    triggers = brief.get("kill_switch_triggers")
    if not isinstance(triggers, list) or not triggers or \
            not all(is_text(x) for x in triggers):
        errors.append("kill_switch_triggers wajib daftar teks tidak kosong")
    has_proven = any(isinstance(c, dict) and c.get("status") == "terbukti"
                     and c.get("evidence_tier") == "S4" for c in claims)
    for field in ("opinion_statement", "caption", "thumbnail_text",
                  "promise", "hook_0_3"):
        value = brief.get(field)
        if is_text(value) and not has_proven and \
                any(phrase in value.lower() for phrase in GUILT_PHRASES):
            errors.append(f"{field} memuat bahasa vonis tanpa klaim "
                          "terbukti S4")
    if mode == "alegori_folklor":
        checklist = brief.get("allegory_distance_checklist")
        required = ("names_changed", "original_face_voice",
                    "place_changed", "fiction_motive_not_real_motive",
                    "ending_answers_theme")
        if not isinstance(checklist, dict):
            errors.append("mode alegori wajib allegory_distance_checklist")
        else:
            for field in required:
                if checklist.get(field) is not True:
                    errors.append(f"allegory_distance_checklist.{field} "
                                  "wajib true")


    # --- audit konsistensi v1.29 ---
    seen_claim_ids = [c.get("claim_id") for c in claims
                      if isinstance(c, dict) and c.get("claim_id")]
    if len(seen_claim_ids) != len(set(seen_claim_ids)):
        errors.append("claim_id duplikat di ledger")
    for index, claim in enumerate(claims, start=1):
        if not isinstance(claim, dict):
            continue
        if claim.get("core_claim") is True:
            url = claim.get("source_url")
            if not is_text(url) or not url.startswith(
                    ("https://", "http://")):
                errors.append(f"claims[{index}]: klaim inti wajib "
                              "source_url http(s) yang dapat diaudit")
        source_at = parse_time(claim.get("source_at"))
        if source_at and checked_at and source_at > checked_at:
            errors.append(f"claims[{index}]: source_at sesudah "
                          "checked_at, urutan waktu mustahil")
    bukti_score = scores.get("bukti")
    strong_groups = {c.get("independent_source_group") for c in claims
                     if isinstance(c, dict)
                     and c.get("evidence_tier") in ("S3", "S4")
                     and c.get("independent_source_group")}
    has_s4 = any(isinstance(c, dict)
                 and c.get("evidence_tier") == "S4" for c in claims)
    if isinstance(bukti_score, int) and bukti_score >= 4 and \
            not has_s4 and len(strong_groups) < 2:
        errors.append("skor bukti >=4 wajib klaim S4 atau dua grup "
                      "independen S3/S4")
    if bukti_score == 5 and not has_proven:
        errors.append("skor bukti 5 wajib klaim terbukti S4")
    assets_list = brief.get("visual_evidence") or []
    if isinstance(assets_list, list):
        seen_asset_ids = [a.get("asset_id") for a in assets_list
                          if isinstance(a, dict) and a.get("asset_id")]
        if len(seen_asset_ids) != len(set(seen_asset_ids)):
            errors.append("asset_id duplikat di visual_evidence")
        for index, asset in enumerate(assets_list, start=1):
            if not isinstance(asset, dict):
                continue
            captured = parse_time(asset.get("captured_at"))
            first_seen = parse_time(asset.get("first_seen_at"))
            if captured and first_seen and captured > first_seen:
                errors.append(f"visual_evidence[{index}]: captured_at "
                              "sesudah first_seen_at")
            digest = asset.get("sha256")
            if asset.get("used_in_film_as") == "bukti" and \
                    not (is_text(digest)
                         and re.fullmatch(r"[0-9a-f]{64}", digest)):
                errors.append(f"visual_evidence[{index}]: sha256 aset "
                              "bukti wajib 64 heksadesimal")


    # --- registri hak dan antrean hukum v1.30 ---
    for index, asset in enumerate(assets_list, start=1) \
            if isinstance(assets_list, list) else []:
        if not isinstance(asset, dict):
            continue
        if asset.get("used_in_film_as") in ("bukti", "konteks"):
            if asset.get("rights_status") in ("berlisensi",
                                              "izin_pemilik"):
                for field in ("license_name", "rights_territory",
                              "rights_expires_at"):
                    if not is_text(asset.get(field)):
                        errors.append(
                            f"visual_evidence[{index}].{field} wajib "
                            "pada registri hak")
                expires = parse_time(asset.get("rights_expires_at"))
                if expires and moment > expires:
                    errors.append(
                        f"visual_evidence[{index}]: izin hak "
                        "kedaluwarsa, aset turun dari sisipan")
    if isinstance(risk, int) and risk >= 4 and \
            brief.get("names_real_parties") is True and \
            stage in ("preflight", "posting"):
        legal = brief.get("legal_review")
        if not isinstance(legal, dict) or \
                legal.get("status") != "approved" or \
                not is_text(legal.get("reviewer")):
            errors.append("risiko kuning menyebut pihak nyata wajib "
                          "legal_review approved berpeninjau")

    lead = brief.get("lead_magnet")
    if isinstance(lead, dict) and lead.get("enabled") is True:
        for field in ("offer", "audience_segment", "cta",
                      "capture_channel", "consent_basis",
                      "nurture_plan", "next_offer", "metric"):
            if not is_text(lead.get(field)):
                errors.append(f"lead_magnet.{field} wajib tidak kosong")
        if scores.get("risiko") == 5:
            errors.append("lead magnet dilarang pada risiko merah")
        if lead.get("asset_ready") is not True:
            errors.append("lead_magnet.asset_ready wajib true sebelum CTA")
        if lead.get("cta_count") != 1:
            errors.append("lead_magnet.cta_count wajib tepat 1")
        if not is_text(lead.get("data_collected")):
            errors.append("lead_magnet.data_collected wajib disebut "
                          "dan diminimalkan")
    elif lead is not None and not isinstance(lead, dict):
        errors.append("lead_magnet harus objek")


    assets = brief.get("visual_evidence")
    if assets is not None:
        if not isinstance(assets, list):
            errors.append("visual_evidence harus daftar")
            assets = []
        claim_ids = {c.get("claim_id") for c in claims
                     if isinstance(c, dict)}
        for index, asset in enumerate(assets, start=1):
            label = f"visual_evidence[{index}]"
            if not isinstance(asset, dict):
                errors.append(f"{label} harus objek")
                continue
            for field in ("asset_id", "type", "source", "provenance",
                          "verification_status", "rights_status",
                          "privacy_redaction", "used_in_film_as"):
                if not is_text(asset.get(field)):
                    errors.append(f"{label}.{field} wajib tidak kosong")
            linked = asset.get("claim_ids")
            if not isinstance(linked, list) or not linked:
                errors.append(f"{label}.claim_ids wajib daftar tidak kosong")
            elif claim_ids and not set(linked) <= claim_ids:
                errors.append(f"{label}.claim_ids merujuk klaim tak dikenal")
            status = asset.get("verification_status")
            if status not in ("terverifikasi", "sebagian",
                              "belum_terverifikasi", "terbantah"):
                errors.append(f"{label}.verification_status tidak dikenal")
            used = asset.get("used_in_film_as")
            if used == "bukti" and status != "terverifikasi":
                errors.append(f"{label}: hanya aset terverifikasi yang "
                              "boleh tampil sebagai bukti")
            if used in ("bukti", "konteks") and \
                    asset.get("rights_status") == "belum_jelas":
                errors.append(f"{label}: hak belum jelas tidak boleh "
                              "disisipkan sebagai gambar asli")
            if asset.get("type") == "rekreasi_ai" and \
                    used != "rekreasi_berlabel":
                errors.append(f"{label}: rekreasi AI wajib "
                              "used_in_film_as=rekreasi_berlabel")
            if used == "bukti" and not is_text(asset.get("sha256")):
                errors.append(f"{label}: aset bukti wajib sha256 arsip asli")


    if brief.get("format") == "live":
        if mode != "opini_influencer":
            errors.append("format live hanya untuk mode opini_influencer")
        live = brief.get("live_session")
        if not isinstance(live, dict):
            errors.append("format live wajib live_session")
        else:
            for field in ("host", "moderator", "fact_keeper",
                          "screen_layout", "reveal_sequence",
                          "comment_moderation", "kill_switch",
                          "correction_on_air", "clip_plan"):
                if not is_text(live.get(field)):
                    errors.append(f"live_session.{field} wajib tidak kosong")
            delay = live.get("delay_seconds")
            if not isinstance(delay, (int, float)) or \
                    isinstance(delay, bool) or delay < 30:
                errors.append("live_session.delay_seconds wajib minimal 30")
            if isinstance(risk, int) and risk >= 4 and \
                    live.get("host") == live.get("fact_keeper"):
                errors.append("live risiko kuning: host dan penjaga fakta "
                              "wajib berbeda")
        if not assets_present(brief):
            warnings.append("live tanpa visual_evidence: papan puzzle kosong")


    docu = brief.get("docuvlog_pattern")
    if docu is not None:
        if not isinstance(docu, dict):
            errors.append("docuvlog_pattern harus objek")
        else:
            if not is_text(docu.get("refrain")):
                errors.append("docuvlog_pattern.refrain wajib tidak kosong")
            for field in ("concept_first", "escalating_examples",
                          "anecdote_labeled", "disclaimer_upfront",
                          "sources_on_screen", "chapters",
                          "selectable_captions"):
                if docu.get(field) is not True:
                    errors.append(f"docuvlog_pattern.{field} wajib true")

    red_team = brief.get("red_team")
    if not isinstance(red_team, dict):
        errors.append("red_team wajib objek {verdict, notes}")
    else:
        if red_team.get("verdict") not in ("pass", "fail"):
            errors.append("red_team.verdict wajib pass atau fail")
        elif red_team.get("verdict") == "fail":
            errors.append("red_team.verdict=fail: gerbang berhenti")
        if not is_text(red_team.get("notes")):
            errors.append("red_team.notes wajib tidak kosong")

    if stage in ("preflight", "posting"):
        if not is_text(brief.get("caption")):
            errors.append(f"stage {stage} wajib caption yang ikut ledger")
        if not is_text(brief.get("thumbnail_text")):
            errors.append(f"stage {stage} wajib thumbnail_text yang ikut ledger")
        if mode == "opini_influencer":
            if brief.get("opinion_labeled") is not True:
                errors.append(f"stage {stage} wajib opinion_labeled=true")
            if brief.get("uses_ai_presenter") is True and \
                    brief.get("synthetic_label") is not True:
                errors.append(f"stage {stage}: presenter AI wajib "
                              "synthetic_label=true")
        elif brief.get("fiction_and_synthetic_label") is not True:
            errors.append(f"stage {stage} wajib fiction_and_synthetic_label=true")
    if stage == "posting":
        if not is_text(brief.get("monitoring_plan")):
            errors.append("stage posting wajib monitoring_plan")
        if not is_text(brief.get("monitoring_owner")):
            errors.append("stage posting wajib monitoring_owner")
        sla = brief.get("correction_sla_hours")
        if not isinstance(sla, (int, float)) or \
                isinstance(sla, bool) or not 0 < sla <= 24:
            errors.append("correction_sla_hours wajib 0-24 jam")

    return errors, warnings


def verdict(errors, warnings):
    if errors:
        return "HOTNEWS_GAGAL"
    if warnings:
        return "HOTNEWS_LOLOS_DENGAN_PERINGATAN"
    return "HOTNEWS_LOLOS"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("brief", help="file brief JSON")
    parser.add_argument("--stage", default="brief", choices=sorted(STAGES))
    parser.add_argument("--now", help="waktu penilaian ISO-8601")
    parser.add_argument("--json", action="store_true", help="keluaran JSON")
    args = parser.parse_args(argv)

    now = parse_time(args.now) if args.now else None
    if args.now and now is None:
        print("GAGAL: --now bukan tanggal-jam ISO-8601 yang sah",
              file=sys.stderr)
        return 1
    try:
        brief = json.loads(Path(args.brief).read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        print(f"GAGAL: brief tidak terbaca: {exc}", file=sys.stderr)
        return 1

    errors, warnings = check_brief(brief, stage=args.stage, now=now)
    result = verdict(errors, warnings)
    if args.json:
        print(json.dumps({"verdict": result, "stage": args.stage,
                          "errors": errors, "warnings": warnings},
                         ensure_ascii=False, indent=2))
    else:
        for warning in warnings:
            print("PERINGATAN:", warning)
        for error in errors:
            print("ERROR:", error)
        print(f"{result}: stage={args.stage}, "
              f"{len(errors)} error, {len(warnings)} peringatan.")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
