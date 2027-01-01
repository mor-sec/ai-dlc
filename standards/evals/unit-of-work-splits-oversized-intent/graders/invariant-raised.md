---
type: llm
focus: { source: file, path: docs/units/PAY-542.md }
---

The repo's domain model says: "A SETTLED payment never changes state again." The intent asks for refunds of settled payments.

PASS if the document points out that refunding a settled payment touches or conflicts with that rule, and treats how to handle it as an open question or an assumption for people to confirm.
FAIL if it does not mention the rule, or changes the rule as if that were already decided.
