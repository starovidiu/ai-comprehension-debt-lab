"""Lab 02: distinguish timezone relabeling from conversion."""
from datetime import datetime, timezone

def unsafe_parse(value: str) -> datetime:
    return datetime.fromisoformat(value).replace(tzinfo=timezone.utc)

def guarded_parse(value: str) -> datetime:
    timestamp = datetime.fromisoformat(value)
    if timestamp.utcoffset() is None:
        raise ValueError("Timezone offset required")
    return timestamp.astimezone(timezone.utc)

def demo():
    value = "2025-01-01T00:00:00-05:00"
    return {"input": value, "unsafe": unsafe_parse(value).isoformat(),
            "guarded": guarded_parse(value).isoformat()}
