# Actual self-preflight: v0.1.0 → v0.2.0
Checked 2026-12-23 UTC+8. Goal: public, portable first-step skill with low friction. Benchmark audience: AI-assisted technical and nontechnical project owners. Three related projects inspected (Superpowers, Marketing Skills, Vercel skills CLI). This is a limited qualitative sample of public reports, not a representative measurement of their users. There were no external Project Preflight user reports at this point.

| ID | Source (public) | Observation / class |
|---|---|---|
| E01 | [Superpowers #743](https://github.com/obra/superpowers/issues/743) | Multiple users report disproportionate delays and token use on small tasks (negative, observed reports). |
| E02 | [Superpowers #743, Apr 26 comment](https://github.com/obra/superpowers/issues/743) | A user nevertheless appreciated the brainstorming and clarifying questions (positive, observed report). |
| E03 | [Superpowers #1120](https://github.com/obra/superpowers/issues/1120) | Request for proportionate review on simple work; maintainer cautions that review has value (mixed). |
| E04 | [Superpowers #54](https://github.com/obra/superpowers/issues/54) | A user had unreliable implicit activation but explicit invocation worked (mixed). |
| E05 | [Marketing Skills #524](https://github.com/coreyhaines31/marketingskills/issues/524) | Installing only an individual skill broke references outside the installed folder (negative). |
| E06 | [Vercel skills #1382](https://github.com/vercel-labs/skills/issues/1382) | A user sought more control over which agents receive a skill (negative). |
| E07 | [Vercel skills CLI commands](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) | Documented install/list options support easier discovery (documented capability, not user praise). |
| E08 | [Marketing Skills #603](https://github.com/coreyhaines31/marketingskills/issues/603) | Proposed automated version/format validation (documented proposed improvement). |
| E09 | [Project Preflight v0.1.0 validator](https://github.com/jchen9381/project-preflight/blob/v0.1.0/skills/project-preflight/scripts/check_gate.py) | Local inspection/test: a conditional gate could conceal a deferred must item, or delivery GO could be assigned before must tests passed (observed local defect). |

E01/E02 refer to different observations in one thread, not independent studies. E03 corroborates proportionality, not the cause/frequency. E04–E06 are individual reports and may have been fixed upstream; we use them to design our own acceptance tests, not to imply current bugs in those projects.

## Criteria and revised brief
| ID | Sources | Priority | Acceptance / verification |
|---|---|---|---|
| C01 | E01,E02,E03 | must | Keep useful early challenge, but quick mode caps search and criteria; trivial one-character edit does not require full research; standard review has explicit stopping boundaries. Inspect skill and evaluate sample prompts. |
| C02 | E04,E06,E07 | must | Single-agent installation and explicit invocation documented; no claim auto-loading is guaranteed. Verify standalone folder can be discovered/used and provide manual fallback. |
| C03 | E05 | must | Every linked local resource works in an isolated copy of the skill. Verify relative links and validator in an isolated copy. |
| C04 | E08,E09 | must | A conditional decision cannot mask failed/deferred must criteria; delivery GO requires passed must criteria and concrete pass/fail evidence. Unit-test both failure and success paths. |
| C05 | E02,E07 | should | Show a concrete before/after case on the public README, with sources for actual examples; distinguish hypothetical scenarios. |

**Red team:** If the project fails, the workflow itself could be expensive; people may not discover it; it may duplicate existing tools; or generated reports may advertise unverified claims. Keep this a single lightweight stage, make invocation clear, use public evidence with limitations, and add a stricter two-phase gate.

**Before → after:** vague stopping guidance → tiered search/criterion budgets + no recursive review; copy-only docs → one-command opt-in install + explicit invocation; planning-only validator → explicit delivery stage; hypothetical case only → this real self-preflight report. No mandatory external data service, no automatic public posting, no fabricated stars or reviews.

**Gate:** CONDITIONAL (bounded related-project evidence; no representative user sample; cross-agent behavior remains unverified). Implement reversible improvements and validate locally. At delivery, do not equate unit tests to model compliance. Recheck based on real feedback, not indefinite self-criticism.
