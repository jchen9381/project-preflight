# v0.4.0: efficiency preflight

## Challenge the optimization request first

The requested outcome is a compact AI-facing skill without reducing the user's research, critique, verification or delivered result. A literal "as short as possible" objective has three failure modes: dropping constraints, replacing unambiguous instructions with cryptic shorthand, and mistaking input length for overall latency/cost. A very short entrypoint can even cost more if it forces agents to load several reference files for every task.

Revised brief: reduce recurring prompt bytes and unnecessary work, retain all decision-critical guidance in the core, load domain guidance/examples only as needed, and preserve full user-facing evidence and acceptance criteria. Measure input size directly; do not claim shorter runtime or better model performance without comparative runs.

## Evidence ledger (checked 2026-12-23 UTC+8)

| ID | Source | Relevance |
|---|---|---|
| E01 | [Agent Skills specification](https://agentskills.io/specification) | Documented: concise discovery metadata and on-demand references support bounded context. |
| E02 | [Agent Skills description optimization](https://agentskills.io/skill-creation/optimizing-descriptions) | Documented: descriptions must be discriminative; test positive and negative triggers, not only brevity. |
| E03 | [Anthropic skills #202](https://github.com/anthropics/skills/issues/202) | Observed individual complaint: skill authoring guidance consumed excessive context with developer-oriented explanation; suggests relocating details. Not a measurement of this skill. |
| E04 | [Anthropic skills #591](https://github.com/anthropics/skills/issues/591) | Observed individual report: long multi-step skills were harder to follow later; referencing stage-specific guidance reportedly helped. Not controlled evidence of general performance. |
| E05 | [Anthropic skills #1153](https://github.com/anthropics/skills/issues/1153) | Observed user report: relative resource paths may resolve incorrectly. Retain skill-directory anchor; do not make ordinary execution depend on many reference reads. |
| E06 | [v0.3.0 entrypoint](https://github.com/jchen9381/project-preflight/blob/v0.3.0/skills/project-preflight/SKILL.md) | Local measurement: 11,936 UTF-8 bytes; 1,656 whitespace-separated words. All 32 existing tests passed. A proposed 7,500-byte core-budget test failed before editing. |

Qualitative public documentation and issue sample, not representative sentiment; no controlled cross-model evaluation or user-feedback experiment. Evidence E03–E05 is reported experience, not confirmed current upstream defects.

## Criteria (planning gate: CONDITIONAL)

| ID | Evidence | Priority | Requirement / verification |
|---|---|---|---|
| C01 | E01,E03,E04,E06 | must | Core ≤7,500 bytes, description ≤320 characters; measure before/after and run size tests. |
| C02 | E01,E05 | must | Keep critical workflow and gate rules in SKILL.md; optional examples/domain references, anchored paths; standalone link tests. |
| C03 | E02,E06 | must | Keep English/Chinese use-case discovery keywords plus exclusions, no opaque compressed encoding. Check frontmatter. |
| C04 | E06 | must | Preserve evidence ledger, both positive/negative translation, scope, severity/priority, observable verification, failure probes, revised brief, GO/CONDITIONAL/HOLD, saved baseline and delivery tests. Compare against v0.3 instructions; run unchanged validator tests and examples. |
| C05 | E06 | must | Human output remains complete, in user's language, proportional detail without dropping material findings. Template unchanged; explicit output contract and report-template test. |
| C06 | E02,E04 | should | Measure real model adherence, cost and latency across matched tasks. Not run this iteration; no model credentials needed for the deterministic checks. |

## Before → after and delivery

Long explanatory sections → direct instructions and record schemas. Repeated warnings → one clear rule at the relevant step. Familiar tasks → no unnecessary external research. Examples remain usable but detailed case history is on demand. No code behavior or report-template reduction. Preserve previous baseline and gate behavior; source quality, evidence authenticity, security and approval obligations remain explicit.

Local adversarial comparison: the new budget test rejects the original 11,936-byte core. New core: 7,178 UTF-8 bytes / 871 whitespace-separated words: about 39.9% fewer bytes and 47.4% fewer words. Descriptor: 312 → 251 Unicode characters (19.6% fewer). Words/bytes measure text size, not model-specific token usage; English is not assumed universally cheaper or more reliable.

Regression command:
```sh
python -m unittest discover -s tests -v
python skills/project-preflight/scripts/check_gate.py skills/project-preflight/assets/preflight-example.json
python skills/project-preflight/scripts/check_gate.py skills/project-preflight/assets/preflight-delivery-example.json --baseline skills/project-preflight/assets/preflight-example.json
```

Manual coverage audit: scope/budget (section 0); evidence/provenance/counterevidence/no injection (1); criteria and polarity mapping (2); failure probes and complete user report (3); separate unchanged planning/delivery agreement and optional validator (4). The core has one explicitly fictional worked example. All earlier 32 deterministic scenarios retained; 3 new size/metadata/template checks. Cross-model trigger accuracy, actual output quality, time and tokens still require matched evaluations; retain CONDITIONAL for those claims. Next checkpoint: real workflow trial or material feedback, not perpetual rewriting for a smaller number.
