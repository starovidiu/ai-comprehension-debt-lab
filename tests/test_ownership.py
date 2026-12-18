from contextlib import closing
import pytest
from comprehension_debt.ownership import database, refund, state, unsafe_shipping, guarded_shipping

def test_ordinary_shipping():
    with closing(database()) as db:
        unsafe_shipping(db, 1)
        assert state(db) == "shipped"

def test_unsafe_overwrites_refund():
    with closing(database()) as db:
        refund(db, 1)
        unsafe_shipping(db, 1)
        assert state(db) == "shipped"

def test_guarded_preserves_refund():
    with closing(database()) as db:
        refund(db, 1)
        with pytest.raises(ValueError):
            guarded_shipping(db, 1)
        assert state(db) == "refunded"

def test_guarded_normal_transition():
    with closing(database()) as db:
        guarded_shipping(db, 1)
        assert state(db) == "shipped"
        with pytest.raises(ValueError):
            refund(db, 1)
