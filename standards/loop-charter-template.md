---
owner: platform-enablement
audience: developers, architects, approvers
reviewed: 2027-01-01
review-cadence: quarterly
---

# Loop Charter Template

The agreement a pod approves before agents run a [verification loop](../playbook/03-tooling-strategy.md#verification-loops): what counts as correct, how a difference is reported, where a person reviews, and when the loop stops. Audience: the pod that writes it, the security engineer who checks its data handling, and the approver who signs it. The published case behind the practice, with its dates and numbers, follows the template.

Where it lives: `docs/loops/<slug>.md` in the repo the loop changes, merged by PR before the first unattended run. The **oracle** and **stop conditions** sections matter most. A loop with a weak oracle produces confident wrong code faster than a person can read it.

---

```markdown
# Loop charter: <short name>

- Unit of Work: <Jira key>
- Owner: <named person who can stop the loop>
- Autonomy level of each agent run: <0, 1 or 2, per playbook chapter 03>
- Risk class of the changes it may propose: <routine | material | critical>
- Status: Draft | Approved | Running | Stopped | Closed

## Oracle

- What decides that an output is correct: <running system | specification | example set>
- What it cannot tell us: <maintainability, intent, cases it never sees>
- Is it changing while the loop runs? <no | yes, and changes are mirrored by ...>
- Proof that it catches faults: <broken version it was run against, and the result>

## Comparison

- Points compared: <each stage, in order, not only the final output>
- Match rule: <exact | tolerance, with the reason for each tolerance>
- Side effects held to one execution: <charges, emails, writes, and how>
- What a difference record holds: <stage, field, position, lengths; never the content
  when it is restricted data>
- How records are grouped, so that one fault becomes one task: <key>

## Inner loop (fast, isolated)

- Environment: <sandbox, no production credentials, network policy>
- Checks the agent runs, and how long they take: <command: seconds>
- Known gaps between these checks and production: <list>
- Every fix adds a test that fails on the old code: <where it is stored>

## Review (people)

- Who reviews: <names or rotation>
- The question they answer: is this difference a fault or an intended change, and is
  this fix one we would keep?
- Open PRs allowed at once: <number the reviewers can read properly>

## Outer loop (production evidence)

- Traffic compared: <share, and how it is sampled>
- Who receives the new path's output: nobody, until <exit criteria>
- A task closes when: <its difference is absent for how long, over how much traffic>
- A task reopens when: the difference comes back

## Memory

- Where a correction is recorded: <steering line | lint or CI check | test>
- Who approves a new rule: <named person>
- After each correction, search for the same mistake elsewhere: <how>

## Budget and stop conditions

- Tokens and compute: <per run, per week, including the cost of running both paths>
- Stop the loop when:
  - the same difference returns after being closed twice
  - the match rate falls and the cause is not known within <time>
  - a fix would need to change the oracle, a tolerance, or an existing test
  - the review queue is full
  - the budget is spent

## Exit criteria

- Match rate: <threshold> over <period and volume>, every remaining difference explained
- Cutover: <deployment gate and named approver>; rollback: <one command or routing change>

## Approval

| Role | Name | Date |
|---|---|---|
| Pod | | |
| Security | | |
| Named approver (material or critical) | | |
```

---

## The published case

Facts here are Anthropic's own account, read on 2027-01-01. They describe one company's migration and have not been independently checked.

**Source.** [Migrating our Messages API to Rust](https://www.anthropic.com/research/migrating-api-to-rust), Anthropic, 2026-11-25. Agents ported the service behind Anthropic's main API from Python to Rust while the Python version kept serving customers and kept changing.

**The name.** Commentators call this setup a "software factory" ([one example](https://www.mindstudio.ai/blog/anthropic-ai-software-factory-claude-code)). Anthropic's article does not use the phrase, and we found no Anthropic publication that does. This playbook calls the practice a verification loop and keeps [software factory](../GLOSSARY.md#software-factory) for the tooling that maintains this repo.

| What was reported | What we take from it |
|---|---|
| In April 2026 the port passed about 98% of its tests, while about 24% of inputs matched on production traffic | A test pass rate is not evidence of parity |
| An audit of the ported tests found more than 100 weakened assertions | Ported tests need their own check ([test review checklist](test-review-checklist.md#when-tests-are-ported)) |
| The input match rate fell to 6.5% in May before it reached 99.6% | Progress is not steady; agree the response to a falling rate beforehand |
| The model ran once per request and its output was replayed to the new code | Side effects and randomness are held constant, so differences are real |
| Customer content was not read; records held where a difference was, not what it said | Production comparison can respect data rules |
| Local input checks took under a second; production evidence took hours or days | The two loops need separate designs |
| An engineer rejected a fix that matched the output but was throwaway code | The oracle cannot judge quality; people do |
| About 60 team review comments were turned into proposed rules, which an engineer edited and approved | Corrections become rules through review |
| CPU per request fell about 70% and median time to first token about 20% | The result for that service, not a forecast for yours |

**What the article leaves out.** It gives no cost for running both paths, no canary percentages, and no rollback triggers. The charter asks for all three because a pod needs them.

**A related guide.** Anthropic's [guide to large code migrations](https://claude.com/resources/articles/ai-code-migration) (2026-07-16) recommends running the judge against deliberately broken code before trusting it, and puts the cost of a large migration at tens to hundreds of thousands of dollars or more. The charter's "proof that it catches faults" line comes from the first point.

## Quarterly review

Re-read both sources for corrections, add any loop the organization has run with its own numbers, and remove a charter field that no pod has used. The decision behind the practice: [ADR 0029](../docs/adr/0029-verification-loops-where-an-oracle-exists.md).
