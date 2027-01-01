---
owner: platform-enablement
audience: developers, engineering leaders
reviewed: 2027-01-01
review-cadence: quarterly
---

# Token Efficiency Reference

Where a development team's tokens go, which of them are wasted, and what to change. Audience: a Driver whose Bolt costs more than it should, a pod reading its showback, and leaders asked to explain the bill. The principles are in [Chapter 03](../playbook/03-tooling-strategy.md#where-tokens-are-wasted); this file holds the evidence and the vendor details, which date quickly.

The aim is less waste, not less use. Tokens spent on a plan that prevents a wrong build are cheap.

## Why agent work uses so many tokens

An agent works in turns, and each turn sends the whole conversation again: the instructions, every file read, every command's output, every failed attempt. Cost therefore grows with **how much is in the context** multiplied by **how many turns are taken**. A large log read early is paid for on every later turn.

Prompt caching makes the repeated part much cheaper, but not free, and the saving is lost when the cache expires or the session changes model. So nearly every fix below does one of three things: puts less in the context, takes fewer turns, or avoids the work.

## What the research shows

| Finding | Source | Limits |
|---|---|---|
| Automated review and refinement took 59% of tokens; first-draft coding took 9% | [Tokenomics study, 2026](https://arxiv.org/pdf/2601.14470) | Preprint: 30 small tasks, one multi-agent framework, one model. Evidence that agents reviewing agents can dominate cost, not a figure to expect |
| Input tokens, not output, make up most of the consumption | [Agent spending study, 2026](https://arxiv.org/abs/2604.22750) | Preprint: 500 benchmark tasks |
| The same task run four times typically cost twice as much in its dearest run as in its cheapest | Same study | A single expensive run is therefore weak evidence of a problem |
| Spending more on a task barely improved the chance of solving it | Same study | Supports stopping a run that is going badly |
| How hard people judged a task predicted its cost poorly | Same study | Supports measuring a pod's own work over estimating |
| One agent tool used 79% fewer tokens than another at similar accuracy | Same study | The tools around the model matter, not only the model |
| With an `AGENTS.md` file, runs finished faster (median 29%) and wrote less output (median 17%), but the median total token count did not fall | [AGENTS.md study, 2026](https://arxiv.org/pdf/2601.20404) | Workshop paper: 124 small changes, one agent. Correctness was not evaluated |

Vendor figures, published without a method: Anthropic puts the [average enterprise cost](https://code.claude.com/docs/en/costs) at about $13 per developer per active day, below $30 for 90% of users, and says agent teams use about seven times the tokens of a standard session when teammates run in plan mode.

## The waste patterns

Ordered by how much we expect each to matter to a pod. The order is our judgment, not a measurement; a pod's own [consolidation](consolidation-template.md) records should replace it.

| # | Pattern | How to recognise it | Fix |
|---|---|---|---|
| 1 | **Building the wrong thing** | Abandoned Bolts, reverted PRs, criteria edited after the plan was approved | [Intent check](../playbook/01-ai-dlc-methodology.md#before-elaboration-the-intent-check); plan approval |
| 2 | **Going round in circles** | The same test fails after several fixes | [Restart with what was learned](../playbook/03-tooling-strategy.md#session-hygiene) after two; the token tripwire |
| 3 | **Review without a limit** | Several agent reviewers on one diff, or round after round of small comments | One fresh-eyes review and at most [two rounds](../playbook/03-tooling-strategy.md#subagents-and-review) |
| 4 | **The endless session** | One session open all day across unrelated work | Fresh session per task |
| 5 | **Noisy commands** | Thousands of lines of passing tests, install logs, or raw JSON in the context | One quiet verify command in `CLAUDE.md` that prints failures only; filter or summarise the rest |
| 6 | **Searching in the main session** | Dozens of files read to answer one question | Explore in a subagent; name the files in the prompt when they are known |
| 7 | **Heavy standing context** | A long `CLAUDE.md`; servers and plugins connected but unused | Keep steering under 150 lines, move procedures into skills, disconnect what is not used |
| 8 | **Parallel agents by default** | Lanes finished and waiting for review | [Fan out](../playbook/02-ways-of-working.md#fan-out-inside-a-bolt) only when review keeps up |
| 9 | **Wrong model or effort** | The strongest model at high effort renaming variables; switching model mid-session | [Use-case table](model-selection.md#use-case-to-model), set before the session starts |
| 10 | **Agents doing a script's job** | A model formatting, counting, or polling for a status | A linter, a hook, or a script the agent runs once |
| 11 | **Scheduled runs nobody reads** | A nightly report with no reader | Every schedule has an owner and a [per-run cap](../playbook/03-tooling-strategy.md#agent-autonomy-levels); delete it after a month unread |
| 12 | **Spend nobody can see** | One bill, no breakdown | Tag usage with the pod and the [Unit's key](observability-stack.md#the-contract-opentelemetry) |

## The token tripwire

A tripwire tells the Driver to stop and look. It is not a quota, and reaching it is not a failure.

1. **Record first.** For at least ten Bolts, note the tokens each one used and its risk class. Set no tripwire yet.
2. **Set it at three times the pod's median** for Bolts of the same risk class. Equal runs of one task commonly differ by a factor of two, so a lower line would fire on ordinary variation. Three is our starting value; adjust it from the pod's own record.
3. **Write it in the [Bolt plan](bolt-plan-template.md)**, where it is one of the stop conditions.
4. **When it fires, find the pattern in the table above** before continuing. Then continue with the cause fixed, re-slice the Bolt, or stop.
5. **Record which it was** at consolidation.

Measure tokens in cost-weighted form, as the provider bills them. Cached input is so much cheaper than fresh input that a raw count makes a healthy long session look worse than a wasteful short one.

## A fifteen-minute check

For a pod whose spend has risen, in this order:

1. Compare tokens on [discarded work](metrics-reference.md#cost) with the total. If that share rose, the problem is elaboration or planning, and no session setting will fix it.
2. Take the most expensive Bolt of the week and read its record for patterns 2 and 3.
3. Open a fresh session in the main repo and look at what fills the context before any work starts (`/context` in Claude Code). That load is paid in every session.
4. Run the repo's verify command and count the lines it prints when everything passes.
5. List the scheduled runs, who reads each, and what each costs.

## False economies

- **A cheaper reviewer.** It misses what the generator got wrong, and the rework costs more ([Chapter 03](../playbook/03-tooling-strategy.md#match-the-tier-to-the-task)).
- **Skipping the plan or the tests.** Both are small next to the cost of building the wrong thing.
- **Quotas per person.** People stop using the agent where it helps, or hide the use. Spend is a pod's number, never a ranking ([metrics reference](metrics-reference.md)).
- **Cutting context the task needs.** An agent without the domain model guesses, and guesses are paid for twice.

## Vendor details that change (checked 2027-01-01)

- Claude Code loads the names of MCP tools at the start and their full definitions only when used, so an idle server costs less than it once did. Server instructions still load.
- Cached input is billed at about a tenth of the fresh price. The cache lasts an hour on a subscription and five minutes by default with an API key.
- Anthropic warns that changing the model or the effort level mid-session can discard the cache.

Sources: [managing costs](https://code.claude.com/docs/en/costs) and [getting more from sessions](https://claude.com/blog/maximizing-the-value-of-your-claude-code-sessions).

## Quarterly review

- Re-check the vendor details and figures against their sources.
- Reorder the waste patterns from the last quarter's consolidation records.
- Ask whether the tripwire fired usefully, and change the multiple if it did not.

Decision of record: [ADR 0032](../docs/adr/0032-cut-token-waste-with-a-tripwire-and-bounded-review.md).
