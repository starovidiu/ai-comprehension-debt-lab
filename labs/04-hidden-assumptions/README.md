# 04 Hidden Assumptions

A missing spending limit is interpreted as unlimited authorization. Normal configured-limit tests pass.

**Contract:** missing or invalid limits deny authorization; positive amounts may not exceed the configured limit.

Use integer cents to avoid floating-point monetary comparisons. This is a fictional policy, not a universal rule.

## Run

```bash
python -m comprehension_debt.cli demo assumptions
```

Implementation: [`comprehension_debt/assumptions.py`](../../comprehension_debt/assumptions.py). See the root `tests/` directory for regression checks.

## Review questions

- Which normal case makes the unsafe implementation appear correct?
- Which business guarantee is violated?
- Who owns that guarantee and how would you detect and recover from a violation?
