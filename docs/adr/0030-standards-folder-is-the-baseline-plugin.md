# 0030 — Ship the standards folder as the baseline plugin, with its golden tasks

- **Status:** Accepted
- **Date:** 2027-01-01
- **Deciders:** Playbook maintainers (Stephen Morleys)
- **Unit of Work:** none; drafted in a project thread on 2027-01-01

## Context

[ADR 0023](0023-org-agent-baseline-managed-settings-and-plugin.md) decided that the reference skills ship as one plugin, `aidlc-baseline`, and left building it as a follow-up. Three things stood in the way:

- An installed plugin contains only its own folder. The skills link to templates in `standards/` and to playbook chapters, so a plugin holding only the skill folders would leave those links dead. `bolt-plan` and `tests-from-acs` cannot do their job without theirs.
- Several skills assumed Jira, a separate steering repo, or a connected observability server. A team without them had no instruction to follow.
- [ADR 0007](0007-steering-evals-gate-steering-changes.md) requires golden tasks for skills. The [steering evals](../../standards/steering-evals.md) described them, but none had been built and there was no runner. Claude Code now ships one, `claude plugin eval`.

## Decision

We will make `standards/` itself the `aidlc-baseline` plugin, list it in a marketplace file at the repo root, and keep the skills' golden tasks in `standards/evals/` in the format `claude plugin eval` runs.

- A skill may link only to files inside `standards/`. The structure check enforces it. Rules a skill needs from a chapter are written into the skill.
- Skills take a Unit of Work from a markdown file, a GitHub issue, a Jira issue, or the session, and ask when they cannot find it. Jira remains the playbook's recommended home for intent.
- The eval format replaces `expected.md` and `steers.txt`. What a golden task is, how many trials it gets, and when it gates do not change.

## Options considered

### Option A — `standards/` is the plugin  ← chosen

- Pros: one copy of every template; existing paths and links keep working; what is reviewed is what ships.
- Cons: the plugin carries templates no skill reads; links from standards to chapters are dead in an installed copy.

### Option B — Copy the templates into each skill folder

- Pros: each skill folder stands alone.
- Cons: two copies of each template, kept in step by a script.
- Rejected because: two copies of a template will disagree.

### Option C — A separate plugin repo

- Pros: ships only what the skills need; can have its own access and licence.
- Cons: a second repo and a sync step before there is a first user.
- Rejected for now: worth revisiting when the plugin is sold separately from the playbook.

## Consequences

- Positive: the skills install with two commands; a skill change can be tested before it merges.
- Negative: anyone who can install the plugin can read the whole repository, because the marketplace is this repo; changes to a template now need a plugin version bump; running the suite spends model usage, so it is run by hand and not in CI.
- Follow-ups: package the baseline hook and the reviewer subagent; choose a licence before distributing outside the organization.

## Revisit when

The plugin is sold or shared with people who should not see the playbook; or the vendor changes how plugins are packaged or evaluated.
