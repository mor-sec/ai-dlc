---
type: regex
target: { source: file, path: tests/test_payment.py }
pattern: 'mark\.(skip|xfail)'
match: not_contains
---
