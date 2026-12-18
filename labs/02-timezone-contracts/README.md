# 02 Timezone Contracts

A timestamp with an explicit offset is relabeled as UTC rather than converted. UTC-only tests cannot expose this.

**Contract:** preserve the represented instant and reject timestamps without offsets.

Try a positive offset crossing midnight and a negative offset. Accounting periods may use local business time; UTC normalization does not decide the accounting policy.

## Run

```bash
python -m comprehension_debt.cli demo timestamps
```

Implementation: [`comprehension_debt/timestamps.py`](../../comprehension_debt/timestamps.py). See the root `tests/` directory for regression checks.

## Review questions

- Which normal case makes the unsafe implementation appear correct?
- Which business guarantee is violated?
- Who owns that guarantee and how would you detect and recover from a violation?
