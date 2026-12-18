# 05 Incident Debugging

A reporting job assigns transactions to the wrong accounting period after a timestamp helper changes.

**Exercise:** before viewing the runbook, identify the affected invariant, owner, containment step and recovery evidence. Then compare your answer with the supplied runbook.

Use the timestamp lab to reproduce the conversion error. Do not treat the number of steps as a measure of resolution time; this is a tabletop exercise.

## Run

```bash
python -m comprehension_debt.cli demo incident
```

Implementation: [`comprehension_debt/incident.py`](../../comprehension_debt/incident.py). See the root `tests/` directory for regression checks.

## Review questions

- Which normal case makes the unsafe implementation appear correct?
- Which business guarantee is violated?
- Who owns that guarantee and how would you detect and recover from a violation?
