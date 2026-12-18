import pytest
from comprehension_debt.assumptions import Policy, unsafe_authorize, guarded_authorize

def test_normal_limit():
    assert unsafe_authorize(Policy(100), 50)
    assert guarded_authorize(Policy(100), 50)

def test_missing_limit():
    assert unsafe_authorize(Policy(None), 10000)
    assert not guarded_authorize(Policy(None), 10000)

@pytest.mark.parametrize("limit,amount,expected", [(100,100,True),(100,101,False),(100,0,False),
                                                  (100,-1,False),(-1,1,False),(0,1,False)])
def test_contract(limit, amount, expected):
    assert guarded_authorize(Policy(limit), amount) is expected
