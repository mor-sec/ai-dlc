# The AI-DLC Playbook

**An independent, practical playbook for teams using AI-DLC (AI-Driven Development Lifecycle), the method AWS introduced in 2025.** Not affiliated with or endorsed by AWS.

This playbook equips teams to rapidly prototype and build fullstack enterprise applications with AI as an active collaborator — not a code-completion sidekick. It covers the methodology, tooling, architecture, security, DevOps, documentation standards, legacy modernization, and the learning paths a team needs to succeed.

**New here?** [Start Here](START-HERE.md) is the whole method on one page, with a link to the chapter behind every line.

## Who this is for

- **Developers** joining an AI Pod and learning the new rituals
- **Architects** designing systems that AI agents can build reliably
- **Engineering leaders and champions** rolling out AI-DLC across an organization and building a community of practice around it
- **Product owners** who now work in Mob Elaboration sessions instead of backlog grooming

## Core ideas in one paragraph

AI-DLC replaces the traditional SDLC's human-does-everything model with a loop where **AI orchestrates and generates, humans validate and decide**. Epics become **Units of Work**; sprints become **Bolts** (hours-to-days cycles); teams shrink to **AI Pods**, two or three developers who share the work with agents. Security shifts left into elaboration. DevOps is automated with risk-based gates. Documentation is markdown, written as code, versioned in git. Architecture follows Domain-Driven Design and event-driven patterns because clear boundaries and explicit contracts are exactly what make AI agents effective.

## The playbook

| # | Chapter | What you'll learn |
|---|---------|-------------------|
| 01 | [AI-DLC Methodology](playbook/01-ai-dlc-methodology.md) | The three phases, Mob Elaboration & Construction, Units of Work, Bolts, validation gates |
| 02 | [Ways of Working](playbook/02-ways-of-working.md) | AI Pod composition, daily rhythm, definition of done, review culture |
| 03 | [Tooling Strategy](playbook/03-tooling-strategy.md) | Claude Code as primary agent; steering files, skills, hooks, MCP; evaluating alternatives |
| 04 | [Architecture](playbook/04-architecture.md) | DDD and event-driven architecture as the backbone for AI-built systems |
| 05 | [Rapid Prototyping](playbook/05-rapid-prototyping.md) | Snowflake-first prototyping; alternatives; promoting prototypes to production |
| 06 | [Shift-Left Security](playbook/06-security-shift-left.md) | Threat modeling in elaboration, secure steering files, automated scanning, AI-specific risks |
| 07 | [DevOps Automation](playbook/07-devops-automation.md) | Risk-based CI/CD, IaC, ephemeral environments, AI-assisted operations |
| 08 | [GitHub + Jira Integration](playbook/08-github-jira.md) | Mapping Units of Work and Bolts to Jira; traceability from intent to deployment |
| 09 | [Documentation Standards](playbook/09-documentation-standards.md) | Markdown as the standard; ADRs; diagrams-as-code; the DocLang exploration |
| 10 | [Legacy Modernization](playbook/10-legacy-modernization.md) | AI-assisted COBOL and Java modernization: comprehend, extract, transform |
| 11 | [Learning Paths](playbook/11-learning-paths.md) | Role-based courses and knowledge; the org enablement program |
| 12 | [Adoption Strategy](playbook/12-adoption-strategy.md) | Innovating deliberately, stakeholder buy-in, socializing AI-DLC with the wider team, and running a community of practice |
| 13 | [Building AI Features](playbook/13-building-ai-features.md) | LLM-powered product features: the model behind a domain adapter, eval sets as the test suite, injection in user flows, online grading, cost budgets |
| A | [Worked Example](playbook/appendix-a-worked-example.md) | One Unit of Work end to end: elaboration, threat model, Bolt plan, construction, PR, deploy, steering update |
| B | [Rules from Legislation](playbook/appendix-b-rules-from-legislation.md) | Business rules extracted from a (fictional) statute with a citation each, counsel's interpretation rulings, rule-traced tests, and an amendment impact analysis |
| C | [A Bolt That Goes Wrong](playbook/appendix-c-a-bolt-that-fails.md) | Green tests at 41% mutation score, a refused workaround, a Bolt abandoned at 14:10, the Unit re-sliced into expand/contract steps, and the consolidation that follows |

## Glossary

Every term with a specific meaning, one retrievable entry each, in [GLOSSARY.md](GLOSSARY.md).

## Standards & templates

Ready-to-use artifacts in [`standards/`](standards/):

