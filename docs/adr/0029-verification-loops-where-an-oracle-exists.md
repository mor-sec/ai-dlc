# 0029 — Recommend verification loops where an independent oracle exists, with people reviewing every merge

- **Status:** Accepted
- **Date:** 2027-01-01
- **Deciders:** Playbook maintainers (Stephen Morleys)
- **Unit of Work:** none; drafted in a project thread on 2027-01-01

## Context

The maintainer asked for Anthropic's "software factory" to be worked into the playbook. Anthropic's own material does not appear to use that name. Commentators apply it to one Anthropic article, which describes agents porting a live API from Python to Rust. The sources and figures are in the [loop charter standard](../../standards/loop-charter-template.md#the-published-case).

The playbook already had most of the parts: an isolated place for agents to work, tests first, a human merge gate, the old system as the oracle, and lessons that become steering. It did not say how to connect them so that agents can iterate for weeks against production evidence. It also had a gap. The test-integrity check reads tests that exist on the base branch, so a test weakened while being ported arrives as a new file and passes.

[ADR 0026](0026-software-factory-for-maintaining-this-repo.md) limits the term "software factory" to this repo's maintenance tooling and says that recommending a loop to product pods needs its own ADR. This is that ADR.

## Decision

We will recommend verification loops to product pods for work that has an oracle independent of the code being written, and only under an approved loop charter.

- **Shape.** An inner loop of fast isolated checks, a human review, an outer loop of production evidence, and a memory step that turns corrections into rules ([Chapter 03](../../playbook/03-tooling-strategy.md#verification-loops)).
- **Merge gate unchanged.** People review and merge every change. [ADR 0014](0014-agent-autonomy-levels.md) stands: no level merges, and unattended agents author routine changes only.
- **Parallel run made specific.** [Chapter 10](../../playbook/10-legacy-modernization.md#running-old-and-new-side-by-side) now says what to compare, how to contain side effects, and how to keep restricted data out of difference records.
- **Ported tests are compared with their originals**, because the test-integrity check cannot see them.
- **Naming.** "Software factory" keeps its ADR 0026 meaning. The practice is called a verification loop.

The stop conditions and the limit on open PRs are our judgment, derived from the playbook's review-capacity rule. The source does not supply them.

## Options considered

### Option A — A verification-loop practice with a charter, human merge gate kept  ← chosen

- Pros: adds the missing connection without weakening a gate; the charter makes a weak oracle visible before money is spent.
- Cons: one more artifact; the main evidence is one vendor's account of its own project.

### Option B — Recommend this repo's `/factory` loop to product pods

- Pros: working tooling already exists.
- Cons: its approver is an agent, and its reviewers judge a change by reading it, with no independent oracle.
- Rejected because: it conflicts with ADR 0014, and it is a different practice from the one Anthropic describes.

### Option C — Add the case to Chapter 10 only

- Pros: smallest change; the case is a migration.
- Cons: the shape also fits work against a specification or a reference data set, which readers of Chapter 10 would not find.
- Rejected because: the loop is a way of running agents, and Chapter 03 owns that subject.

## Consequences

- Positive: long-running agent work gets an entry test, an owner, and a stop rule; weakened ported tests are caught.
- Negative: running two paths costs compute and engineering time; review capacity still limits throughput.
- Follow-ups: run one loop on a pilot modernization Unit and record its numbers in the standard; decide whether CI can compare ported assertions automatically.

## Revisit when

A pod has completed a loop under a charter, Anthropic publishes a method under the "software factory" name, or ADR 0014's ban on agent merges is reopened.
