import copy
import importlib.util
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("next_stage", ROOT/"scripts"/"next_stage.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

class TestNextStage(unittest.TestCase):
    def setUp(self):
        self.m = json.loads((ROOT/"examples"/"a-day-with-rosa"/"manifest.json").read_text(encoding="utf-8"))

    def test_sample(self):
        r=module.inspect(self.m)
        self.assertTrue(r["ok"], r["errors"])
        self.assertEqual((r["seconds"],r["clip_count"],r["next_stage"]),(60,6,"profile"))
        self.assertEqual(r["accepted_clips"],0)

    def test_duration_errors(self):
        self.m["clips"][0]["seconds"]=11
        r=module.inspect(self.m)
        self.assertFalse(r["ok"])
        self.assertTrue(any("duration" in e for e in r["errors"]))

    def test_continuous_boundary(self):
        self.m["clips"][3]["start"]="Left hand holds phone."
        self.assertTrue(any("boundary state mismatch" in e for e in module.inspect(self.m)["errors"]))

    def test_no_unauthorized_completion(self):
        self.m["stages"]["clips"]={"status":"approved","evidence":"claimed"}
        self.assertTrue(any("approved before" in e for e in module.inspect(self.m)["errors"]))

    def test_unknown_reference(self):
        self.m["clips"][0]["references"].append("@NotCreated")
        self.assertTrue(any("unknown reference" in e for e in module.inspect(self.m)["errors"]))

    def test_persian_unchanged(self):
        self.m["clips"][0]["dialogue"][0]["text"]="پایان؟ هنوز نرفته‌م…"
        prior=copy.deepcopy(self.m)
        module.inspect(self.m)
        self.assertEqual(prior,self.m)

if __name__ == "__main__": unittest.main()
