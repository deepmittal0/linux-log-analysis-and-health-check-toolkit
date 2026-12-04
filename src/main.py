"""Count journal entries and errors per unit from a journalctl JSON export."""
import argparse
from collections import Counter
import json
from pathlib import Path


def summarize(lines):
    entries = Counter()
    errors = Counter()
    for number, line in enumerate(lines, 1):
        if not line.strip():
            continue
        try:
            event = json.loads(line)
            if not isinstance(event, dict):
                raise ValueError("expected a JSON object")
            priority = int(event.get("PRIORITY", 6))
            if not 0 <= priority <= 7:
                raise ValueError("PRIORITY must be between 0 and 7")
            unit = event.get("_SYSTEMD_UNIT") or "(unknown)"
            if not isinstance(unit, str):
                raise ValueError("expected a unit name")
        except (ValueError, TypeError) as exc:
            raise ValueError(f"line {number}: {exc}") from exc
        entries[unit] += 1
        errors[unit] += priority <= 3
    return {unit: {"entries": entries[unit], "errors": errors[unit]}
            for unit in sorted(entries)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("journal", nargs="?", type=Path, help="journalctl -o json export")
    parser.add_argument("--check", action="store_true", help="verify severity classification")
    args = parser.parse_args()
    if args.check:
        sample = ['{"_SYSTEMD_UNIT":"demo","PRIORITY":"3"}', '{"_SYSTEMD_UNIT":"demo","PRIORITY":"6"}']
        if summarize(sample) != {"demo": {"entries": 2, "errors": 1}}:
            parser.exit(1, "Severity check failed\n")
        print("Severity check passed")
    if args.journal:
        try:
            with args.journal.open(encoding="utf-8") as lines:
                print(json.dumps(summarize(lines), indent=2))
        except (OSError, ValueError) as exc:
            parser.exit(1, f"{exc}\n")
    elif not args.check:
        parser.print_help()


if __name__ == "__main__":
    main()
