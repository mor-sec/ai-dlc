---
owner: platform-enablement
audience: developers and platform engineers installing the AI-DLC skills
reviewed: 2027-01-01
review-cadence: quarterly
---

# AI-DLC Baseline Plugin

How to install the AI-DLC skills in Claude Code. Audience: a developer trying them in one repo, and a platform engineer shipping them to a team. This folder is both the playbook's standards and the plugin: the skills in [`skills/`](skills/README.md) read the templates beside this file, so both travel together.

## Install

You need read access to this repository. In Claude Code:

```text
/plugin marketplace add mor-sec/ai-dlc
/plugin install aidlc-baseline@ai-dlc
```

Then ask for the work in your own words ("write the plan for docs/units/PAY-512.md"), or name a skill, such as `/aidlc-baseline:bolt-plan`.

## What the skills need from your repo

- **A business intent** for `unit-of-work`: a sentence, a ticket, or notes. The other skills start from its output.
- **A Unit of Work** in a markdown file, a GitHub issue, a Jira issue, or the session. The [template](unit-of-work-template.md) shows its shape.
- **A `CLAUDE.md`** with the test command, the layout, and a security section naming the controls that exist ([template](claude-md-template.md)).
- **Domain docs**, if you have them, under `docs/domain/<context>/`. A skill says what it could not find.

Links from these standards to the playbook chapters work in the repository and not in an installed copy. The skills do not depend on them.

## Changing a skill

Bump `version` in `.claude-plugin/plugin.json`, or installed copies will not update. Run the [golden tasks](steering-evals.md#starter-golden-tasks) for the skill. The decision behind this layout: [ADR 0030](../docs/adr/0030-standards-folder-is-the-baseline-plugin.md).
