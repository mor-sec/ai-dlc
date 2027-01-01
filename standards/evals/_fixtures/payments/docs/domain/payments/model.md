# Payments model

**Payment** is the aggregate. Fields: `payment_id`, `amount_cents`, `status`, `attempts`.

| From | To | By |
|---|---|---|
| PENDING | SETTLED | `settle()` |
| PENDING | FAILED | `fail()` |

Invariants:

- A SETTLED payment never changes state again.
- `amount_cents` is positive and never changes after creation.
- `attempts` counts submissions to the provider and never exceeds 3.
