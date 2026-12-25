"""Offline integrity checks for studio modules and sample handoff; no provider calls."""
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT / "examples" / "a-day-with-rosa"
MODULES = ("ovd", "ovd-deep-director", "ovd-studio", "ovd-character-lab",
           "ovd-design-lab", "ovd-story-lab", "flow-orchestrator", "flow-production",
           "ovd-production-log", "flow-tools", "ovd-voice-lab")

class RepositoryIntegrity(unittest.TestCase):
    def test_skill_entrypoints(self):
        for name in MODULES:
            source = (ROOT / name / "SKILL.md").read_text(encoding="utf-8")
            self.assertTrue(source.startswith("---\n"), name)
            self.assertRegex(source, rf"(?m)^name: {re.escape(name)}\s*$")
            self.assertRegex(source, r"(?m)^description: .+")
        for path in ("ovd-character-lab/references/character-tree.md",
                     "ovd-character-lab/references/review-and-sheets.md",
                     "ovd-design-lab/references/craft-map.md",
                     "ovd-story-lab/references/story-tree.md",
                     "ovd-voice-lab/references/voice-tree.md", "ovd-voice-lab/references/handoff-and-review.md",
                     "flow-tools/references/catalog.md", "flow-tools/references/verified-workflows.md",
                     "docs/module-contract.md", "AGENTS.md"):
            self.assertTrue((ROOT / path).is_file(), path)

    def test_log_parses_and_ids_unique(self):
        records = [json.loads(line) for line in (PROJECT/"production-log.jsonl").read_text(encoding="utf-8").splitlines() if line.strip()]
        self.assertTrue(records)
        ids = [r["event_id"] for r in records]
        self.assertEqual(len(ids),len(set(ids)))
        for r in records:
            self.assertIn("module",r)
            self.assertIn("status",r)
            self.assertIn("summary",r)
        self.assertTrue(any(r["status"]=="approved" and r["scope"]=="project" for r in records))

    def test_dialogue_and_timing_handoff(self):
        manifest=json.loads((PROJECT/"manifest.json").read_text(encoding="utf-8"))
        video=(PROJECT/"video-prompts.md").read_text(encoding="utf-8")
        captions=(PROJECT/"captions.md").read_text(encoding="utf-8")
        rows=re.split(r"(?m)^## (C\d+) \|",video)
        prompts={rows[i]:rows[i+1] for i in range(1,len(rows),2)}
        self.assertEqual(set(prompts),{c["id"] for c in manifest["clips"]})
        for clip in manifest["clips"]:
            block=prompts[clip["id"]]
            self.assertEqual(block.count("```"),2,clip["id"])
            for line in clip["dialogue"]:
                self.assertIn(line["text"], block)
                self.assertIn(line["text"], captions)
            self.assertEqual(sum(b["end"]-b["start"] for b in clip["timing"]),clip["seconds"])
        self.assertEqual(sum(c["seconds"] for c in manifest["clips"]),manifest["profile"]["total_seconds"])

    def test_voice_language_handoff(self):
        manifest=json.loads((PROJECT/"manifest.json").read_text(encoding="utf-8"))
        self.assertIn(manifest["constraints"]["language"], ("fa", "en"))
        voice=PROJECT/manifest["voice_spec"]
        self.assertTrue(voice.is_file())
        prompts=(PROJECT/"video-prompts.md").read_text(encoding="utf-8")
        rows=re.split(r"(?m)^## (C\d+) \|",prompts)
        blocks={rows[i]:rows[i+1] for i in range(1,len(rows),2)}
        if manifest["constraints"]["language"]=="fa":
            for clip in manifest["clips"]:
                for line in clip["dialogue"]:
                    self.assertRegex(line["text"], r"[\u0600-\u06FF]")
                    if line.get("translation_en"):
                        self.assertNotIn(line["translation_en"], blocks[clip["id"]])
        self.assertIn("ovd-voice-lab/SKILL.md", (ROOT/"AGENTS.md").read_text(encoding="utf-8"))

if __name__=="__main__": unittest.main()
