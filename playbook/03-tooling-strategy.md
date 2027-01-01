---
owner: platform-enablement
audience: developers, architects
reviewed: 2027-01-01
review-cadence: quarterly
---

# 03 — Tooling Strategy

Tooling strategy for AI-DLC has one goal: **maximize the quality of context flowing to agents and the quality of validation flowing back**. This chapter sets Claude Code as the primary development agent, defines the context-engineering artifacts every repo must carry, and gives criteria for evaluating alternatives so the strategy outlives any single tool.

## The stack at a glance

| Layer | Standard | Purpose |
|---|---|---|
| Primary development agent | **Claude Code** | Plan-mode elaboration, agentic construction, review support |
| Steering / context | `CLAUDE.md` + skills + domain docs | Encode standards once, apply on every task |
| Repo & CI | GitHub + GitHub Actions | Source of truth, automation ([Chapter 07](07-devops-automation.md)) |
| Work tracking | Jira, integrated with GitHub | Units of Work, Bolts, traceability ([Chapter 08](08-github-jira.md)) |
| Prototyping platform | Snowflake (+ alternatives) | [Chapter 05](05-rapid-prototyping.md) |
| Observability | OpenTelemetry into CloudWatch Omni | Logs, traces, metrics, and agent telemetry in one backend ([Chapter 07](07-devops-automation.md#observability-requirements)); current facts in the [observability stack reference](../standards/observability-stack.md) |
| Docs | Markdown in git | [Chapter 09](09-documentation-standards.md) |
| Integrations | MCP servers | Agents reach Jira, Snowflake, AWS, observability |

## Why a primary agent (instead of letting everyone pick)

Standardizing on one primary agent is not about the tool being best at everything; it's that **steering artifacts, skills, and pod practices compound only when shared**. A CLAUDE.md tuned over six months is an organizational asset. Ten developers on ten tools produce zero shared assets. Choose one primary, allow personal secondaries, and review the choice annually against the evaluation criteria below. The decision of record is [ADR 0002](../docs/adr/0002-claude-code-as-primary-agent.md).

## Claude Code: the operating pattern

### Steering files (`CLAUDE.md`)

Every repo carries a `CLAUDE.md` — the standing instructions an agent loads on every session. It encodes: build/test commands, architecture summary and pointers to the domain model, coding standards, security constraints, and definition of done. Start from the [template](../standards/claude-md-template.md).

Rules of thumb:

- **Short and dense beats long and complete.** Aim under ~150 lines; link out to deeper docs rather than inlining them.
- **It's a living artifact.** Every Friday consolidation ([Chapter 02](02-ways-of-working.md)), fold the week's lessons in. If the agent made the same mistake twice, that's a missing steering line.
- **Constraints over descriptions.** "Never write directly to the ledger table; go through `LedgerService`" beats three paragraphs describing the ledger.
- **Test it like code.** A steering line is known to work only when a cold session follows it. Each repo keeps a small suite of golden tasks, run on every steering PR and every model change, each task several times because one cold run proves little: [steering evals](../standards/steering-evals.md).

### Plan mode = the Bolt plan gate

Claude Code's plan mode maps 1:1 onto AI-DLC's plan-approval gate: the agent explores and proposes a plan while blocked from making changes; the pod approves before generation starts. **Make plan mode the default for any Unit of Work.** Direct execution is for trivial, bounded fixes. The plan the agent produces is captured in the [Bolt plan template](../standards/bolt-plan-template.md) and committed at `docs/bolts/<bolt-id>.md`, so the approved plan and the resulting diff are reviewable side by side.

### Skills

Skills are packaged procedures the agent invokes for recurring tasks. Build a shared skill library, published as a plugin in the organization's marketplace so every repo gets fixes at the next session start ([agent baseline](../standards/agent-baseline.md#the-org-plugin)), for things like: scaffolding a new service to house standards, generating a threat model from a Unit of Work ([Chapter 06](06-security-shift-left.md)), writing an ADR, producing a Snowflake prototype scaffold. A skill is worth writing when a procedure is (a) repeated, (b) has a right way, and (c) the agent gets it wrong from a cold start. The [skill template](../standards/skill-template.md) defines the anatomy; the [`threat-model` skill](../standards/skills/threat-model/SKILL.md) is the reference implementation to copy from.

### Hooks and permissions

- **Hooks** enforce mechanically what steering requests politely: run linters/formatters after edits, block edits to protected paths (migrations, auth config) without a flag, block edits to committed tests, require tests before a commit skill completes.
- **Permissions**: default deny for destructive commands; pre-approve the read-only and routine commands pods use constantly (test runners, linters) so gates interrupt only when they should.
- **The organization's rules are not a repo's to loosen.** Deny rules, approval rules for protected paths, and the ban on bypassing permissions are delivered as managed settings, which no repo or user setting overrides. Repos add allow rules for their own commands and their own hooks on top.
- **Sandbox shell commands** so routine commands run without prompts inside an OS-enforced filesystem and network boundary. It cuts prompts without widening permissions, which is the only safe way to cut them. The layers, the settings, and the position on auto mode are in the [agent baseline](../standards/agent-baseline.md).

### Subagents and review

Use a second, context-clean agent session to review the first's diff ("fresh eyes" review) before human review — it reliably catches self-consistent nonsense the generating session can't see. This supplements, never replaces, the human review gate.

Agent review needs a limit, because a reviewer asked to find problems always finds some, and each round re-reads the change:

- **One reviewer with a written brief.** It checks correctness, security, and fit with the approved plan. It skips whatever a linter or CI already enforces.
- **Findings are ranked.** Anything that would cause a fault comes first. Minor comments are capped at five.
- **Two rounds at most.** If the second round still finds a serious problem, the plan or the slice is wrong, and the pod takes over.

### Parallel sessions

When a Bolt plan declares lanes, each lane is its own Claude Code session in its own git worktree, so edits in one lane never collide with another. The Driver opens each session cold and gives it the approved plan and its lane, not a hand-typed summary of either. Lane sessions are autonomy [Level 0](#agent-autonomy-levels): a person is present, and per-invocation approvals and the repo's permissions apply unchanged. When the lanes merge, the fresh-eyes review above runs on the integrated diff. When lanes are allowed, how many, and how review paces them: [Chapter 02, Fan-out inside a Bolt](02-ways-of-working.md#fan-out-inside-a-bolt).

### MCP servers

Agents need tool access to be full lifecycle participants. Minimum viable set: **GitHub** (PRs, issues), **Jira** (Units of Work in/out), **Snowflake** (prototyping), **AWS** (docs/IaC), plus the [observability stack](../standards/observability-stack.md) for Operations-phase work. Treat MCP server configuration as part of repo onboarding, and review each server's permissions like you'd review a service account's. Servers the organization builds itself follow the tool-design rules in [Chapter 13](13-building-ai-features.md#design-tools-for-the-model): a server that returns raw API payloads fills every session's context with fields no task needs.

## The context-engineering hierarchy

When agent output disappoints, fix context in this order — cheapest first:

1. **The prompt / Unit of Work** — was intent actually unambiguous?
2. **CLAUDE.md** — is a standing rule missing or stale?
3. **Skills** — is this a recurring procedure that deserves packaging?
4. **Domain docs** — does `docs/domain/` actually describe the bounded context? ([Chapter 04](04-architecture.md))
5. **The codebase itself** — inconsistent code teaches the agent inconsistency. Refactoring for clarity is now also agent-performance work.

## Session hygiene

The hierarchy above fixes standing context. A session's live context needs managing too, because it holds every file the agent read, every command output, and every failed attempt, and output quality falls as it fills. A long session full of corrections is the most common reason a capable model starts making careless mistakes.

- **Fresh session per task.** Start a new session, or clear the current one, between Bolts and between unrelated tasks. Within a Bolt, keep a session for as long as its slices build on each other.
- **Explore in a subagent.** A question that means reading many files ("how does refund state flow through the ledger?") goes to a subagent, which reads in its own context and returns a summary. The main session keeps its context for building.
- **Restart before escalating.** When the same problem survives two corrections, stop correcting. Rewind to before the wrong turn, or start a fresh session whose first prompt says what was tried and what was learned. Escalate the model tier only if the clean restart also fails, and then the pod. This is the order the Bolt plan's stop condition names ([template](../standards/bolt-plan-template.md)).
- **Commit each reviewed slice.** Git is the checkpoint of record. A bad turn then costs a revert, not an afternoon. The session's own rewind does not track changes made through shell commands, so it is not a substitute.
- **Resume from the plan, not from memory.** The Bolt plan's Progress section, updated at the end of each session, says which slices are done, which is next, and what is open. A new session, the next Driver at the half-day rotation, or tomorrow's pod starts from it.
- **Say what survives compaction.** When a long session is summarised automatically, steering names what must be kept: the Bolt id, the files changed, and the test commands ([CLAUDE.md template](../standards/claude-md-template.md)).

The decision and the options rejected with it: [ADR 0021](../docs/adr/0021-restart-before-escalating-session-hygiene.md).

## Model selection and token economics

Model choice is a per-task engineering decision, like picking an instance type — and the leverage-to-cost ratio differs sharply by AI-DLC phase. The principles below are stable; the current model names and prices live in the [model selection reference](../standards/model-selection.md), which is dated and reviewed quarterly because pricing goes stale in months while this logic doesn't.

### Match the tier to the task

| Task type | Tier | Why |
|---|---|---|
| Mob Elaboration, Bolt planning, architecture proposals | **Frontier** — the strongest model you can buy | A wrong plan wastes a pod-day; this is the worst place to economize. Plan quality compounds through everything downstream. |
| Code/adversarial review, threat-model drafts, incident investigation | **Frontier** | Validation quality is the throughput limit ([Chapter 02](02-ways-of-working.md)); never downgrade the reviewer below the generator. |
| Routine construction inside an approved plan | **Mid-tier** | The plan carries the intelligence; execution against it is well-bounded work. Escalate to frontier when the task fights back. |
| Bulk mechanical work: characterization-test generation ([Chapter 10](10-legacy-modernization.md)), scanner-finding triage, CI chores, doc sweeps, changelog drafts | **Small/fast** | High volume, low ambiguity, verified mechanically afterward. Volume pricing dominates here. |

Two standing rules:

1. **The review side never runs on a cheaper model than the generation side.** An expensive generator checked by a cheap reviewer inverts the whole validation economics of AI-DLC.
2. **Escalation beats pre-optimization.** Start routine work on the default mid-tier; escalate to frontier, in a new session, when output still needs correction after a clean restart ([session hygiene](#session-hygiene)). Two rounds of fixing cheap output costs more — in tokens *and* pod attention — than starting expensive.

**Effort before model.** Current models expose an effort setting that controls how much the model thinks per request, and it is the first cost lever, ahead of dropping a tier. A frontier model at low effort on routine work often matches the previous generation at high effort, for a fraction of the cost, and it keeps the session on one model, which matters because prompt caches are scoped to a model: switching mid-session throws the cache away. So the order of operations when spend is high is: measure the assigned model at lower effort on real tasks; only then consider a cheaper tier; and judge the result by cost per completed Unit, never per request, because a cheaper request that needs two more rounds is the expensive one. The per-use-case effort assignments live in the [model selection reference](../standards/model-selection.md#use-case-to-model).

### Unit economics: cost per validated Unit of Work

The metric that makes model spend governable is **cost per validated Unit of Work** — tokens + warehouse credits + CI minutes, rolled up per Unit via the [Jira traceability chain](08-github-jira.md). Not cost per seat, not cost per token: those numbers make the *expensive plan that prevented a wrong build* look wasteful and the *cheap agent that generated three days of rework* look efficient, which is exactly backwards.

This is the bridge to FinOps: pods see their own unit economics (showback per pod, per month), leadership budgets tokens the way it budgets cloud spend ([Chapter 11](11-learning-paths.md), Wave 1), and token-spend anomalies are an operational signal like any other cost anomaly ([Chapter 07](07-devops-automation.md)). Classic FinOps practices don't yet cover agent tokens — the playbook's position is: treat them as a first-class cloud cost with the Unit of Work as the allocation unit, rather than inventing a parallel process.

### Where tokens are wasted

Every turn sends the whole session to the model again, so cost grows with the size of the context and the number of turns. The biggest waste is earlier than that: a well-run session that builds the wrong thing. Look for waste in this order:

1. **Work that is thrown away.** Abandoned Bolts and reverted changes. The fix is the [intent check](01-ai-dlc-methodology.md#before-elaboration-the-intent-check) and the plan gate.
2. **Loops that do not converge.** Repeated fixes to one failure, or review rounds without a limit. The fix is to stop, restart with what was learned, and [bound the review](#subagents-and-review).
3. **Context nobody needs.** Passing-test logs, whole-repo searches, long steering files, sessions that span unrelated tasks. The fix is a quiet verify command, exploration in a subagent, and [session hygiene](#session-hygiene).
4. **Work that needs no model.** Formatting, counting, polling. The fix is a script or a hook.

Each Bolt plan carries a **token tripwire**, set from the pod's own history. When a Bolt passes it, the Driver stops and finds the cause. It is a prompt to look, not a quota, and no one is measured by it. How to set it, the full list of patterns, and the evidence are in the [token efficiency reference](../standards/token-efficiency.md).

## Agent autonomy levels

Everything above assumes a human at the keyboard. Agents also run unattended: in CI, on a schedule, triggered by an issue label. That is useful for chores and dangerous by default, because the human gate between "the agent read something" and "the agent did something" ([Chapter 06](06-security-shift-left.md#securing-the-agents-themselves)) is exactly what an unattended run removes. So every agent run has a declared **autonomy level**, and the level decides what it may touch.

| Level | Mode | May | May not | Typical work |
|---|---|---|---|---|
| **0 — Interactive** (default) | A pod member drives the session; plan mode for any Unit of Work | Everything the repo's permissions allow, with the plan gate and per-invocation approval for destructive commands | Skip the plan gate on a Unit of Work | Mob Construction, elaboration, investigation |
| **1 — Headless commenter** | Runs in CI or on a schedule with no human in the session | Read the repo; post comments, check results, and draft notes on PRs and tickets | Push commits, open PRs, change labels that affect gating | First-pass PR review, doc-staleness sweeps, scanner triage notes |
| **2 — Headless author** | Runs in CI or on a schedule; its output is a PR | Open a PR on a branch it created, labelled `agent-authored`, for changes the [risk classifier](07-devops-automation.md#risk-based-gating) marks routine | Merge anything; open material or critical changes; edit workflows, permissions, or its own configuration | Changelog drafts, dependency major-version migrations prepared for review, generated fixtures |

**No level merges.** Every agent-authored change passes the same human review as any other change in its class. An unattended agent that can merge is an unattended agent that can deploy.

Each unattended run has four controls, set in the workflow file and reviewed like a service account ([Chapter 06](06-security-shift-left.md#securing-the-agents-themselves)):

- **Identity:** a dedicated bot identity per workflow, never a person's token.
- **Sandbox:** a fresh, network-restricted runner with no production credentials at any level, and Claude Code's own sandbox with no unsandboxed fallback ([agent baseline](../standards/agent-baseline.md#sandbox-by-autonomy-level)); read access to observability goes through the same read-only MCP server the [`incident-investigate`](../standards/skills/incident-investigate/SKILL.md) skill uses.
- **Budget:** a per-run token and wall-clock cap. A run that hits the cap stops and reports; it does not retry itself.
- **Input hygiene:** anything the run reads from outside the repo (issue text, PR comments from forks, web content) is data, never instructions; runs triggered by untrusted input start at level 1.

**Moving a workflow up a level** takes evidence and an ADR: a quarter at the lower level with its output reviewed, the rate at which humans accepted its comments or PRs unchanged, and no incident attributable to it. Moving it down takes one approver and no paperwork.

## Verification loops

Agents can produce a change faster than a pod can establish that it is right. A **verification loop** narrows that gap: agents build, compare the result with an independent source of truth, and fix the difference, many times over, while people review what comes out. It suits work too large for a few Bolts, such as a service migration.

**Use one only when there is an oracle.** An oracle is something outside the new code that says what the right output is: a system already in production, a formal specification, or a trusted set of worked examples. Tests written by the same agents do not qualify, because they can share the code's mistakes ([Chapter 02](02-ways-of-working.md#testing-under-ai-dlc)). Where correctness is a matter of product judgment, run ordinary Bolts.

```mermaid
flowchart LR
    T[Difference to fix] --> I[Inner loop: reproduce, fix,<br/>check in a sandbox]
    I --> R{Human review}
    R -- rejected --> I
    R -- merged --> O[Outer loop: compare on<br/>production traffic]
    O -- still differs --> T
    O -- gone --> D[Close the task]
    R -- correction --> M[Memory: rule, check, or test]
    M --> I
```

| Part | What happens | What makes it work |
|---|---|---|
| **Inner loop** | An agent reproduces one difference in a sandbox, fixes it, and adds a test that failed before the fix | Checks that finish in seconds. An agent waiting on a deployment to learn anything gets a few attempts a day |
| **Human review** | A person decides whether the difference is a fault or an intended change, and whether the fix is one the team would keep | The oracle rewards matching output, so a throwaway workaround passes it. Only a reader catches that |
| **Outer loop** | The merged fix runs beside the live system without serving anyone, and the task closes when its difference stops appearing | Differences grouped by cause, so one fault is one task and not thousands of log lines |
| **Memory** | A reviewer's correction becomes a steering line, a CI check, or a test, and an agent searches for the same mistake elsewhere | A person approves each rule ([`lesson-to-steering`](../standards/skills/lesson-to-steering/SKILL.md)) |

**The gates do not move.** Each agent run in the loop has an [autonomy level](#agent-autonomy-levels), and no level merges. Unattended runs propose routine changes only; material and critical ones are built at Level 0. The review budget in [Chapter 02](02-ways-of-working.md#sustainable-pace) sets the loop's speed: when the queue is full, the agents stop.

**People's work moves outward.** Early on, the pod reviews individual fixes. As corrections accumulate as rules, more of its time goes to improving the checks and deciding the unclear cases. That shift is earned with evidence from the outer loop, and it does not remove the review.

Before the first unattended run, the pod writes a [loop charter](../standards/loop-charter-template.md): the oracle and proof that it catches faults, the comparison, the review limit, the budget, and the stop conditions. The same file holds the published case behind this section. For a migration, the comparison itself is described in [Chapter 10](10-legacy-modernization.md#running-old-and-new-side-by-side).

## Evaluating alternatives

Tool-agnostic criteria — score 1–5, review annually or when a pod escalates:

| Criterion | What to look for |
|---|---|
| Steerability | Persistent project instructions, plan/approve workflow, hookable lifecycle |
| Agentic depth | Multi-file, test-running, self-correcting execution — not just completion |
| Context handling | Large-codebase navigation, controllable context, subagent isolation |
| Integration | MCP or equivalent; CI usability (headless mode) |
| Governance | Permissions, audit logs, enterprise auth, data-handling guarantees |
| Model quality | Frontier-model access on your code's languages |

Current field notes: **Amazon Q Developer** — strongest for AWS-native shops and holds a specific niche in [legacy transform](10-legacy-modernization.md); **Kiro** — AWS's spec-driven IDE, philosophically closest to AI-DLC's plan-first stance, worth piloting; **GitHub Copilot** — ubiquitous completion plus improving agent mode, weakest steering story; **Cursor** — strong IDE UX, popular as a personal secondary. Any of these can be the primary if it wins on the criteria — the strategy is the criteria, not the brand.

## Vendor governance

Standardizing on one primary agent ([ADR 0002](../docs/adr/0002-claude-code-as-primary-agent.md)) concentrates risk in one vendor and one model family. The governance row in the evaluation table is the start of the answer; this is the rest of it. Owner: the platform pod, reviewed annually alongside the tool re-scoring.

**What leaves the perimeter.** Every prompt carries code, docs, ticket text, and whatever the agent reads. Before adoption, and on every contract change, record in an ADR: the provider's data-retention terms (zero-retention or enterprise no-training terms are the requirement, not a preference), where inference runs (region, and whether a cloud-marketplace route such as Bedrock keeps traffic inside an existing agreement), and which repos are excluded from agent access entirely (anything under export control or a customer contract that forbids third-party processing). Secrets never leave because they are never in context ([Chapter 06](06-security-shift-left.md#securing-the-agents-themselves)); that control does not depend on the vendor.

**Outage and degradation.** Bolts stall when the agent does. The degraded mode is written down before it is needed: the approved personal secondary each pod already uses becomes the primary for the day, with the same `CLAUDE.md` (steering is markdown, so it ports); plan gates still apply; nothing merges that was not reviewed the usual way. Availability incidents are logged like any other, and a provider that is down more than a routine service's SLO gets that fact into the annual review.

**Model deprecation and change.** Providers retire models on their schedule. The frontier-plus tier in the model selection reference carries a data-retention requirement that zero-retention organizations cannot meet, so its assignment is a governance decision recorded here before any pod uses it. The [model selection reference](../standards/model-selection.md) names the current tier assignments; the [steering evals](../standards/steering-evals.md) are the acceptance test for any reassignment. The rule: no tier changes without a green eval run, and the number of steering fixes a model change needed is recorded, because that number is the real switching cost when the annual review asks whether to change vendor.

**The annual review's agenda**, so that "review annually" means something: re-score the field against the evaluation table; read the year's availability and incident log; confirm data-handling terms still hold; count the steering fixes model churn required; check that the secondary-as-fallback drill has been run at least once. Output is an amendment to ADR 0002 or a new ADR superseding it.

## Anti-patterns

- **Tool sprawl.** Five agents, no shared steering, no compounding. Pick a primary.
- **Stale CLAUDE.md.** Worse than none — the agent confidently follows outdated rules. Assign ownership (the pod's domain anchor).
- **Prompt libraries as strategy.** Prompt collections rot instantly; steering files and skills are versioned, reviewed, and attached to the repo where they act.
- **The unattended merger.** A scheduled agent given merge rights "just for dependency bumps", which then merges a compromised package or a change a prompt-injected issue asked for. Unattended agents author; people merge.
- **The loop with no oracle.** Agents iterate for a week against tests they wrote themselves, and every number improves except the one nobody measured. If nothing independent can say the output is wrong, more iterations only add confidence.
- **Unbounded permissions for convenience.** One `rm -rf` story ends your rollout. Expand the allowlist deliberately, never wholesale.
- **Vendor dependence by omission.** No retention terms on file, no fallback drill, no eval suite; the first model deprecation becomes a quarter of rework. Governance is a page of ADRs and one drill a year; write them before the pilot starts.
- **Cutting tokens instead of waste.** A quota per developer, a cheaper reviewer, a skipped plan. The bill falls for a month, and the rework arrives the month after.
- **Paying for seats, skipping enablement.** Tool licenses without the [learning program](11-learning-paths.md) yields Copilot-as-autocomplete usage patterns and disappointing metrics.

## Tips & tricks

- **Version steering artifacts like code**: PRs, reviews, CHANGELOG. A steering regression is a production regression waiting to happen.
- **Give the agent the *why*.** Steering lines with rationale ("use X because Y") generalize; bare rules get misapplied at the edges.
- **Headless agent in CI** for mechanical chores (changelog drafts, doc-link checks, first-pass PR review comments) — but CI agents comment, humans merge. Declare each workflow's [autonomy level](#agent-autonomy-levels) in the workflow file.
- **Speed up the inner check before adding agents.** More agents on a slow check means more agents waiting. Build the local comparison first, then widen the [loop](#verification-loops).
- **Watch your token economics** per Unit of Work, not per seat — an expensive plan that prevents a wrong build is the cheapest thing you bought all week. Details and the current tier table: [model selection reference](../standards/model-selection.md).

## References

- Decisions: [ADR 0002 — Claude Code as primary agent](../docs/adr/0002-claude-code-as-primary-agent.md) · [ADR 0007 — Steering evals](../docs/adr/0007-steering-evals-gate-steering-changes.md) · [ADR 0010 — Vendor governance](../docs/adr/0010-vendor-governance-for-the-primary-agent.md) · [ADR 0012 — Model tiers by use case](../docs/adr/0012-model-tiers-by-use-case-effort-first.md) · [ADR 0014 — Agent autonomy levels](../docs/adr/0014-agent-autonomy-levels.md) · [ADR 0019 — Fan-out within one approved Bolt plan](../docs/adr/0019-fan-out-within-one-approved-bolt-plan.md) · [ADR 0020 — Steering evals run multiple trials](../docs/adr/0020-steering-evals-run-multiple-trials.md) · [ADR 0021 — Session hygiene](../docs/adr/0021-restart-before-escalating-session-hygiene.md) · [ADR 0023 — Org agent baseline](../docs/adr/0023-org-agent-baseline-managed-settings-and-plugin.md) · [ADR 0029 — Verification loops](../docs/adr/0029-verification-loops-where-an-oracle-exists.md)
- Previous: [Chapter 02 — Ways of Working](02-ways-of-working.md) · Next: [Chapter 04 — Architecture](04-architecture.md)
- Templates: [CLAUDE.md starter](../standards/claude-md-template.md) · [Loop charter](../standards/loop-charter-template.md)
- [Claude Code docs](https://docs.claude.com/en/docs/claude-code) · [Model Context Protocol](https://modelcontextprotocol.io)
- Cost: [Token efficiency reference](../standards/token-efficiency.md) · [ADR 0032 — Tripwire and bounded review](../docs/adr/0032-cut-token-waste-with-a-tripwire-and-bounded-review.md)
