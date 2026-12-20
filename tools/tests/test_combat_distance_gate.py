"""Uji gerbang jarak tempur J0-J4 (2026-12-20)."""
import copy
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from manifest_lib import check_manifest  # noqa: E402

BASE = json.loads((Path(__file__).resolve().parents[2]
                   / "examples/contoh-manifest-tempur.json")
                  .read_text())


def errors_of(manifest):
    errors, _ = check_manifest(manifest)
    return [e for e in errors if "combat_distance" in e
            or "jarak" in e]


def test_manifest_contoh_lolos_jarak_tempur():
    assert errors_of(copy.deepcopy(BASE)) == []


def test_jarak_rapat_tanpa_penanda_gagal():
    m = copy.deepcopy(BASE)
    m["clips"][0]["combat_distance"] = {
        "in": "J1", "out": "J1", "tension_marker": "santai"}
    assert errors_of(m)


def test_perubahan_jarak_tanpa_sebab_gagal():
    m = copy.deepcopy(BASE)
    m["clips"][0]["combat_distance"] = {
        "in": "J3", "out": "J1", "tension_marker": "kontak"}
    assert errors_of(m)


def test_field_hilang_saat_gate_menyala_gagal():
    m = copy.deepcopy(BASE)
    del m["clips"][0]["combat_distance"]
    assert errors_of(m)
