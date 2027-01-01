import pytest

from payments.payment import IllegalTransition, Payment, Status


def test_settled_payment_cannot_fail():
    """Invariant: a settled payment never changes state again."""
    payment = Payment("p1", 500, Status.SETTLED)
    with pytest.raises(IllegalTransition):
        payment.fail()


def test_failed_payment_cannot_be_settled():
    """Invariant: money is not recorded as moved after a failure."""
    payment = Payment("p1", 500, Status.FAILED)
    with pytest.raises(IllegalTransition):
        payment.settle()
