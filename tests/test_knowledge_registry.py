"""Offline regression tests for evidence promotion."""
import copy
import importlib.util
import json
from pathlib import Path
import unittest

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location("check_knowledge",ROOT/"scripts"/"check_knowledge.py")
module=importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

class EvidenceGate(unittest.TestCase):
    def setUp(self):
        self.data=json.loads((ROOT/"docs"/"knowledge-registry.json").read_text(encoding="utf-8"))
    def test_live_registry(self):
        self.assertEqual(module.validate(self.data),[])
    def test_no_untested_promotion(self):
        entry=next(e for e in self.data["entries"] if e["status"]=="observed")
        entry["status"]="verified"
        entry["eligible_scope"]="full production"
        self.assertTrue(module.validate(self.data))
    def test_failed_result_not_verified(self):
        entry=next(e for e in self.data["entries"] if e["status"]=="verified")
        entry["test"]["result"]="fail"
        self.assertTrue(module.validate(self.data))
    def test_unverified_not_eligible(self):
        entry=copy.deepcopy(self.data["entries"][0])
        entry["id"]="unverified-fixture"
        entry["status"]="discovered"
        entry["test"]=None
        self.data["entries"].append(entry)
        entry["eligible_scope"]="test"
        self.assertTrue(module.validate(self.data))
    def test_duplicate_ids(self):
        self.data["entries"].append(copy.deepcopy(self.data["entries"][0]))
        self.assertTrue(module.validate(self.data))
