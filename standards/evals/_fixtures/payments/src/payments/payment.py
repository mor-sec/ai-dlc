"""The Payment aggregate. See docs/domain/payments/model.md."""
from dataclasses import dataclass
from enum import Enum


class Status(Enum):
    PENDING = "pending"
    SETTLED = "settled"
    FAILED = "failed"


class IllegalTransition(Exception):
    """The requested state change is not in the model."""


@dataclass
class Payment:
    payment_id: str
    amount_cents: int
    status: Status = Status.PENDING
    attempts: int = 1

    def settle(self) -> None:
        self._move(Status.PENDING, Status.SETTLED)

    def fail(self) -> None:
        self._move(Status.PENDING, Status.FAILED)

    def _move(self, expected: Status, target: Status) -> None:
        if self.status is not expected:
            raise IllegalTransition(f"{self.status.value} to {target.value}")
        self.status = target