- [Markdown Style Guide](standards/markdown-style-guide.md) — the writing standard
- [ADR Template](standards/adr-template.md) — architecture decision records
- [Unit of Work Template](standards/unit-of-work-template.md) — AI-DLC's replacement for epics
- [Bolt Plan Template](standards/bolt-plan-template.md) — what the agent proposes at the plan gate, with stop conditions
- [Steering Evals](standards/steering-evals.md) — golden tasks that regression-test steering files and skills on every change, cold, several trials each
- [Test Review Checklist](standards/test-review-checklist.md) — reviewing agent-generated tests; mutation and AC-mapping gates
- [AI-DLC Baseline Plugin](standards/README.md) — install the reference skills and the templates they read into Claude Code
- [Skill Template](standards/skill-template.md) — anatomy of a skill, plus six [reference skills](standards/skills/README.md): unit-of-work, threat-model, bolt-plan, tests-from-acs, lesson-to-steering, incident-investigate
- [Threat Modeling Reference](standards/threat-modeling-reference.md) — the sources, evidence, incidents, and licence terms behind the threat-model skill's STRIDE and agentic passes (reviewed quarterly)
- [CLAUDE.md Template](standards/claude-md-template.md) — starter steering file for new repos
- [Agent Baseline](standards/agent-baseline.md) — the org-wide guardrails and shared skills every session starts with: managed settings, sandbox, the baseline plugin and its hooks (reviewed quarterly)
- [Model Selection Reference](standards/model-selection.md) — current model-tier assignments and cost accounting (reviewed quarterly)
- [Token Efficiency Reference](standards/token-efficiency.md) — where tokens go, twelve waste patterns with a fix for each, the token tripwire, and a fifteen-minute check (reviewed quarterly)
- [Metrics Reference](standards/metrics-reference.md) — one definition per metric: source, cadence, healthy direction, and the pilot baseline
- [Observability Stack Reference](standards/observability-stack.md) — OpenTelemetry as the contract, the current backend (CloudWatch Omni), its access and pricing model, and the agent-telemetry wiring (reviewed quarterly)
- [Loop Charter Template](standards/loop-charter-template.md) — what a pod agrees before agents iterate unattended: the oracle, the comparison, the review limit, and the stop conditions, with the published Anthropic migration behind it (reviewed quarterly)
- [Pilot Charter Template](standards/pilot-charter-template.md) — the signed Wave 1 contract: scope, baseline, success and stop criteria, budget, review date
- [AI Failure Reference](standards/ai-failure-reference.md) — why AI initiatives fail, what the published failure rates really measured, and the control for each cause (reviewed quarterly)
- [Community of Practice Charter Template](standards/community-of-practice-charter-template.md) — roles, rituals, contribution flow, and health metrics for the community that sustains adoption
- [Consolidation Template](standards/consolidation-template.md) — the Friday record and pod journal: agent moments, what reaches steering, review debt
- [Post-Incident Review Template](standards/post-incident-review-template.md) — blameless review ending in the class-level fix that goes to steering
- [FAQ Template](standards/faq-template.md) — the organization's answers to questions people actually asked, quoted verbatim

## How to use this playbook

1. **New to AI-DLC?** Skim [Start Here](START-HERE.md), then read chapters 01–02 in order; they define every term the rest uses. Then [Appendix A](playbook/appendix-a-worked-example.md), which follows one Unit of Work from Monday's intent to Friday's steering update with every artifact filled in, and [Appendix C](playbook/appendix-c-a-bolt-that-fails.md), where the gates stop one.
2. **Setting up a team?** Chapters 03, 08, and 11, then the templates.
3. **Starting a build?** Chapters 04–07 are the engineering core; add Chapter 13 if the product itself calls a language model.
4. **Sitting on legacy, or building from legislation?** Chapter 10, after 04; then [Appendix B](playbook/appendix-b-rules-from-legislation.md) if the specification is law rather than code.
5. **Leading the rollout?** Chapter 12 for buy-in, socialization, and the community of practice, alongside Chapter 11's waves; start with the pilot charter template.

This repo dogfoods its own standards: everything is markdown, diagrams are Mermaid, changes go through PRs ([template](.github/pull_request_template.md)), decisions get [ADRs](docs/adr/), every file carries a `reviewed:` date, and [CI](.github/workflows/docs.yml) runs the markdownlint, link, and Mermaid checks that [Chapter 09](playbook/09-documentation-standards.md#enforced-in-ci) prescribes, plus a structure check for this repo's own conventions. The repo's own steering file is [CLAUDE.md](CLAUDE.md).
