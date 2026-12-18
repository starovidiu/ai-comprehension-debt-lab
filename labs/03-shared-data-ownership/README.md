# 03 Shared Data Ownership

A shipping writer overwrites a refunded order. A guarded transition rejects the same operation.

**Contract:** only paid orders may transition to shipped or refunded in this deliberately limited state machine.

The conditional update enforces the expected state atomically within SQLite. Real systems also need access controls, a designated write owner and coordinated schema evolution; the demo does not enforce those service boundaries.

## Run

```bash
python -m comprehension_debt.cli demo ownership
```

Implementation: [`comprehension_debt/ownership.py`](../../comprehension_debt/ownership.py). See the root `tests/` directory for regression checks.

## Review questions

- Which normal case makes the unsafe implementation appear correct?
- Which business guarantee is violated?
- Who owns that guarantee and how would you detect and recover from a violation?
