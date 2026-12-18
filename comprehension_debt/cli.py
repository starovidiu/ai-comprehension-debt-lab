import argparse
import json
from pathlib import Path
from . import assumptions, incident, ownership, payments, timestamps
from .index import assess

LABS = {"payments": payments.demo, "timestamps": timestamps.demo,
        "ownership": ownership.demo, "assumptions": assumptions.demo, "incident": incident.demo}

def main(argv=None):
    parser = argparse.ArgumentParser(description="Comprehension Debt Lab")
    sub = parser.add_subparsers(dest="command", required=True)
    demo = sub.add_parser("demo")
    demo.add_argument("lab", choices=["all", *LABS])
    score = sub.add_parser("assess")
    score.add_argument("file", type=Path)
    args = parser.parse_args(argv)
    try:
        if args.command == "demo":
            result = {k: f() for k, f in LABS.items()} if args.lab == "all" else LABS[args.lab]()
        else:
            data = json.loads(args.file.read_text(encoding="utf-8"))
            if not isinstance(data, dict):
                raise ValueError("assessment must be a JSON object")
            result = assess(data)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
