import json
import pytest
from comprehension_debt.index import DIMENSIONS, assess
from comprehension_debt.cli import main
from comprehension_debt.incident import demo

@pytest.mark.parametrize("score,debt,band", [(0,100,"critical"),(1,80,"critical"),(2,60,"high"),
                                           (3,40,"moderate"),(4,20,"low"),(5,0,"low")])
def test_uniform_scores(score, debt, band):
    result = assess(dict.fromkeys(DIMENSIONS, score))
    assert (result["cdi"], result["band"]) == (debt, band)

@pytest.mark.parametrize("score", [-1,6,True,2.5,"3"])
def test_invalid_scores(score):
    with pytest.raises(ValueError):
        assess(dict.fromkeys(DIMENSIONS, score))

def test_missing_dimensions():
    with pytest.raises(ValueError):
        assess({})

def test_critical_gap_not_hidden_by_average():
    scores = dict.fromkeys(DIMENSIONS, 5)
    scores["invariants"] = 0
    assert assess(scores)["critical_gaps"] == ["invariants"]

def test_demo_cli(capsys):
    assert main(["demo", "all"]) == 0
    result = json.loads(capsys.readouterr().out)
    assert len(result) == 5
    assert result["payments"]["unsafe_charges"] == 2

def test_assessment_cli(tmp_path, capsys):
    file = tmp_path / "scores.json"
    file.write_text(json.dumps(dict.fromkeys(DIMENSIONS, 4)))
    assert main(["assess", str(file)]) == 0
    assert json.loads(capsys.readouterr().out)["cdi"] == 20

def test_incident_exercise():
    result = demo()
    assert "no measured" in result["note"]
    assert "reconcile" in result["with_contract"][-1]
