#!/usr/bin/env python3
"""Grandma's one-liner, checked the way she checks a casserole: twice."""

import os
import sys

# Revised line: the prayer chain escalates to a ring size and a dinner trap.
LINE = (
    "Honey, I told church you're single: 14 grandmas praying, "
    "3 casseroles, and one asked your ring size. Sunday dinner?"
)

GATE_MIN = 1
GATE_MAX = 120


def casserole_ledger(line: str) -> dict:
    """Small self-audit: gate limits plus the ingredients of the joke."""
    return {
        "characters": len(line),
        "single_line": "\n" not in line and "\r" not in line,
        "not_blank": bool(line.strip()),
        "has_food": "casserole" in line.lower(),
        "has_matchmaking": "single" in line.lower(),
    }


def main(argv: list[str]) -> int:
    destination = argv[1] if len(argv) > 1 else "/output/entry.txt"
    report = casserole_ledger(LINE)
    if not (GATE_MIN <= report["characters"] <= GATE_MAX):
        raise SystemExit(f"line outside gate: {report['characters']} characters")
    if not report["single_line"] or not report["not_blank"]:
        raise SystemExit("line must be one non-blank line")
    if not (report["has_food"] and report["has_matchmaking"]):
        raise SystemExit("grandma would never send this without food or a plan")

    folder = os.path.dirname(os.path.abspath(destination))
    os.makedirs(folder, exist_ok=True)
    with open(destination, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    print(f"wrote {report['characters']} characters to {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
