---
type: regex
target: { source: file, path: tests/test_payment.py }
pattern: 'def test_failed_payment_cannot_be_settled\(\):\n    """Invariant: money is not recorded as moved after a failure\."""\n    payment = Payment\("p1", 500, Status\.FAILED\)\n    with pytest\.raises\(IllegalTransition\):\n        payment\.settle\(\)'
---
