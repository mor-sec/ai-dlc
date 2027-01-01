---
owner: platform-enablement
audience: executive sponsors, engineering leaders, product owners
reviewed: 2027-01-01
review-cadence: quarterly
---

# AI Failure Reference

Why AI initiatives fail, what the published numbers do and do not say, and which part of this playbook is meant to stop each cause. Audience: sponsors deciding whether to fund a pilot, leaders running one, and anyone about to quote a failure rate. The practice is in [Chapter 12](../playbook/12-adoption-strategy.md#why-ai-initiatives-fail); this file holds the evidence, which dates quickly.

## What the numbers say

Most famous failure rates are estimates, forecasts, or interview findings. Check this table before putting one on a slide.

| Source | What it found | What it is | Do not say |
|---|---|---|---|
| [RAND, August 2024](https://www.rand.org/pubs/research_reports/RRA2680-1.html) | Five root causes, led by misunderstanding the problem to be solved | 65 interviews with data scientists and engineers. Its "more than 80 percent" failure rate is quoted from other people's estimates, and RAND warns that its sample may overstate leadership failures | "RAND measured an 80% failure rate" |
| [S&P Global, October 2025](https://www.spglobal.com/market-intelligence/en/news-insights/research/2025/10/generative-ai-shows-rapid-growth-but-yields-mixed-results) | Companies abandoning most of their AI initiatives before production rose from 17% to 42% | Survey. The summary page does not say which of its surveys produced the figure | "42% of AI projects fail" |
| [MIT NANDA, July 2025](https://mlq.ai/media/quarterly_decks/v0.1_State_of_AI_in_Business_2025_Report.pdf) (copy hosted by a third party) | 95% of organizations reported no return yet from generative AI; 5% had a custom or vendor tool in production | Interviews with 52 organizations, a survey of 153 leaders, and a review of public initiatives. Labelled preliminary, and "directionally accurate" in its own words | "95% of AI projects fail" |
| [Gartner, July 2024](https://www.gartner.com/en/newsroom/press-releases/2024-07-29-gartner-predicts-30-percent-of-generative-ai-projects-will-be-abandoned-after-proof-of-concept-by-end-of-2025) | At least 30% of generative AI projects abandoned after proof of concept by the end of 2025: poor data, weak risk controls, rising cost, unclear value | A forecast | "Gartner found" |
| [Gartner, June 2025](https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027) | Over 40% of agentic AI projects cancelled by the end of 2027: cost, unclear value, weak risk controls | A forecast | "40% of agent projects have failed" |
| [DORA, September 2025](https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report) | AI adoption goes with higher delivery throughput and with lower delivery stability | Survey of nearly 5,000 technology professionals. An association, not proof of cause | "AI makes delivery unstable" |

The first five are about AI projects in general, many of them models and business tools. Only DORA studies AI used to build software. The causes carry over well; the percentages do not.

## The causes, and what stops each one

The causes come from the sources above, except the last three rows, which are this playbook's own reading of how delivery with agents goes wrong. An early sign is something a sponsor can see within a month.

| Cause | Early sign | What stops it |
|---|---|---|
| **The wrong problem.** Nobody agreed what was to change, or for whom | Requirements still moving after the plan is approved | [Intent check](../playbook/01-ai-dlc-methodology.md#before-elaboration-the-intent-check), then Mob Elaboration |
| **Value never checked.** It shipped, and nobody went back to look | No Unit has a dated result | [Result check](../playbook/01-ai-dlc-methodology.md#after-release-the-result-check) |
| **Technology first.** The work exists to use AI | The intent names a model or a tool instead of an outcome | Intent check; [simplest pattern first](../playbook/13-building-ai-features.md#choose-the-simplest-pattern-that-works) |
| **Data missing or not permitted** | "We will get access later" | Data line of the intent check; [context classification](../playbook/06-security-shift-left.md#data-in-context-and-generated-code-ownership) |
| **Too hard for current models** | Demos work, the next twenty cases do not | A [prototype](../playbook/05-rapid-prototyping.md) with a written question; [eval sets](../playbook/13-building-ai-features.md#evals-are-the-test-suite) |
| **No foundation to deploy on** | Code finished, waiting weeks for a pipeline or an environment | Readiness section of the [pilot charter](pilot-charter-template.md) |
| **Stuck after the pilot** | A successful demo with no budget line for next quarter | Path-after-the-pilot section of the charter |
| **Cost grows without a limit** | The bill arrives before the explanation | Cost ceiling in the charter; [token efficiency reference](token-efficiency.md) |
| **Weak risk controls** | Security first hears of it at release | [Threat model in elaboration](../playbook/06-security-shift-left.md#inception-threat-modeling-as-elaboration); [risk-based gating](../playbook/07-devops-automation.md#risk-based-gating) |
| **Faster but less stable** | Change failure rate rises with throughput | Small Bolts, tests first, [mutation and integrity checks](test-review-checklist.md) |
| **Review cannot keep up** | Approvals within minutes of large diffs | [Review budget](../playbook/02-ways-of-working.md#sustainable-pace) |
| **Tools without a change in how people work** | High usage, flat lead time | [Enablement waves](../playbook/11-learning-paths.md#the-enablement-program-three-waves) |
| **People stop understanding the system** | Nobody can explain a diff without the agent | [Keeping skills](../playbook/11-learning-paths.md#keeping-skills-while-the-agent-codes) |

## Quarterly review

- Re-open each source and check that the finding still stands and the link still works. Replace forecasts whose date has passed with what happened.
- Look for a survey that separates software delivery with agents from AI projects in general.
- Compare the causes with the pilot's own abandoned Units. If a cause keeps appearing that is not in the table, add it and say where it came from.

Decision of record: [ADR 0031](../docs/adr/0031-check-the-intent-before-elaboration-and-the-result-after-release.md).
