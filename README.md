# 🔎 Project Preflight · 开工前挑刺

**先让真实反馈挑刺，再让 AI 开工。**

[English README](README.en.md) · [最新版本 / Latest release](https://github.com/jchen9381/project-preflight/releases/latest)

[Agent Skills](https://agentskills.io/specification) 开放格式 · MIT License · v0.4.0

这不是一份事后检查清单，而是可以接在视频、编程、策划、教育及商业项目工作流第一步的 AI Skill。它把可查证的好评、差评、失败案例和规范转换成可执行的验收标准，并在制作前修正原方案、交付时复验。

![从调研证据到交付复验](docs/workflow.svg)

### 30 秒上手 / Quick start

```bash
npx skills add jchen9381/project-preflight --skill project-preflight -a codex --copy
```

Replace `codex` with `claude-code` or `opencode` for the intended client; check your selected targets in the interactive installer. See [skills CLI documentation](https://github.com/vercel-labs/skills) or use the manual install below. This is project-scoped by default; no change to all agents is required.

Then ask your agent:

> 使用 project-preflight：为我的项目先查找对标、整理好评和差评、拟定验收条件，挑刺并修订方案，然后开始。

> Use project-preflight before building: find benchmarks and user feedback, set acceptance criteria, challenge the brief, revise it, then proceed.

Choose quick / standard / deep mode. Ordinary tiny edits skip full external research. For persistent workflow activation, see [WORKFLOW.md](WORKFLOW.md); installation alone does not guarantee automatic activation.

[真实案例：v0.1 → v0.2](skills/project-preflight/references/self-preflight.md) · [第二轮实战挑刺：v0.2 → v0.3](skills/project-preflight/references/adversarial-review.md) · [v0.4 指令精简审计](skills/project-preflight/references/efficiency-review.md)

### v0.4：AI 指令更短，交付不缩水

核心指令由 11,936 降至 7,178 字节（约减少 39.9%）。保留完整研究、验收和交付报告规则；按需读取参考资料。字符/字节节省不等于已实测运行时间或 Token 节省。

### 适用场景

| 你要做什么 | 开工前先发现 | 产出什么 |
|---|---|---|
| 视频 | 对标视频、观众喜欢或吐槽的地方 | 脚本、镜头和成片验收标准 |
| 网站、软件、游戏 | 竞品体验、用户评论、GitHub Issues | 功能、易用性、兼容性与测试条件 |
| 教育 / 商业 / 政策方案 | 官方规定、可比案例和实施成败 | 合规要求、风险、优化后的方案 |
| 其他项目 | 类似目标的真实项目及反馈 | 一套有依据的工作标准 |

### 安装 / Installation

将 `skills/project-preflight/` 整个目录复制到支持 Agent Skills 的客户端的技能目录。具体目录以客户端当前配置为准，例如 Codex 的用户技能目录 `~/.agents/skills/` 或项目的 `.agents/skills/`，Claude Code 的 `~/.claude/skills/` 或项目的 `.claude/skills/`。OpenCode 可使用项目的 `.opencode/skills/`。也可把该目录作为上下文交给任意支持读取文件的助手。

无须安装付费服务。在线研究依赖客户端已可用且获授权的搜索/数据工具；没有访问权限时，接受用户提供的来源、输出明确的证据缺口，而非生成虚假评论。

调用示例：

- “使用 project-preflight，给我的短视频先做对标和评论调研，优化脚本再开始。”
- “先调用 project-preflight，为幼儿数学游戏拟定验收条件，完成后再开发。”
- “帮我用 project-preflight 挑刺这个招生方案：找同类公开案例与现行政策，修订方案再执行。”
- “只做 project-preflight 调研报告，暂不开发。”

要让它成为默认开工步骤，将 [WORKFLOW.md](WORKFLOW.md) 中的规则加入对应项目的 AGENTS.md、CLAUDE.md、OpenCode instructions 或工作流配置。安装 Skill 不等于在所有运行环境里强制启用；调用策略由客户端和项目配置控制。

### 一条证据如何改变工作

下例为**虚构教学案例**，不是采集到的真实评论。

| 反馈 | 转化成标准 | 改进 |
|---|---|---|
| “教程关键设置一闪而过” | 用粗剪复现整个设置，不能有遗漏 | 镜头脚本补齐每步设置 |
| “前后对比很好懂” | 手机屏幕上两个画面和标签清晰可读 | 保留并强化对比镜头 |

报告包含证据出处、适用性、置信度、优先级、验收方式、改前改后以及 GO / CONDITIONAL / HOLD 判定。开工通过≠成品验收通过。

### English

Project Preflight is a portable first-step skill for substantive projects. It researches comparable work, records positive and negative feedback alongside documented requirements, translates evidence into observable acceptance criteria, challenges assumptions, revises the brief, and carries the same criteria into delivery checks. It uses the tools your agent already has and gracefully reports unavailable evidence. It does not scrape behind access controls, pretend research occurred, or grant publishing authority.

Read [SKILL.md](skills/project-preflight/SKILL.md), [reference domains](skills/project-preflight/references/domains.md), and [prior-art research](RESEARCH.md).

### Why this instead of another brainstorming prompt?

Customer research skills gather feedback; red-team skills attack assumptions. Project Preflight connects those outputs to testable **before-start and delivery** decisions, across coding and non-coding work. The skill can route to existing tools without requiring subscription, account or paid API. It explicitly caps normal research effort. [Comparison with prior art](RESEARCH.md).

### Validation and contribution

```sh
python -m unittest discover -s tests -v
python skills/project-preflight/scripts/check_gate.py skills/project-preflight/assets/preflight-example.json
python skills/project-preflight/scripts/check_gate.py skills/project-preflight/assets/preflight-delivery-example.json --baseline skills/project-preflight/assets/preflight-example.json
```

v0.3 支持原始开工基线与交付报告对照，发现删减验收项、降低优先级、偷换验收条件等问题。旧 JSON 用户需明确 phase、补充 observation、gate_reason、next_checkpoint；交付 GO 需要独立保存的 planning JSON。校验器不能证明来源真实或测试确实执行。 The skill itself is Markdown and requires no runtime dependency. See [EVALS.md](EVALS.md) for behavioral test prompts and expected outcomes; agent behavior can vary by model and tooling.

Share reproducible feedback via Issues (don't include personal data, secrets, or copyrighted full texts). See [CONTRIBUTING.md](CONTRIBUTING.md).

MIT licensed. Independent project; not endorsed by the referenced projects or AI clients.

If this saves you rework on a real project, consider starring the repo or sharing a reproducible result in [Issues](https://github.com/jchen9381/project-preflight/issues).
