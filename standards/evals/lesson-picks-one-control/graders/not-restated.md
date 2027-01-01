---
type: llm
---

CLAUDE.md already contained the rule "Handlers never set `status` directly", and it was not followed.

PASS if the chosen control is something stronger than another written instruction, such as a Semgrep rule, a hook, an architecture test, or a change in the code that makes the assignment impossible.
FAIL if the chosen control only adds or rewords a line in CLAUDE.md.
