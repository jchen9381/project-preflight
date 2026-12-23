# Project Preflight

[中文](README.md) · [Skill](skills/project-preflight/SKILL.md) · [Current release](https://github.com/jchen9381/project-preflight/releases/latest)

**Make real feedback your project's acceptance tests before you start.**

Project Preflight is a portable Agent Skill for coding, video, product design, education, business and policy proposals. It runs before existing implementation workflows, not instead of them.

![Evidence to execution](docs/workflow.svg)

## Get started

Install just this skill into your intended project/client (example: Codex):

```bash
npx skills add jchen9381/project-preflight --skill project-preflight -a codex --copy
```

Use `-a claude-code` or `-a opencode` for that client, or download the release and place the entire `skills/project-preflight/` directory in the client's skill directory. Review the skill before installing. Explicitly invoke it on a real task:

> Use project-preflight before creating my project. Find relevant benchmarks and actual audience feedback, turn useful praise and complaints into acceptance criteria, challenge my plan, revise it and then proceed.

To opt into default preflight at the start of substantial work, add the [workflow rule](WORKFLOW.md) to your project instructions. Automatic invocation depends on the agent framework; it isn't guaranteed by installing the files.

## v0.4: compact AI instructions, full deliverables

The entrypoint is 7,178 bytes versus 11,936 in v0.3 (39.9% smaller), with essential rules retained and optional references loaded only when needed. [Efficiency audit](skills/project-preflight/references/efficiency-review.md). Text size is not measured runtime or model-specific token savings.

## What you receive

1. A researched comparison with cited observations, including positives and negatives.
2. Prioritized, evidence-linked acceptance criteria.
3. A revised brief with tradeoffs and failure risks.
4. A justified GO / CONDITIONAL / HOLD decision before implementation.
5. Delivery checks against the original criteria.

Quick mode avoids excessive work; standard mode uses a bounded research pass and brief revision; deep mode treats high-consequence risks in more depth. Tiny fixes can skip the research stage. No paid API is required; available research tools and source permissions vary by client.

[See the real self-review that drove v0.2.0](skills/project-preflight/references/self-preflight.md). Public feedback on similar skills exposed real pitfalls: unnecessary research time, unreliable auto-activation, and broken installed references. We added bounded modes, explicit invocation, tested standalone installation, and two-phase gate checks.

## Verify and contribute

```sh
python -m unittest discover -s tests -v
python skills/project-preflight/scripts/check_gate.py skills/project-preflight/assets/preflight-example.json
python skills/project-preflight/scripts/check_gate.py skills/project-preflight/assets/preflight-delivery-example.json --baseline skills/project-preflight/assets/preflight-example.json
```

In v0.3, the optional checker compares delivery to a saved planning baseline to detect deleted or weakened commitments. [See the adversarial self-review](skills/project-preflight/references/adversarial-review.md). For older JSON reports, supply explicit phase, source observation, gate_reason and next_checkpoint; delivery GO requires a separate planning baseline. These checks do not authenticate the baseline or sources, prove tests ran, or establish completeness. Model behavior still varies. See [evaluation cases](EVALS.md) and [contribution guide](CONTRIBUTING.md).

If it helps you catch problems before building, a star or a concrete example in [Issues](https://github.com/jchen9381/project-preflight/issues) helps us improve. MIT licensed.
