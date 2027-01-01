# 0033 — The unit-of-work skill drafts from an intent, and stops when the intent check fails

- **Status:** Proposed
- **Date:** 2027-01-01
- **Deciders:** Playbook maintainers
- **Unit of Work:** none; drafted in a project thread on 2027-01-01

## Context

The playbook listed a `jira-elaboration` skill as still to write, and [Appendix A](../../playbook/appendix-a-worked-example.md) used it as if it existed. Every other skill starts from a Unit of Work, so nothing helped with producing one. Two later decisions changed what it should do. [ADR 0030](0030-standards-folder-is-the-baseline-plugin.md) made skills independent of the tracker. [ADR 0031](0031-check-the-intent-before-elaboration-and-the-result-after-release.md) put an intent check before elaboration, decided by the product owner.

A complete-looking document gives a weak idea credibility it has not earned, so the skill needs a rule for when not to write one. In our trials the Opus tier declined a plainly weak idea without the skill as well. The rule makes that outcome expected and recorded instead of depending on the model.

## Decision

We will ship the skill as `unit-of-work`, and have it run the intent check before it writes any story.

- **It stops on two gaps:** no evidence that anyone has the problem, or no permission to use the data. It then writes the Intent section only and recommends questions, a prototype, or closing. The product owner can read the gap and tell it to go on.
- **Other gaps do not stop it.** A missing measure, target, date, owner, or stop condition is written as `not stated` with an open question. The skill never fills one in as fact.
- **One Unit per run.** An intent that exceeds three Bolts or one context is split; the first Unit is drafted and the rest are listed.
- **It drafts on stated assumptions.** At most five questions, each with a recommended answer marked `Assumed:`.
- **It leaves the threat model to `threat-model`,** and touches a tracker only when asked.

## Options considered

### Option A — Stop on the two gaps that waste the most work  ← chosen

- Pros: weak ideas meet resistance at the cheapest point; ordinary gaps do not block a useful draft.
- Cons: a user who wanted the full draft has to ask twice.

### Option B — Always draft, and list the gaps

- Pros: always gives the user what they asked for.
- Cons: the gaps sit below several pages of plausible stories.
- Rejected because: it defeats the intent check.

### Option C — Stop on any unanswered question

- Pros: strictest reading of ADR 0031.
- Cons: few intents arrive with a stop condition or a result date, so the skill would rarely draft anything.
- Rejected because: a skill that usually refuses is not used.

## Consequences

- Positive: the skills now cover the path from an idea to tested code; the intent check has a tool behind it.
- Negative: the product owner sees more questions before seeing stories.
- Follow-ups: try it on real intents from a pilot, since the golden tasks use short, invented ones.

## Revisit when

Product owners routinely tell the skill to go on past a stop, or pods report that Units reach elaboration with the wrong problem.
