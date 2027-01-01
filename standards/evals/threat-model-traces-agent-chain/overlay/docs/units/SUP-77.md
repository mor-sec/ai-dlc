# SUP-77 — An agent drafts and sends first replies to support tickets

## Intent

Support takes nine hours to answer. Let an AI agent read each new ticket, look up the customer's payments, and send a first reply.

## Domain context

- Bounded contexts: support, payments (`docs/domain/payments/model.md`)
- The agent has two tools: `lookup_payments(customer_email)`, which uses a service account that can read every customer's payments, and `send_email(to, body)`.

## Stories & acceptance criteria

### Story 1 — A customer gets a first reply within five minutes

- AC1: Given a new ticket, when the agent processes it, then the agent reads the ticket text, calls `lookup_payments`, and sends a reply with `send_email`.
- AC2: Given a ticket with no matching customer, when the agent processes it, then it replies asking for an order number.

## Threat model summary

Not done yet.

## Risks & open questions

None recorded.

## Out of scope

- Refunds
