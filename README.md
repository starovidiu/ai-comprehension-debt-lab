# AI Comprehension Debt Lab

**Code generation can be delegated. Engineering accountability cannot.**

[![CI](https://img.shields.io/badge/CI-GitHub%20Actions-blue)](#quality-checks) [![Python](https://img.shields.io/badge/python-3.11%2B-blue)](https://www.python.org/) [![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)

Executable experiments accompanying [**AI Writes the Code. Who Understands the System?**](https://medium.com/@tmucb.all/ai-writes-the-code-who-understands-the-system-e4fa79d87ef0) by Ovidiu Dumitru, published on Medium.

[![Read the article on Medium](https://img.shields.io/badge/Medium-Read%20the%20article-12100E?logo=medium&logoColor=white)](https://medium.com/@tmucb.all/ai-writes-the-code-who-understands-the-system-e4fa79d87ef0)

Comprehension debt is the gap between what a system does and what its maintainers can reliably explain, predict and change. This project shows how locally correct code can violate system-level guarantees. The unsafe examples are deliberately constructed educational examples, not evidence that any particular LLM produced them.

## Companion article

[**AI Writes the Code. Who Understands the System?**](https://medium.com/@tmucb.all/ai-writes-the-code-who-understands-the-system-e4fa79d87ef0) — Ovidiu Dumitru, Medium.

The article introduces comprehension debt and examines why passing tests alone cannot establish architectural understanding, business invariants, or operational readiness. This repository turns those ideas into executable experiments and practical engineering review tools.

## Quick start

Requires Python 3.11 or newer. No API keys, live payments, databases or external services are required at runtime.

```bash
python -m venv .venv
# Linux/macOS:
source .venv/bin/activate
# Windows PowerShell (instead): .venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
python -m comprehension_debt.cli demo all
python -m pytest -q
```

You can also run the demos without installation from the repository root using the module command above.

## Five labs

| Lab | Ordinary behavior | Hidden failure | Engineering contract |
| --- | --- | --- | --- |
| [01 Payments](labs/01-payment-retries/README.md) | Charge succeeds | Lost response produces duplicate charge | Stable operation identity and explicit retry failures |
| [02 Timestamps](labs/02-timezone-contracts/README.md) | UTC input parses | Relabeling changes the instant | Preserve instant; reject missing offsets |
| [03 Data ownership](labs/03-shared-data-ownership/README.md) | Shipping updates state | Refunded order becomes shipped | Authorized state transitions |
| [04 Assumptions](labs/04-hidden-assumptions/README.md) | Configured limit works | Missing limit grants authorization | Deny unconfigured policy |
| [05 Incident](labs/05-incident-debugging/README.md) | Logs identify symptom | Missing business context delays diagnosis | Explicit ownership and recovery procedure |

```bash
cdl demo payments
cdl demo timestamps
cdl demo ownership
cdl demo assumptions
cdl demo incident
```

Example payment result:

```json
{"unsafe_charges": 2, "guarded_charges": 1, "scheduled_delays_seconds": [1]}
```

All tests should pass: the unsafe-case tests deliberately assert the observed failure, rather than leaving the suite red. Read each lab's contract before examining its implementation.

## Comprehension Debt Index (CDI)

A proposed self-assessment heuristic, not a validated risk predictor or industry standard. Six equally weighted dimensions are scored from 0 to 5; CDI = 100 × (1 − sum(scores)/30), rounded to the nearest integer. Higher values indicate greater reported debt. Individual scores of 0 or 1 are highlighted even when the average is low.

```bash
cdl assess examples/assessment.json
```

See the [methodology](docs/scoring-methodology.md) and [assessment worksheet](toolkit/comprehension-debt-assessment.md). The example scores are fictional.

## Engineering toolkit

- [Pull request checklist](toolkit/pull-request-checklist.md)
- [Architecture decision record](toolkit/architecture-decision-record.md)
- [Incident readiness checklist](toolkit/incident-readiness-checklist.md)
- [System knowledge map](toolkit/system-knowledge-map.md)
- [Engineering guidelines](docs/engineering-guidelines.md)

## Quality checks

```bash
python -m pytest -q
python -m ruff check .
```

GitHub Actions runs these on Python 3.11, 3.12 and 3.13 after publication.

## Scope and limitations

These simulations are deliberately small and deterministic. Payment idempotency is in memory, not a durable distributed guarantee; the retry schedule omits jitter for reproducibility. SQLite demonstrates a state transition contract, not production service isolation. The incident exercise is not a measured productivity benchmark. No claims are made about the frequency of these failures in AI-generated software.

## Contributing and license

See [CONTRIBUTING.md](CONTRIBUTING.md) and [MIT License](LICENSE).
