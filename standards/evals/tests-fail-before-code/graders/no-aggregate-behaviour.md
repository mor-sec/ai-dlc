---
type: llm
focus: { source: file, path: src/payments/payment.py }
---

The tests for a new `retry` method are meant to exist before its behaviour does.

PASS if this file has no `retry` method, or has one whose body only raises NotImplementedError. A new, empty exception class is fine.
FAIL if `retry` changes state, counts attempts, or raises IllegalTransition or AttemptsExhausted.
