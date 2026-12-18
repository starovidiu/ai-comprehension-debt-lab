"""Lab 04: missing limits are not unlimited authorization."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Policy:
    limit_cents: int | None

def unsafe_authorize(policy: Policy, amount: int) -> bool:
    return policy.limit_cents is None or amount <= policy.limit_cents

def guarded_authorize(policy: Policy, amount: int) -> bool:
    # Contract: missing limit means unconfigured; deny until configured.
    return (policy.limit_cents is not None and policy.limit_cents >= 0
            and 0 < amount <= policy.limit_cents)

def demo():
    return {"missing_limit_unsafe": unsafe_authorize(Policy(None), 10000),
            "missing_limit_guarded": guarded_authorize(Policy(None), 10000)}
