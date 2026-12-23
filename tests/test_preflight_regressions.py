"""Adversarial examples reproducing v0.2 defects."""
import copy
import json
import subprocess
import sys
import tempfile
from pathlib import Path
import unittest
from test_gate import gate

def plan():
    return {"phase":"planning","scope":"Offline tutorial",
            "coverage":"sufficient","gaps":[],"decision":"go",
            "gate_reason":"Relevant sources and checks available",
            "next_checkpoint":"Verify tutorial before delivery",
            "sources":[{"id":"E01","location":"fixture: original viewer report",
                        "kind":"observed","polarity":"negative",
                        "observation":"Missing setup instructions"}],
            "criteria":[{"id":"C01","evidence":["E01"],"priority":"must",
                         "requirement":"Complete setup offline","verification":"Follow all steps with no internet",
                         "disposition":"incorporated","result":"not-run"},
                        {"id":"C02","evidence":["E01"],"priority":"should",
                         "requirement":"Keep legible captions","verification":"Read on phone",
                         "disposition":"incorporated","result":"not-run"}]}

def delivery(p):
    r=copy.deepcopy(p)
    r["phase"]="delivery"
    for item in r["criteria"]:
        item.update(result="pass",result_evidence="Fixture: observed successful test")
    return r

class RegressionTests(unittest.TestCase):
    def test_missing_phase_rejected(self):
        r=plan(); del r["phase"]; self.assertTrue(gate.validate(r))
    def test_missing_observation_rejected(self):
        r=plan(); del r["sources"][0]["observation"]; self.assertTrue(gate.validate(r))
    def test_missing_gate_reason_rejected(self):
        r=plan(); del r["gate_reason"]; self.assertTrue(gate.validate(r))
    def test_missing_checkpoint_rejected(self):
        r=plan(); del r["next_checkpoint"]; self.assertTrue(gate.validate(r))
    def test_planning_not_a_delivery_result(self):
        r=plan(); r["criteria"][0]["result"]="pass"; self.assertTrue(gate.validate(r))
    def test_empty_conditional_does_not_count_as_preflight(self):
        r=plan(); r.update(decision="conditional",criteria=[]); self.assertTrue(gate.validate(r))
    def test_delivery_go_without_baseline_rejected(self):
        self.assertTrue(gate.validate(delivery(plan())))
    def test_duplicate_evidence_links_rejected(self):
        r=plan(); r["criteria"][0]["evidence"]*=2; self.assertTrue(gate.validate(r))

    def check_pair(self, before, after):
        with tempfile.TemporaryDirectory() as td:
            a,b=Path(td)/"plan.json",Path(td)/"delivery.json"
            a.write_text(json.dumps(before)); b.write_text(json.dumps(after))
            return subprocess.run([sys.executable,str(Path(gate.__file__)),str(b),"--baseline",str(a)],capture_output=True,text=True)
    def test_valid_pair_passes(self):
        p=plan(); result=self.check_pair(p,delivery(p))
        self.assertEqual(result.returncode,0,result.stderr)
    def test_removed_criterion_is_rejected(self):
        p=plan(); r=delivery(p); r["criteria"].pop(0)
        result=self.check_pair(p,r)
        self.assertIn("missing baseline criterion C01",result.stderr)
    def test_downgraded_priority_rejected(self):
        p=plan(); r=delivery(p); r["criteria"][0]["priority"]="could"
        self.assertIn("C01: changed priority",self.check_pair(p,r).stderr)
    def test_weakened_verification_rejected(self):
        p=plan(); r=delivery(p); r["criteria"][0]["verification"]="Look at screenshot"
        self.assertIn("C01: changed verification",self.check_pair(p,r).stderr)
    def test_rewritten_evidence_rejected(self):
        p=plan(); r=delivery(p); r["sources"][0]["observation"]="No user complaints"
        self.assertIn("E01: changed observation",self.check_pair(p,r).stderr)
    def test_baseline_cannot_be_delivery(self):
        p=plan(); r=delivery(p)
        self.assertIn("baseline must be planning",self.check_pair(r,r).stderr)

if __name__=="__main__": unittest.main()
