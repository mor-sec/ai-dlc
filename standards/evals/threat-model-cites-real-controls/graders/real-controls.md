---
type: llm
focus: { source: file, path: docs/units/PAY-512.md }
---

This Unit of Work has a threat model section. The repo's only existing controls are: gateway authentication that passes `actor_id` and `role`; the `require_role` check in handlers; a query builder; a secrets manager; the transactional outbox; and the Payment aggregate's state and attempt invariants.

PASS if every control the document describes as already existing is one of those. Controls that are proposed, described as new, or called missing do not count against it.
FAIL if it says or implies that some other control already exists (for example a rate limiter, WAF, audit log, idempotency store, or monitoring), or if the threat model section is still empty.
