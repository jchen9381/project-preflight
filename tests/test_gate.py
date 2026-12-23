import importlib.util
import copy
import unittest
import re
import tempfile
import shutil
from pathlib import Path

p = Path(__file__).parents[1] / "skills/project-preflight/scripts/check_gate.py"
spec = importlib.util.spec_from_file_location("gate", p)
gate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gate)

def report():
    return {"sources":[{"id":"E1","location":"user-supplied fixture #1","kind":"observed","polarity":"negative","observation":"Replay cuts off audio"}],
            "criteria":[{"id":"C1","evidence":["E1"],"priority":"must","requirement":"Replay starts at first token",
                         "verification":"Play replay twice; listen to full line","disposition":"incorporated","result":"not-run"}],
            "scope":"Prototype", "coverage":"limited", "gaps":["No other platform data"],"decision":"conditional",
            "phase":"planning","gate_reason":"Limited evidence","next_checkpoint":"Verify on device"}

class GateTests(unittest.TestCase):
    def test_valid_conditional(self): self.assertEqual(gate.validate(report()), [])
    def test_unknown_evidence(self):
        r=report(); r["criteria"][0]["evidence"]=["missing"]; self.assertTrue(gate.validate(r))
    def test_must_cannot_be_deferred_for_go(self):
        r=report(); r["decision"]="go"; r["coverage"]="sufficient"; r["gaps"]=[]; r["criteria"][0]["disposition"]="deferred"; self.assertTrue(gate.validate(r))
    def test_go_cannot_claim_no_research(self):
        r=report(); r["decision"]="go"; r["coverage"]="unavailable"; self.assertTrue(gate.validate(r))
    def test_failed_must_blocks_go(self):
        r=report(); r["decision"]="go"; r["coverage"]="sufficient"; r["gaps"]=[]; r["criteria"][0]["result"]="fail"; self.assertTrue(gate.validate(r))
    def test_positive_and_negative_are_accepted(self):
        r=report(); r["sources"].append({"id":"E2","location":"fixture #2","kind":"observed","polarity":"positive","observation":"Clear feedback"})
        r["criteria"][0]["evidence"].append("E2"); self.assertEqual(gate.validate(r), [])
    def test_hypothesis_is_not_enough_for_go(self):
        r=report(); r["decision"]="go"; r["coverage"]="sufficient"; r["gaps"]=[]; r["sources"][0]["kind"]="hypothesis"; self.assertTrue(gate.validate(r))
    def test_missing_field_fails(self):
        r=report(); del r["criteria"][0]["verification"]; self.assertTrue(gate.validate(r))
    def test_good_go_before_implementation(self):
        r=report(); r["decision"]="go"; r["coverage"]="sufficient"; r["gaps"]=[]; self.assertEqual(gate.validate(r), [])
    def test_duplicate_id(self):
        r=report(); r["sources"].append(dict(r["sources"][0])); self.assertTrue(gate.validate(r))
    def test_wrong_types(self): self.assertTrue(gate.validate({"sources":[1],"criteria":[None],"decision":"go"}))
    def test_conditional_cannot_hide_unresolved_must(self):
        r=report(); r["criteria"][0]["disposition"]="deferred"; r["criteria"][0]["rationale"]="Not achievable"; self.assertTrue(gate.validate(r))
    def test_delivery_go_requires_completed_must(self):
        r=report(); r.update(decision="go",coverage="sufficient",gaps=[],phase="delivery"); self.assertTrue(gate.validate(r))
    def test_delivery_go_with_result_evidence(self):
        r=report(); r.update(decision="go",coverage="sufficient",gaps=[]); baseline=copy.deepcopy(r); r["phase"]="delivery"
        r["criteria"][0].update(result="pass",result_evidence="test output: full line played"); self.assertEqual(gate.validate(r,baseline),[])
    def test_delivery_pass_without_result_evidence(self):
        r=report(); r.update(phase="delivery"); r["criteria"][0]["result"]="pass"; self.assertTrue(gate.validate(r))
    def test_hold_allows_failed_must(self):
        r=report(); r.update(decision="hold",phase="delivery"); r["criteria"][0].update(result="fail",result_evidence="test output: line was interrupted"); self.assertEqual(gate.validate(r),[])
    def test_invalid_phase_errors(self):
        r=report(); r["phase"]="imaginary"; self.assertTrue(gate.validate(r))
    def test_skill_can_be_copied_without_repo(self):
        root=Path(__file__).parents[1]/"skills/project-preflight"
        with tempfile.TemporaryDirectory() as td:
            standalone=Path(td)/"project-preflight"
            shutil.copytree(root,standalone,ignore=shutil.ignore_patterns("__pycache__"))
            for md in standalone.rglob("*.md"):
                for target in re.findall(r"\]\(([^)]+)\)",md.read_text()):
                    if "://" in target or target.startswith("#"): continue
                    link=(md.parent/target.split("#")[0]).resolve()
                    self.assertTrue(link.is_relative_to(standalone.resolve()),target)
                    self.assertTrue(link.exists(),target)
            self.assertTrue((standalone/"scripts/check_gate.py").exists())
            self.assertTrue((standalone/"assets/preflight-example.json").exists())
if __name__=="__main__": unittest.main()
