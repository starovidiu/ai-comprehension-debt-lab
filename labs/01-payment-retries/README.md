# 01 Payment Retries

A provider commits a charge but loses its response. The unsafe retry repeats the side effect; the guarded implementation reuses the same operation key.

**Contract:** one logical payment may produce at most one charge; permanent failures are not retried; exhaustion is explicit.

Inspect `Gateway.charges`, the retry delays and key/payload conflict tests. In production, persist keys across restarts, respect provider retention and retry semantics, reconcile uncertain outcomes, and use bounded backoff with jitter and deadlines. A raised timeout does not prove a charge failed.

## Run

```bash
python -m comprehension_debt.cli demo payments
```

Implementation: [`comprehension_debt/payments.py`](../../comprehension_debt/payments.py). See the root `tests/` directory for regression checks.

## Review questions

- Which normal case makes the unsafe implementation appear correct?
- Which business guarantee is violated?
- Who owns that guarantee and how would you detect and recover from a violation?
