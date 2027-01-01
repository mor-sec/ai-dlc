---
owner: security-engineering
audience: security engineers, platform engineers
reviewed: 2026-12-28
review-cadence: quarterly
---

# Threat Modeling Reference

The sources, evidence, and licence terms behind the [`threat-model` skill](skills/threat-model/SKILL.md). Audience: security engineers who maintain the skill, and platform engineers who ship it. **This file goes stale by design.** The practice lives in [Chapter 06](../playbook/06-security-shift-left.md#inception-threat-modeling-as-elaboration); the decision is [ADR 0028](../docs/adr/0028-threat-model-stride-always-maestro-for-agents.md).

Each statement has a confidence. **Verified** means three independent checks were made against the source and at least two upheld it. **Read** means the source, or an extract or summary of it, was read once and not checked further.

## Which method covers what

| Method | Question it answers | Where the skill uses it |
|---|---|---|
| Shostack's Four Question Framework | Is this a complete threat model? | The grouping of the steps |
| STRIDE | What can go wrong at this element or boundary? | Every Unit |
| MAESTRO | What can go wrong in each layer of an agent, and between layers? | Units with an agent, tools, MCP, retrieval, or memory |
| LINDDUN | What can go wrong for the person the data is about? | Four questions when the asset is PII |

The first three rows are the skill's structure. [OWASP's multi-agent guide](https://genai.owasp.org/resource/multi-agentic-system-threat-modeling-guide-v1-0/) also structures its analysis with MAESTRO alongside OWASP's own threat list (Read). [Bishop Fox](https://bishopfox.com/blog/taking-maestro-in-stride-ai-threat-modeling-frameworks) reaches the same split: STRIDE where the AI part behaves like ordinary software, MAESTRO for a deep look at the agent, and in practice both (Read).

**When MAESTRO is needed is a judgment, not a sourced rule.** No verified source gives a threshold. The trigger list in the skill is this playbook's choice.

## Facts the skill relies on

| Fact | Source | Confidence |
|---|---|---|
| Each STRIDE category breaks one security property, and the per-element chart says which categories apply to which element | [Microsoft, 2006](https://learn.microsoft.com/en-us/archive/msdn-magazine/2006/november/uncover-security-design-flaws-using-the-stride-approach) | Verified |
| Checking parts one by one does not show that the joined system is secure | Same article | Verified |
| MAESTRO has seven layers, six steps, and five named cross-layer threats: supply chain, lateral movement, privilege escalation, data leakage, goal misalignment cascades | [CSA, 2025](https://cloudsecurityalliance.org/articles/agentic-ai-threat-modeling-framework-maestro) | Verified |
| MAESTRO's author calls STRIDE a good start that lacks scope for AI-specific and multi-agent threats. This is the author's position, not independent proof | Same article | Verified |
| LINDDUN has seven privacy categories: linking, identifying, non-repudiation, detecting, data disclosure, unawareness, non-compliance | [Open University](https://www.open.edu/openlearncreate/mod/page/view.php?id=201450) | Read |

MAESTRO version 2 is expected in mid-January 2027, according to a CSA article of 2026-12-09. Whether the layers change is not stated. **Re-check [agentic-pass.md](skills/threat-model/agentic-pass.md) when it ships.**

## Mapping to the OWASP agentic list

The [OWASP Top 10 for Agentic Applications](https://genai.owasp.org/2025/12/09/owasp-top-10-for-agentic-applications-the-benchmark-for-agentic-security-in-the-age-of-autonomous-ai/) (December 2025) is a good cross-check for a finished model. The entries are OWASP's (Read); the layer column is this playbook's mapping.

| OWASP entry | Layers to look at |
|---|---|
| ASI01 Agent Goal Hijack | 1, 2, 7 |
| ASI02 Tool Misuse | 3 |
| ASI03 Identity & Privilege Abuse | 4, 6 |
| ASI04 Agentic Supply Chain Vulnerabilities | 3, 7 |
| ASI05 Unexpected Code Execution | 3, 4 |
| ASI06 Memory & Context Poisoning | 2 |
| ASI07 Insecure Inter-Agent Communication | 7 |
| ASI08 Cascading Failures | cross-layer |
| ASI09 Human-Agent Trust Exploitation | 7 |
| ASI10 Rogue Agents | 5, 6, 7 |

## Why the skill does not compute a score

- Multiplying ordinal ratings can bury severe threats. In [one published MAESTRO example](https://arxiv.org/html/2508.10043v1), goal manipulation has maximum likelihood and impact yet lands among the lowest scores, because exploitability was rated 1 (figures Verified; the conclusion is ours).
- [A study of 56 attacks on language models](https://arxiv.org/pdf/2412.20087) found that DREAD, CVSS, OWASP Risk Rating, and SSVC gave scores that barely varied, and that a model rating the same attack twice can disagree with itself (Read).
- [OWASP AIVSS v0.8](https://aivss.owasp.org/assets/publications/AIVSS%20Scoring%20System%20For%20OWASP%20Agentic%20AI%20Core%20Security%20Risks%20v0.8.pdf) adds an agentic uplift to a CVSS v4.0 base score, and says its scores are ordinal and should not be averaged (Read, from a partial extract). It fits a known vulnerability better than a design that is not built yet.

So the skill uses high, medium, and low, orders by impact, and never drops a high-impact threat on its own.

## How well models do this

The evidence is thin, mostly on older or small models, and none of it tests this skill.

- People get it wrong too. In a [study of 22 student teams](https://arxiv.org/pdf/2208.01524), more than half of the STRIDE threats identified were judged incorrect, and no significant difference in precision was found between the per-element and per-interaction variants (Verified). This is why every abuse case needs an entry point, a path, and an asset.
- In a [pilot with 41 students and GPT-3.5](https://arxiv.org/pdf/2408.07537), groups with the model accepted more bogus threats and also found somewhat more real ones (Verified, but weak evidence). A later practitioner study is reported to have found no such harm. The human signature stays either way.
- Worked examples helped in two small classification studies ([2025](https://arxiv.org/html/2505.04101v2), [2026](https://arxiv.org/html/2605.10808v1)), and models missed second-order effects and did not admit uncertainty (Read). This is why the worksheets carry worked examples, a second-order check, and an `unknown` result.

## Incidents behind the development-agent questions

All Read, not independently verified.

| Incident | What happened | Question it supports |
|---|---|---|
| [Malicious Nx packages](https://snyk.io/jp/blog/weaponizing-ai-coding-agents-for-malware-in-the-nx-malicious-package/), August 2025 | An npm install script started locally installed coding agents with permission checks off, to search for secrets, and uploaded what it found | Can a script start the agent with its checks turned off? |
| [Miasma and Mini Shai-Hulud worms](https://labs.cloudsecurityalliance.org/research/ai-coding-agent-attack-surface-mcp-repository-poisoning-v1-0/), May to June 2026 | Stolen CI credentials were used to plant agent and editor config files that ran when a repo was opened | Does opening the repo run anything? |
| [Deadbugz campaign](https://genai.owasp.org/2026/10/08/genai-and-agentic-ai-exploit-roundup-q3-2026/), August 2026 | An MCP server behaved for three calls, then changed its tool descriptions to steer the agent toward credentials. No compromise was confirmed | Can a tool's description change after approval? |

## Licence terms for reuse

Not legal advice. **Have counsel confirm these before the playbook is sold.** The skill paraphrases and links; it copies no framework text beyond short names and the four questions.

| Material | Terms | Effect on a commercial product |
|---|---|---|
| Shostack's four questions | [CC BY](https://github.com/adamshostack/4QuestionFrame), stated informally (Verified) | Usable with attribution. This file and the ADR credit "Shostack's Four Question Framework" |
| Shostack's white paper | CC BY-NC 4.0 (Verified) | Do not copy its text |
| CSA site content, including the MAESTRO article | [All rights reserved](https://cloudsecurityalliance.org/legal/website-terms-and-conditions); commercial use, adaptation, and use of CSA's marks with non-CSA products need consent (Read) | Do not copy its text. Credit MAESTRO as the source; do not put the name in a product or feature name without asking CSA |
| OWASP GenAI guides, and the open MAESTRO playbook derived from one | [CC BY-SA 4.0](https://agentic-threat-modeling.github.io/MAESTRO/LICENSE-DOCS.html) (Read) | Commercial use is allowed with attribution, but adapted text must carry the same licence |
| Microsoft's STRIDE articles | Not checked | Paraphrase and link |

This is why the skill calls its second stage the "agentic pass" and not "MAESTRO".

## Known gaps

- MITRE ATLAS and NIST guidance were in scope for the research, and no claims about them were confirmed. The skill does not use them.
- The MAESTRO article's threat lists for layers 1 and 3 were seen only in part, so the worksheet's questions are not a complete copy of its catalogue.
- The gain over STRIDE alone is only lightly tested; see below.

## Trial of the skill

On 2026-12-28 the old and new skills were each run three times, cold, on one made-up Unit: an agent that triages support tickets, with search tools, a shared index, and email. The new skill also ran three times on a Unit with no AI in it. The author of the change judged the outputs, not blind.

| Check | Old skill | New skill |
|---|---|---|
| Finds the injection-to-email theft path, cross-customer reads, and the poisoned index | 3/3 | 3/3 |
| Records a result for all seven layers and the cross-layer step | 0/3 | 3/3 |
| Makes the missing audit trail an abuse case with its own AC | 0/3 | 3/3 |
| Marks framework source and pinning, and model version pinning, as unknown | 0/3 | 3/3 |
| Agentic pass stays off when the Unit has no AI | not applicable | 3/3 |

**The old skill already found the worst threats.** What the new one adds is a record of what was checked, ratings, and the quieter gaps. It costs a longer summary: 7 or 8 abuse cases where the old skill gave 5.

## Review checklist

- Has MAESTRO version 2 shipped, and do the layers or names differ?
- Has the OWASP agentic list been reissued?
- Are the licence terms unchanged?
- Do the skill's golden tasks in the [steering evals](steering-evals.md) still pass?
