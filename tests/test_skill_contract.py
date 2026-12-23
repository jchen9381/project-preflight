"""Structural budgets protect the on-demand agent entry point.

These tests measure size and discoverability metadata, not model compliance.
"""
import re
import unittest
from pathlib import Path

ROOT=Path(__file__).parents[1]/"skills/project-preflight"

class SkillContractTests(unittest.TestCase):
    def test_entrypoint_byte_budget(self):
        self.assertLessEqual((ROOT/"SKILL.md").stat().st_size,7500,
                             "Keep optional material in linked references")
    def test_description_budget_and_triggers(self):
        description=re.search(r'^description: "(.*)"$',(ROOT/"SKILL.md").read_text(),re.M).group(1)
        self.assertTrue(description.startswith("Use when"))
        self.assertLessEqual(len(description),320)
        for trigger in ("user feedback","acceptance criteria","挑刺","对标"):
            self.assertIn(trigger,description)
    def test_report_template_has_full_handoff(self):
        template=(ROOT/"assets/preflight-report.md").read_text()
        for section in ("Evidence ledger","Acceptance criteria","Red-team","Revised brief","Gate","Delivery recheck"):
            self.assertIn(section,template)
