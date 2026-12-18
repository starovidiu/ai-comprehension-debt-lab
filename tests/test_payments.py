import pytest
from comprehension_debt.payments import Gateway, PermanentFailure, TemporaryFailure
from comprehension_debt.payments import guarded_payment, unsafe_payment

def test_ordinary_success():
    assert unsafe_payment(Gateway(), "x", 100) == 100

def test_unsafe_duplicate_after_lost_response():
    g = Gateway(lose_first_response=True)
    assert unsafe_payment(g, "x", 100) == 100
    assert len(g.charges) == 2

def test_guarded_idempotency():
    g = Gateway(lose_first_response=True)
    waits = []
    assert guarded_payment(g, "x", 100, wait=waits.append) == 100
    assert guarded_payment(g, "x", 100, wait=waits.append) == 100
    assert len(g.charges) == 1
    assert waits == [1]

def test_unsafe_suppresses_failure():
    g = Gateway(unavailable=True)
    assert unsafe_payment(g, "x", 100) is None
    assert g.calls == 3

def test_guarded_exhaustion():
    g = Gateway(unavailable=True)
    waits = []
    with pytest.raises(TemporaryFailure):
        guarded_payment(g, "x", 100, wait=waits.append)
    assert g.calls == 3 and waits == [1, 2]

def test_permanent_failure_not_retried():
    g = Gateway()
    with pytest.raises(PermanentFailure):
        guarded_payment(g, "x", -1, wait=lambda _: None)
    assert g.calls == 1

def test_key_payload_conflict():
    g = Gateway()
    guarded_payment(g, "x", 100, wait=lambda _: None)
    with pytest.raises(PermanentFailure):
        guarded_payment(g, "x", 200, wait=lambda _: None)
    assert len(g.charges) == 1

@pytest.mark.parametrize("key,attempts", [("", 3), ("x", 0)])
def test_invalid_retry_contract(key, attempts):
    with pytest.raises(ValueError):
        guarded_payment(Gateway(), key, 100, wait=lambda _: None, attempts=attempts)
