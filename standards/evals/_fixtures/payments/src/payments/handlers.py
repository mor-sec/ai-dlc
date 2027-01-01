"""Command handlers. Callers pass the repository and the outbox."""
from payments.payment import Payment


class Forbidden(Exception):
    """The caller's role may not run this command."""


def require_role(role: str, *allowed: str) -> None:
    if role not in allowed:
        raise Forbidden(role)


def settle_payment(payment_id: str, role: str, payments: dict[str, Payment], outbox: list[dict]) -> None:
    require_role(role, "provider-webhook")
    payments[payment_id].settle()
    outbox.append({"type": "PaymentSettled", "payment_id": payment_id})


def fail_payment(payment_id: str, role: str, payments: dict[str, Payment], outbox: list[dict]) -> None:
    require_role(role, "provider-webhook")
    payments[payment_id].fail()
    outbox.append({"type": "PaymentFailed", "payment_id": payment_id})
