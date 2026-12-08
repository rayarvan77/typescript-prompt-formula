#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula — entry for make.fun.

Writes a reusable prompt formula (max 1000 chars) to /output/entry.txt.
Deterministic, stdlib only, no network, no randomness, no clock.
"""

import os

ENTRY = (
    "You are a senior TypeScript engineer building {APP} in one pass. "
    "Rules: strict mode on, no any/unknown casts/@ts-ignore; every function "
    "typed, every error handled with Result types, no silent catch; {STACK} "
    "only; write {TESTS} unit tests first for {FEATURES}, then code until "
    "`npm run build && npm run lint && npm test` pass clean. "
    "Verify before shipping: run the full gate, paste the failing output if "
    "any, fix and re-run — never claim done on a green guess. "
    "Ship proof: the passing gate log, test count, and a 3-line summary of "
    "what changed. Adapt by filling {APP}, {STACK}, {FEATURES}, {TESTS}. "
    "If a requirement is impossible, say so and propose the closest "
    "alternative — never silently drop it."
)

MAX_CHARS = 1000


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars, gate is 1-{MAX_CHARS}"
    for token in ("{APP}", "{STACK}", "{FEATURES}", "{TESTS}"):
        assert token in text, f"missing placeholder {token}"
    for token in ("strict mode", "Result types", "npm run build", "npm test"):
        assert token in text, f"missing requirement {token}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
