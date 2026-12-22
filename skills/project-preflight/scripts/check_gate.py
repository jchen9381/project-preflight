"""Validate preflight report structure and conservative launch-gate consistency."""
import json
import sys
from pathlib import Path

def validate(report):
    errors = []
    if not isinstance(report, dict):
        return ["report must be a JSON object"]
    def nonempty(value):
        return isinstance(value, str) and bool(value.strip())
    def enum(value, vals):
        return isinstance(value, str) and value in vals
    if not nonempty(report.get("scope")):
        errors.append("scope is required")
    phase = report.get("phase", "planning")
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
        if not nonempty(source.get("location")):
            errors.append(f"{sid}: missing location")
        if not enum(source.get("kind"), ("observed", "documented", "hypothesis")):
            errors.append(f"{sid}: invalid kind")
        if not enum(source.get("polarity"), ("positive", "negative", "mixed", "neutral")):
            errors.append(f"{sid}: invalid polarity")
    if decision == "go" and not any(k in ("observed","documented") for k in evidences.values()):
        errors.append("GO requires at least one observed or documented source")
    if decision == "go" and not criteria:
        errors.append("GO requires acceptance criteria")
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
        if phase == "delivery" and result in ("pass", "fail") and not nonempty(item.get("result_evidence")):
            errors.append(f"{cid}: delivery pass/fail requires result evidence")
        if phase == "delivery" and decision == "go" and priority == "must" and result != "pass":
            errors.append(f"{cid}: delivery GO requires a passed must criterion")
    return errors

def main():
    if len(sys.argv) != 2:
        print("Usage: python check_gate.py report.json", file=sys.stderr)
        return 2
    try:
        report = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
        errors = validate(report)
    except (OSError, ValueError) as exc:
        print(f"Cannot read report: {exc}", file=sys.stderr)
        return 2
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("Structure and basic gate checks passed. This does not authenticate evidence or certify the project.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
