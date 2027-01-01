# 0031 — Check the intent before elaboration and the result after release

- **Status:** Accepted
- **Date:** 2027-01-01
- **Deciders:** Playbook maintainers (Stephen Morleys)
- **Unit of Work:** none; drafted in a project thread on 2027-01-01

## Context

The maintainer asked why AI projects fail and what the playbook should change as a result. The evidence is in the [AI failure reference](../../standards/ai-failure-reference.md). The most cited causes are a misunderstood problem, unclear value, and data that is missing. They act before any code is written or after it ships.

The playbook's gates sit between those two points. Mob Elaboration asks how to state an idea well, not whether it deserves a room of people. The [Unit of Work template](../../standards/unit-of-work-template.md) has a "Success looks like" line, and nothing in the method ever reads it again: the Definition of Done ends at deploy. Chapter 01 says operational insight feeds the next Inception and does not say how. The pilot charter does not ask whether the team can deploy, or what happens if the pilot works.

Anthropic's [AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook) treats intent as a recorded artifact that people accept or close, and lets a breached production threshold write the next one. Both ideas fit here.

## Decision

We will put a short check at each end of the lifecycle, and let production signals draft new intents.

- **Intent check.** The product owner answers five questions before an idea enters Mob Elaboration, and may close it there.
- **Result check.** Each Unit names a measure, a date, and an owner. On that date the owner records met, not met, or unknown, and the pod keeps, changes, or removes what it built.
- **Signals draft, people decide.** Fixed thresholds detect; an agent investigates read-only and drafts an intent; the product owner accepts or closes it ([Chapter 07](../../playbook/07-devops-automation.md#from-a-production-signal-to-the-next-unit)).
- **Charter additions.** Readiness before the pilot, a cost ceiling, and the path after it.

## Options considered

### Option A — Two light checks around the existing gates  ← chosen

- Pros: covers the causes the gates miss; both checks take minutes and use the existing template.
- Cons: one more thing for the product owner; result checks fall due after attention has moved on.

### Option B — A full business case for every Unit

- Pros: thorough.
- Cons: takes longer than many Bolts.
- Rejected because: it rebuilds the slow front end that AI-DLC replaced.

### Option C — Adopt the article's file chain of intent, spec, and plan

- Pros: each stage has its own file in git, and automation can pass work along.
- Cons: the Unit of Work already holds intent and specification together, so the same content would live twice.
- Rejected because: the useful part is the decision about the intent, not a new file.

## Consequences

- Positive: weak ideas stop before they cost a session; the organization learns which Units were worth building; a sponsor has results to show.
- Negative: results will sometimes be embarrassing. They are never used to judge individuals.
- Follow-ups: run both checks in a pilot and record how many intents are closed and how many results are met.

## Revisit when

After a quarter of use, if the intent check has closed nothing, or if fewer than half the due result checks were done.
