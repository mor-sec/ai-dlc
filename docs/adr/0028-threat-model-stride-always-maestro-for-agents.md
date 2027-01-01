# 0028 — Run STRIDE on every Unit and add an agentic pass based on MAESTRO when the Unit has an agent

- **Status:** Accepted
- **Date:** 2026-12-28
- **Deciders:** Playbook maintainers (Stephen Morleys)
- **Unit of Work:** none; drafted in a project thread on 2026-12-28

## Context

The [`threat-model` skill](../../standards/skills/threat-model/SKILL.md) runs a STRIDE-style pass on every Unit of Work. [Chapter 13](../../playbook/13-building-ai-features.md#untrusted-input-and-output-in-user-flows) asks for AI abuse cases on any Unit with a model in it, and [Chapter 06](../../playbook/06-security-shift-left.md#securing-the-agents-themselves) treats development agents and MCP servers as a privilege surface, but the skill had no steps for either. Agent failures often cross components: text in a ticket steers a model, which calls a tool, which acts with credentials the ticket's author never had. Nothing in the skill asked for that chain to be traced, or recorded which parts of the agent had been checked.

MAESTRO, published by the Cloud Security Alliance in 2025, breaks an agentic system into seven layers and adds a step for threats that cross them. Its author presents it as an addition to STRIDE's coverage. The evidence, its limits, and the licence terms are in the [threat modeling reference](../../standards/threat-modeling-reference.md).

## Decision

We will keep one `threat-model` skill that runs STRIDE on every Unit and adds a second, agentic pass based on MAESTRO when the Unit contains or configures an agent.

- **Trigger.** The agentic pass runs when a Unit adds or changes a model that calls tools, an MCP server, retrieved or remembered content, agent-to-agent messages, or a development agent's steering, skills, hooks, permissions, or CI jobs. This threshold is our judgment; no verified source supplies one.
- **Structure.** Shostack's Four Question Framework frames the steps. Every layer gets a recorded result, and the cross-layer step is never skipped.
- **Evidence per threat.** An abuse case names an entry point, a path, and an asset found in the inputs. What the inputs do not say is an open question.
- **Rating.** Impact and likelihood are high, medium, or low, ordered by impact. No numeric score. The agent never drops a high-impact threat on its own.
- **Escalation.** A Unit in which an agent can write, spend, send, or delete without a person confirming now escalates to a security engineer, alongside authN/authZ, money movement, PII, and cryptography.
- **Budget.** Ten minutes and 2 to 5 abuse cases as before; the agentic pass adds up to ten minutes and 5 cases.
- **Naming.** The stage is called the "agentic pass", with MAESTRO credited as its source, because CSA's terms restrict use of its marks and text in other products.

A [cold trial](../../standards/threat-modeling-reference.md#trial-of-the-skill) on one agentic Unit found that the old skill already caught the most serious threats. The agentic pass added a complete layer record, an audit-trail threat, and explicit supply-chain unknowns, at the cost of a longer summary.

## Options considered

### Option A — One skill, STRIDE always, agentic pass on a trigger  ← chosen

- Pros: ordinary Units cost what they cost today; one description for the agent to match; the trigger decision is written down where a reviewer can challenge it.
- Cons: the skill now spans three files; the trigger can be misjudged.

### Option B — A separate `maestro` skill

- Pros: each file stays small; either can change alone.
- Cons: two skills match the same task, so an agent may run one and miss the other; the Unit of Work gets two threat summaries to reconcile.
- Rejected because: choosing between them is exactly the decision the pod needs made and recorded.

### Option C — MAESTRO on every Unit

- Pros: nothing to decide.
- Cons: most layers do not apply to a Unit with no agent, and empty sections train people to skim.
- Rejected because: it spends the ten-minute budget on "not applicable".

### Option D — STRIDE only, with extra AI prompts

- Pros: smallest change.
- Cons: no layer-by-layer record of what was checked and no required cross-layer step.
- Rejected because: a reviewer cannot tell a clean result from an unasked question.

## Consequences

- Positive: Units with agents get a repeatable pass; changes to our own agents' steering and MCP servers are threat-modeled for the first time; a reviewer can see which layers were checked and which are unknown.
- Negative: longer elaboration for agentic Units; more Units reach a security engineer; a dated dependency on an external framework.
- Follow-ups: build the two new golden tasks in the [steering evals](../../standards/steering-evals.md) as fixtures; have counsel confirm the licence terms before the playbook is sold; re-check the worksheet when MAESTRO version 2 ships.

## Revisit when

MAESTRO version 2 changes the layers; two consecutive quarters show the agentic pass producing no abuse case that STRIDE had not already found; or security engineers report that the new escalation rule is flooding them.
