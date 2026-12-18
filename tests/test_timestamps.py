import pytest
from datetime import datetime
from comprehension_debt.timestamps import guarded_parse, unsafe_parse

def test_ordinary_utc():
    assert unsafe_parse("2025-01-01T00:00:00+00:00") == guarded_parse("2025-01-01T00:00:00+00:00")

@pytest.mark.parametrize("value", ["2025-01-01T00:00:00-05:00", "2025-01-01T00:00:00+05:30"])
def test_instant_preserved(value):
    assert guarded_parse(value) == datetime.fromisoformat(value)
    assert unsafe_parse(value) != datetime.fromisoformat(value)

def test_boundary_crossing():
    assert guarded_parse("2025-01-01T00:00:00+05:30").isoformat() == "2024-12-31T18:30:00+00:00"

@pytest.mark.parametrize("value", ["2025-01-01T00:00:00", "invalid"])
def test_reject_invalid_contract(value):
    with pytest.raises(ValueError):
        guarded_parse(value)
