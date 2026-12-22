import importlib.util
import unittest
from pathlib import Path

p = Path(__file__).parents[1] / "skills/project-preflight/scripts/check_gate.py"
spec = importlib.util.spec_from_file_location("gate", p)
gate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gate)

def report():
    return {"sources":[{"id":"E1","location":"user-supplied fixture #1","kind":"observed","polarity":"negative"}],
            "criteria":[{"id":"C1","evidence":["E1"],"priority":"must","requirement":"Replay starts at first token",
                         "verification":"Play replay twice; listen to full line","disposition":"incorporated","result":"not-run"}],
            "scope":"Prototype", "coverage":"limited", "gaps":["No other platform data"],"decision":"conditional"}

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
        r=report(); r["sources"].append({"id":"E2","location":"fixture #2","kind":"observed","polarity":"positive"})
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
if __name__=="__main__": unittest.main()
