# Second self-preflight: v0.2.0 → v0.3.0

Checked 2026-12-23 (UTC+8). Scope: keep a portable pre-implementation skill, then prevent its acceptance standards from silently changing during delivery. Audience: agents and users managing substantial technical or nontechnical projects. Budget: four focused searches, related skill families and selected upstream issue threads, one targeted adversarial test pass. This is a qualitative sample, not representative user research; no external Project Preflight user feedback was available during the morning check.

## Evidence ledger

| ID | Source / context | Observation and limits |
|---|---|---|
| E01 | [Superpowers #1803](https://github.com/obra/superpowers/issues/1803), June 2026, v6.0.2 | An experienced user praises structured planning but reports that attacking assumptions before implementation catches errors routine self-review missed. Mixed, observed user report; not an independent benchmark. |
| E02 | [Superpowers #2453](https://github.com/obra/superpowers/issues/2453), October 2026 | A user describes edge cases missed in plans; a collaborator explains these were caught by subsequent review and rejects a universal checklist because it can induce rote checking. Mixed, observed discussion; relevance: choose project-specific probes, not a mandatory generic list. |
| E03 | [Agent Skills evaluation guide](https://github.com/agentskills/agentskills/blob/main/docs/skill-creation/evaluating-skills.mdx), checked Dec 23 | Official guidance distinguishes baseline comparisons, assertion results, human judgment and transcripts, and recommends stopping when gains plateau. Documented method, not direct feedback. |
| E04 | [AWS health/life science skill design guide](https://github.com/awslabs/hcls-agent-skills/blob/main/SKILL_DESIGN_GUIDE.md), checked Dec 23 | Authors report that focused procedural guidance performs better than encyclopedic additions in their evaluation; relevance is proportionality, not universal effect sizes. Documented project-specific evaluation. |
| E05 | [Competitive analysis skill](https://github.com/lostinheaven-knt/competitive-analysis-skill), checked Dec 23 | README separates actual platform observations, inferences and unavailable data and avoids scoring unavailable signals as zero. Documented capability, not verified user praise or independent adoption. |
| E06 | [Our v0.2.0 checker](https://github.com/jchen9381/project-preflight/blob/v0.2.0/skills/project-preflight/scripts/check_gate.py), locally reproduced Dec 23 | Eight malformed or incomplete reports were accepted; six additional paired-report tests failed because no baseline comparison existed (including the positive valid-pair test). Observed local behavior; see the regression tests and commands below. |

E01 and E02 describe actual related-project feedback, not feedback about this project. E03–E05 are documentation, not testimonials. E06 is direct reproduction; high confidence in the local defect, no claim about defect frequency in real projects. Sampling limitation: public GitHub, primarily English-language issues and documentation, purposive selection rather than randomized reviews.

## Red-team findings and revised brief

| ID | Evidence | Priority | Changed acceptance criterion and verification |
|---|---|---|---|
| C01 | E01,E02,E06 | must | Meaningful adversarial probes target actual assumptions; record reproduction vs speculation. The local eight silent-acceptance cases must fail with an explanation. |
| C02 | E06 | must | A delivery GO requires a separate planning baseline; omitted or added commitments, changed requirements, priorities, verification and source observations are rejected, and an unchanged valid pair passes. CLI regression tests. |
| C03 | E03,E04 | must | Preserve quick mode and avoid automatic repeated review or mandatory paid APIs. Inspect instructions and standalone examples; distinguish structural tests from model behavior. |
| C04 | E05,E06 | must | JSON requires the observation, explicit phase, gate reason and checkpoint; planning cannot claim final pass. Unit tests. |
| C05 | E03 | should | Add actionable behavior prompts that separately measure baseline versus skill-assisted performance and cost. Cross-client execution remains unverified. |

Failure probes: (1) silently remove the hardest required criterion from delivery; (2) retain IDs but downgrade priority or replace a functional test with a superficial check; (3) omit evidence observations and present incomplete planning as clearance. Use real validator calls, not a purely textual review.

Before → after: single mutable report → separate agreed baseline and delivery comparison; generic red-team questions → bounded failure-path probes with evidence; permissive incomplete reports → explicit phase, observation, reason and checkpoint. Material changes to criteria must be logged and agreed as appropriate, retaining the old baseline; the checker cannot detect a forged replacement baseline. No mandatory new tools, scoring formulas, or review agents.

**Planning gate: CONDITIONAL.** The local defects are reproducible and repair is reversible; the effect on real model behavior is unknown. Proceed with focused changes, not a claim that the skill is universally better.

## Delivery checks

Reproduce on v0.2.0 by taking this release's regression tests into an isolated checkout and running:
```sh
python -m unittest discover -s tests -p test_preflight_regressions.py -v
```

The initial eight tests failed because the old checker returned an empty error list. Adding six paired-report cases yielded 14 regressions failing, including unsupported valid-pair invocation. After fixes, run all 32 tests plus the planning and paired examples documented in the README. The 18 original scenarios remain, with input migration and the delivery success case supplied its baseline. These tests prove validator behaviors, not cross-agent adherence. The example reports are fictional. Cross-client model outcomes, live user benefit and adoption remain unmeasured; keep the delivery assessment CONDITIONAL on those outcomes. Next checkpoint: real use, using the prompts in EVALS.md or reported feedback; do not restart review without new material evidence.
