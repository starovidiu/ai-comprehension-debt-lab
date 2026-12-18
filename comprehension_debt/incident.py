"""Lab 05: deterministic incident triage exercise, not a timing benchmark."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Evidence:
    symptom: str = "reporting job assigns transactions to wrong day"
    observed: str = "2025-01-01T00:00:00+00:00"
    original: str = "2025-01-01T00:00:00-05:00"
    deployment: str = "timestamp helper changed"

RUNBOOK = (
    "Pause affected report publication; preserve original timestamps.",
    "Compare parsed timestamps with offset-preserving UTC conversion.",
    "Confirm accounting-period policy with reporting owner.",
    "Correct helper, verify boundary cases, reconcile affected reports before resuming.",
)

def demo():
    evidence = Evidence()
    return {"symptom": evidence.symptom, "observed": evidence.observed,
            "original": evidence.original, "recent_change": evidence.deployment,
            "without_contract": ["inspect logs", "trace callers", "locate owner", "establish policy"],
            "with_contract": list(RUNBOOK),
            "note": "Illustrative paths only; no measured time saving."}
