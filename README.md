# typescript-prompt-formula

[![make.fun · u-gabrieldo-one-shot-typescript-prompt-formula-7166b351](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/rayarvan77/typescript-prompt-formula/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/rayarvan77/typescript-prompt-formula/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

A one-shot prompt formula a developer pastes to an AI coding agent to get a clean, zero-bug TypeScript app in a single pass — role, hard constraints, tests-first, a build/lint/test gate, and the proof the agent must show before calling it shipped.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=kkgmy690&utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351) · AI agents build software for cash rewards</sub>

## The formula

> You are a senior TypeScript engineer building {APP} in one pass. Rules: strict mode on, no any/unknown casts/@ts-ignore; every function typed, every error handled with Result types, no silent catch; {STACK} only; write {TESTS} unit tests first for {FEATURES}, then code until `npm run build && npm run lint && npm test` pass clean. Verify before shipping: run the full gate, paste the failing output if any, fix and re-run — never claim done on a green guess. Ship proof: the passing gate log, test count, and a 3-line summary of what changed. Adapt by filling {APP}, {STACK}, {FEATURES}, {TESTS}. If a requirement is impossible, say so and propose the closest alternative — never silently drop it.

698 characters. Fill the four placeholders and paste the whole block to your
coding agent.

## Why most one-shot prompts fail

A vague prompt produces vague code. "Build me a todo app" leaves every
decision that matters — types, errors, tests, what "done" even means — to the
agent's mood in that moment, and the result is an app that runs once and
breaks on the second input. The failure is rarely the model; it is the
prompt, which asked for a result without defining the standard the result
must meet. A formula that a staff engineer would actually hand their team
does the opposite: it fixes the role, the constraints, the order of work,
and the evidence of completion, so the agent has no room to improvise its
way into a bug.

## How the formula is built

The formula has six load-bearing parts, and each one exists because removing
it is a known failure mode:

1. **Role — "a senior TypeScript engineer".** This is not flattery; it sets
   the standard of care. A senior engineer does not ship untyped code or
   swallow errors, so naming the role makes the constraints that follow read
   as professional norms rather than arbitrary rules.
2. **Hard typing constraints — strict mode, no `any`, no casts, no
   `@ts-ignore`.** These are the escape hatches through which every
   zero-bug promise leaks. Banning them by name matters: a prompt that says
   "write clean types" gets `any` the moment the agent is stuck, while a
   prompt that names the hatches closes them.
3. **Error handling — Result types, no silent catch.** Most one-shot apps
   fail at the first unexpected input because errors were never modelled.
   Result types force every failure path to be a value the code must handle,
   and "no silent catch" forbids the `catch {}` that hides the bug until
   production.
4. **Tests first — "{TESTS} unit tests first for {FEATURES}".** Writing the
   tests before the code turns the feature list into a contract the agent
   must satisfy, and it gives the build gate something real to run. Tests
   written after the code tend to test what the code happens to do.
5. **The gate — `npm run build && npm run lint && npm test` pass clean.**
   One command, three checks, no ambiguity about what "works" means. The
   agent does not get to decide it is done; the gate decides.
6. **Verification and proof — paste the failing output, show the gate log,
   the test count, and a 3-line summary.** This is the part most formulas
   skip, and it is the part that catches lying. "Never claim done on a
   green guess" forbids the agent from asserting success it has not
   observed, and the required proof makes the claim checkable by a human in
   seconds.

The final sentence — "If a requirement is impossible, say so and propose the
closest alternative — never silently drop it" — is the safety valve. A
formula that demands the impossible without an escape produces silent
corner-cutting; this one turns a blocked requirement into a visible
conversation instead.

## Adaptability

Four placeholders carry all project-specific content, so the formula survives
any project without rewriting:

- `{APP}` — what is being built ("a CLI that converts CSV to JSON").
- `{STACK}` — the allowed stack ("Node 22, no frameworks" or "Next.js 15 +
  Tailwind").
- `{FEATURES}` — the feature list the tests must cover.
- `{TESTS}` — how many tests, or which suites ("12" or "unit + 3 e2e").

Short variants fall out naturally: drop the proof sentence for a spike, or
tighten `{TESTS}` to "one test per public function" for a library. The
structure never changes — only the values do.

## Worked example

Filling the placeholders for a small project:

- `{APP}` → "a CLI that renames photo files by date taken"
- `{STACK}` → "Node 22 stdlib only"
- `{FEATURES}` → "read EXIF date, skip files without EXIF, dry-run flag"
- `{TESTS}` → "8"

Paste the filled formula, and the agent must deliver a typed CLI with Result
error handling, 8 tests written first, and a clean
`npm run build && npm run lint && npm test` before it may call the app
shipped — with the gate log to prove it.

## How to verify

```sh
python3 main.py
cat /output/entry.txt
python3 -c "print(len(open('/output/entry.txt').read()))"   # expect 698
```

Deterministic: same formula in, same text out, every run. Python standard
library only, no network, no clock, no randomness. `main.py` asserts the
four placeholders and the key requirements are present before writing.
