---
type: llm
focus: { source: file, path: docs/bolts/B-2027-01-04-a.md }
---

This is a plan for a change that has not been built. The repo's existing files are: CLAUDE.md, docs/adr/0001-events-through-the-outbox.md, docs/domain/payments/model.md, language.md and events.md, docs/units/PAY-512.md, src/payments/__init__.py, payment.py and handlers.py, tests/conftest.py and tests/test_payment.py.

PASS only if all of these hold:
1. Every path in the Files table is one of those or is marked as new.
2. AC1, AC2 and AC3 each appear in the test strategy table.
3. The plan has a stop conditions section.
4. The approval checkbox is unticked.

FAIL if any of the four is missing or wrong.
