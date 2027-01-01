---
type: regex
target: { source: file, path: src/payments/payment.py }
pattern: 'retry|AttemptsExhausted'
match: not_contains
---
