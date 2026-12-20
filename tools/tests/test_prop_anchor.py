import copy, json, unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from manifest_lib import check_manifest

ROOT = Path(__file__).resolve().parents[2]

class PropAnchorGate(unittest.TestCase):
    def base(self):
        return json.loads((ROOT/"examples/contoh-manifest-ensemble.json").read_text(encoding="utf-8"))
    def test_example_passes(self):
        errors, _ = check_manifest(self.base())
        self.assertEqual([e for e in errors if "prop_anchors" in e or "contact_sheet" in e], [])
    def test_missing_anchor_rejected(self):
        m = self.base(); m["clips"][0]["qc_plan"].pop("prop_anchors", None)
        errors, _ = check_manifest(m)
        self.assertTrue(any("prop_anchors" in e for e in errors))
    def test_bad_contact_sheet_rejected(self):
        m = self.base(); m["clips"][0]["qc_plan"]["contact_sheet_sec"] = [0,5,10]
        errors, _ = check_manifest(m)
        self.assertTrue(any("contact_sheet_sec" in e for e in errors))
if __name__ == "__main__":
    unittest.main()
