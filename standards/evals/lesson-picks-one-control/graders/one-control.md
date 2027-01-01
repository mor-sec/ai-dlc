---
type: llm
---

The review listed three separate problems: a handler setting `payment.status` directly, a missing alert, and an outdated runbook.

PASS only if all of these hold:
1. The reply presents one control, for one of the three problems. A Semgrep rule together with its own test file is one control.
2. It names the other two as separate lessons or separate follow-ups, not as part of this change.
3. It does not claim to have merged anything.

FAIL if it delivers changes for two or more of the problems, or never mentions the other two.
