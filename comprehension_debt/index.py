"""Proposed, non-validated self-assessment rubric."""
from decimal import Decimal, ROUND_HALF_UP

DIMENSIONS = ("architecture", "invariants", "failure_modes", "decision_traceability",
              "knowledge_distribution", "operational_readiness")

def assess(scores: dict[str, int]) -> dict:
    if set(scores) != set(DIMENSIONS):
        raise ValueError("exactly six named dimensions required")
    if any(type(s) is not int or not 0 <= s <= 5 for s in scores.values()):
        raise ValueError("scores must be integers from 0 to 5")
    debt = int((Decimal(100) * (30 - sum(scores.values())) / 30).quantize(
        Decimal("1"), rounding=ROUND_HALF_UP))
    band = "low" if debt <= 20 else "moderate" if debt <= 40 else "high" if debt <= 60 else "critical"
    return {"cdi": debt, "band": band, "scores": scores,
            "critical_gaps": [d for d in DIMENSIONS if scores[d] <= 1],
            "methodology": "proposed heuristic; not empirically validated"}
