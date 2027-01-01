# 0032 — Cut token waste with a tripwire and bounded agent review, not quotas

- **Status:** Accepted
- **Date:** 2027-01-01
- **Deciders:** Playbook maintainers (Stephen Morleys)
- **Unit of Work:** none; drafted in a project thread on 2027-01-01

## Context

The playbook measures cost per validated Unit of Work and alerts on daily spikes. It did not say what causes waste, and a daily alert arrives after the money is spent. Some causes were covered under other headings, such as [session hygiene](../../playbook/03-tooling-strategy.md#session-hygiene) and model tiers. Others were missing: unlimited agent review, noisy command output, and the cost of work that is thrown away.

The evidence is in the [token efficiency reference](../../standards/token-efficiency.md). Three findings shaped this decision. In one small study, agents reviewing and refining each other's work used most of the tokens. Equal runs of the same task commonly differ by a factor of two. Spending more on a task barely improves the chance of solving it.

## Decision

We will make waste visible and stop runs that are going badly, without rationing use.

- **A token tripwire** in the Bolt plan, set from the pod's own history. Passing it is a stop condition.
- **Bounded agent review:** one fresh-eyes reviewer, at most two rounds, and a cap on minor comments.
- **One quiet verify command** per repo, named in `CLAUDE.md`.
- **Discarded work is measured** as a share of tokens, because the largest saving is not building the wrong thing.

The rule against per-person caps and per-prompt quotas stands.

## Options considered

### Option A — Tripwire, bounded review, and a waste reference  ← chosen

- Pros: acts during the Bolt; points at causes; keeps judgment with the pod.
- Cons: needs about ten recorded Bolts before the tripwire exists; the multiple of three is our starting guess.

### Option B — Hard token quotas per developer or per Bolt

- Pros: predictable spend.
- Cons: normal variation would trip it; it punishes the hard work that deserves the tokens.
- Rejected because: it contradicts the [metrics rules](../../standards/metrics-reference.md), which never target individuals.

### Option C — Move work to cheaper models

- Pros: immediate saving per token.
- Cons: does nothing about repeated turns, noise, or discarded work.
- Rejected because: tier choice is already governed by [ADR 0012](0012-model-tiers-by-use-case-effort-first.md), and it is not where the waste is.

## Consequences

- Positive: a runaway Bolt is caught the same hour; the showback conversation is about causes.
- Negative: two rounds of review will sometimes leave a minor issue for the human reviewer.
- Follow-ups: record token use for the first ten pilot Bolts; add a golden task that checks the agent reports failing output only.

## Revisit when

The tripwire fires on more than one Bolt in five, escaped defects rise after review is bounded, or a larger study contradicts the evidence.
