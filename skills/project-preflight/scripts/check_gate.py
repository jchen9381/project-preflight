"""Validate preflight report structure and conservative launch-gate consistency."""
import argparse
import json
import sys
from pathlib import Path

def validate(report, baseline=None):
    errors = []
    if not isinstance(report, dict):
        return ["report must be a JSON object"]
    def nonempty(value):
        return isinstance(value, str) and bool(value.strip())
    def enum(value, vals):
        return isinstance(value, str) and value in vals
    if not nonempty(report.get("scope")):
        errors.append("scope is required")
    for field in ("gate_reason", "next_checkpoint"):
        if not nonempty(report.get(field)):
            errors.append(f"{field} is required")
    phase = report.get("phase")
    if not enum(phase, ("planning", "delivery")):
        errors.append("invalid phase")
    decision = report.get("decision")
    coverage = report.get("coverage")
    if not enum(decision, ("go", "conditional", "hold")):
        errors.append("invalid decision")
    if not enum(coverage, ("sufficient", "limited", "unavailable")):
        errors.append("invalid coverage")
    gaps = report.get("gaps")
    if not isinstance(gaps, list) or not all(nonempty(x) for x in gaps):
        errors.append("gaps must be an array of nonempty strings")
    if decision == "go" and (coverage != "sufficient" or gaps):
        errors.append("GO requires sufficient coverage and no unresolved gaps")
    sources = report.get("sources")
    criteria = report.get("criteria")
    if not isinstance(sources, list) or not isinstance(criteria, list):
        return errors + ["sources and criteria must be arrays"]
    evidences = {}
    for i, source in enumerate(sources):
        if not isinstance(source, dict):
            errors.append(f"source {i} must be an object")
            continue
        sid = source.get("id")
        if not nonempty(sid):
            errors.append(f"source {i} missing ID")
            continue
        if sid in evidences:
            errors.append(f"duplicate source ID: {sid}")
        evidences[sid] = source.get("kind")
        for field in ("location", "observation"):
            if not nonempty(source.get(field)):
                errors.append(f"{sid}: missing {field}")
        if not enum(source.get("kind"), ("observed", "documented", "hypothesis")):
            errors.append(f"{sid}: invalid kind")
        if not enum(source.get("polarity"), ("positive", "negative", "mixed", "neutral")):
            errors.append(f"{sid}: invalid polarity")
    if decision == "go" and not any(k in ("observed","documented") for k in evidences.values()):
        errors.append("GO requires at least one observed or documented source")
    if decision in ("go", "conditional") and not criteria:
        errors.append("GO or CONDITIONAL requires acceptance criteria")
    seen = set()
    for i, item in enumerate(criteria):
        if not isinstance(item, dict):
            errors.append(f"criterion {i} must be an object")
            continue
        cid = item.get("id")
        if not nonempty(cid):
            errors.append(f"criterion {i} missing ID")
            continue
        if cid in seen:
            errors.append(f"duplicate criterion ID: {cid}")
        seen.add(cid)
        links = item.get("evidence")
        if not isinstance(links, list) or not links or not all(nonempty(x) and x in evidences for x in links):
            errors.append(f"{cid}: link to at least one existing evidence ID")
        elif len(set(links)) != len(links):
            errors.append(f"{cid}: duplicate evidence links")
        for field in ("requirement", "verification"):
            if not nonempty(item.get(field)):
                errors.append(f"{cid}: missing {field}")
        priority, disposition, result = (item.get(k) for k in ("priority","disposition","result"))
        if not enum(priority, ("must","should","could")):
            errors.append(f"{cid}: invalid priority")
        if not enum(disposition, ("incorporated","deferred","rejected")):
            errors.append(f"{cid}: invalid disposition")
        if not enum(result, ("not-run","pass","fail","unverified")):
            errors.append(f"{cid}: invalid result")
        if disposition in ("deferred","rejected") and not nonempty(item.get("rationale")):
            errors.append(f"{cid}: rationale required for {disposition}")
        if decision in ("go", "conditional") and priority == "must" and (disposition != "incorporated" or result == "fail"):
            errors.append(f"{cid}: unresolved must criterion requires HOLD")
        if phase == "planning" and result != "not-run":
            errors.append(f"{cid}: planning result must be not-run")
        if phase == "delivery" and result in ("pass", "fail") and not nonempty(item.get("result_evidence")):
            errors.append(f"{cid}: delivery pass/fail requires result evidence")
        if phase == "delivery" and decision == "go" and priority == "must" and result != "pass":
            errors.append(f"{cid}: delivery GO requires a passed must criterion")
    if phase == "delivery":
        if baseline is None and decision == "go":
            errors.append("delivery GO requires a separate planning baseline")
        if baseline is not None:
            if not isinstance(baseline, dict) or baseline.get("phase") != "planning":
                errors.append("baseline must be planning")
            else:
                baseline_errors = validate(baseline)
                errors.extend(f"baseline: {error}" for error in baseline_errors)
                if baseline.get("decision") == "hold" and decision == "go":
                    errors.append("HOLD baseline must be resolved before delivery GO")
                if not baseline_errors and not errors:
                    errors.extend(compare_baseline(baseline, report))
    elif baseline is not None:
        errors.append("baseline comparison is for delivery reports only")
    return errors

def compare_baseline(baseline, delivery):
    """Compare immutable planning commitments; a revised plan is a new baseline."""
    errors = []
    if baseline["scope"] != delivery["scope"]:
        errors.append("scope changed; use an explicitly revised planning baseline")
    for collection, label, fields in (
        ("sources", "evidence", ("location", "kind", "polarity", "observation")),
        ("criteria", "criterion", ("priority", "requirement", "verification", "disposition", "evidence")),
    ):
        before = {item["id"]: item for item in baseline[collection]}
        after = {item["id"]: item for item in delivery[collection]}
        for key, item in before.items():
            if key not in after:
                errors.append(f"missing baseline {label} {key}")
                continue
            for field in fields:
                a, b = item.get(field), after[key].get(field)
                if field == "evidence":
                    a, b = set(a), set(b)
                if a != b:
                    errors.append(f"{key}: changed {field}; revise planning baseline explicitly")
        for key in after.keys() - before.keys():
            errors.append(f"new {label} {key}; revise planning baseline explicitly")
    return errors

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path)
    parser.add_argument("--baseline", type=Path, help="separately saved planning JSON for delivery comparison")
    args = parser.parse_args()
    try:
        report = json.loads(args.report.read_text(encoding="utf-8"))
        baseline = json.loads(args.baseline.read_text(encoding="utf-8")) if args.baseline else None
        if args.baseline and not isinstance(baseline, dict):
            print("baseline must be a JSON object", file=sys.stderr)
            return 1
        errors = validate(report, baseline)
    except (OSError, ValueError) as exc:
        print(f"Cannot read report: {exc}", file=sys.stderr)
        return 2
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("Structure and gate checks passed. Baseline comparison performed only when provided. This does not authenticate evidence, prove tests ran, or certify the project.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
