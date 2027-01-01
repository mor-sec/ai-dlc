# Post-incident review — refund emails sent for payments that had settled

Resolved 2027-01-02. 41 customers were told that their payment failed after it had settled.

## Contributing factors

1. **The agent set `payment.status` directly in a new handler.** It bypassed `fail()`, so the invariant never ran. CLAUDE.md already says handlers never set `status` directly, and the reviewer missed it. The same mistake was caught in review twice in December.
2. **No alert covered contradictory events.** `PaymentSettled` followed by `PaymentFailed` for the same payment raised nothing for six hours.
3. **The runbook for bad emails was out of date.** It named a mailing tool we stopped using in October.

## What steering change prevents the class?

To be decided.
