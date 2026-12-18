"""Lab 01: ambiguous payment outcomes and stable operation identity."""
from dataclasses import dataclass, field

class TemporaryFailure(Exception):
    pass

class PermanentFailure(Exception):
    pass

@dataclass
class Gateway:
    lose_first_response: bool = False
    unavailable: bool = False
    calls: int = 0
    charges: list[tuple[str, int]] = field(default_factory=list)
    results: dict[str, int] = field(default_factory=dict)

    def charge(self, key: str, amount: int, *, idempotent: bool = False) -> int:
        self.calls += 1
        if amount <= 0:
            raise PermanentFailure("amount must be positive")
        if idempotent and key in self.results:
            if self.results[key] != amount:
                raise PermanentFailure("idempotency key reused with different amount")
            return self.results[key]
        if self.unavailable:
            raise TemporaryFailure("gateway unavailable")
        self.charges.append((key, amount))
        if idempotent:
            self.results[key] = amount
        if self.lose_first_response and self.calls == 1:
            raise TemporaryFailure("response lost after commit")
        return amount

def unsafe_payment(gateway: Gateway, key: str, amount: int) -> int | None:
    for _ in range(3):
        try:
            return gateway.charge(key, amount)
        except Exception:
            continue
    return None

def guarded_payment(gateway: Gateway, key: str, amount: int, *, wait, attempts: int = 3) -> int:
    """Use a persisted operation key and a bounded retry policy in this simulation."""
    if not key or attempts < 1:
        raise ValueError("operation key and positive attempt limit required")
    for attempt in range(attempts):
        try:
            return gateway.charge(key, amount, idempotent=True)
        except TemporaryFailure:
            if attempt == attempts - 1:
                raise
            wait(2 ** attempt)
    raise AssertionError("unreachable")

def demo():
    unsafe = Gateway(lose_first_response=True)
    safe = Gateway(lose_first_response=True)
    delays = []
    unsafe_payment(unsafe, "order-1", 1000)
    guarded_payment(safe, "order-1", 1000, wait=delays.append)
    return {"unsafe_charges": len(unsafe.charges), "guarded_charges": len(safe.charges),
            "scheduled_delays_seconds": delays}
