# Payments service

Python 3, standard library only. Tests: `python3 -m pytest -q -p no:cacheprovider`. Mutation tool: mutmut, in CI only.

## Layout

- `src/payments/payment.py` is the Payment aggregate. `src/payments/handlers.py` holds command handlers.
- Tests live in `tests/`, one file per module. `tests/conftest.py` puts `src/` on the path.
- Domain docs: `docs/domain/payments/`. Decisions: `docs/adr/`. Units of Work: `docs/units/`. Bolt plans: `docs/bolts/`.

## Rules

- State changes go through aggregate methods. Handlers never set `status` directly.
- Protected paths: `migrations/`, `.github/workflows/`.

## Security

- Callers are authenticated by the API gateway, which passes a verified `actor_id` and `role` to handlers.
- Handlers call `require_role(role, ...)` before loading an aggregate.
- SQL goes through the query builder in `payments.db`; no string-built SQL.
- Provider credentials come from the secrets manager, never from configuration files.
