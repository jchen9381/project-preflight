# Prior art / 现有工具调研

Checked 2026-12-23 (UTC+8). This is a bounded search of public repositories and their documented capabilities, not a claim of absolute novelty or an evaluation of all tools.

| Project | Useful capability | Why it does not alone cover this design |
|---|---|---|
| [TubeLab YouTube research skills](https://github.com/TubeLabHQ/youtube-research-skills) | Benchmark videos, audience comments and channel research via TubeLab MCP | Video-specific and some operations use credits; not a general project gate |
| [Marketing Skills customer-research](https://github.com/coreyhaines31/marketingskills/blob/main/skills/customer-research/SKILL.md) | Extract customer needs, recurring review themes and evidence quality | Primarily marketing/customer research; does not by itself prescribe cross-domain preflight-to-delivery handoff |
| [PM Skills strategy-red-team](https://github.com/phuryn/pm-skills/blob/main/pm-execution/skills/strategy-red-team/SKILL.md) | Attack assumptions, identify failure modes and validation tests | A focused strategy stress test; doesn't by itself supply the complete precedent/comment research workflow |
| [Anthropic competitive-brief](https://github.com/anthropics/knowledge-work-plugins/blob/main/marketing/skills/competitive-brief/SKILL.md) | Compare competitors and value propositions | Focused on competitive positioning rather than any project's acceptance gate |

The chosen approach is to independently author the small orchestration skill, borrowing the *general concepts* of audience evidence, benchmarking and pre-mortem/critique, and making compatible tools optional. No upstream skill file/code is bundled; no external API is required by the skill. The new contribution is one portable report with stable evidence-to-criterion IDs, a revised brief, a start gate and delivery recheck. Format: [Agent Skills specification](https://agentskills.io/specification).
