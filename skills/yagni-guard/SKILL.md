---
name: yagni-guard
description: Use when writing, fixing, refactoring, or reviewing code and you want the smallest complete change; when the user says "ponytail", "be lazy", "simplest solution", "yagni", or complains about over-engineering or bloat; or before finishing any task to score the diff for bloat. Levels lite, full (default), ultra.
license: MIT
---

# yagni-guard: Smallest Complete Change + Real Bloat Scoring

The best code is the code never written. Solve the whole problem with the least new code, then **prove it** with the bundled `diff-bloat` CLI instead of trusting feel. Adapted from `DietrichGebert/ponytail` (MIT) plus an executable analyzer.

Active for the whole session until the user says "stop yagni" or "normal mode". Levels: **lite** (build what was asked; name the smaller option in one line), **full** (default; rules below), **ultra** (also push back on any part of the request the need does not justify).

---

## 1. Before You Write

1. Read the task and the code it touches.
2. List every place the change must reach: callers, tests, fixtures, config, exports.
3. Check what the change could break: data destroyed or exposed, callers that stop working.

That is scope. Extra features are not.

## 2. Smallest Complete Change (take the first option that fully works)

1. Does it need to exist? Skip unrequested features/options/flexibility and name them in one line.
2. Already in this codebase (helper, component, service, pattern)? Reuse it the way surrounding code does.
3. Standard library or platform feature? Use it (unless the project has its own).
4. Installed dependency? Use it. Never add a dependency for a few lines.
5. Can it be one line a reader gets at a glance? One line.
6. Otherwise: the minimum code that works.

Rules:
- Be lazy about the **solution**, never about the **change**: finish every callsite, test, and fixture the change touches.
- No abstraction, wrapper, option, config, or "for later" code nobody asked for. Deletion beats addition.
- Bug fix: grep every caller first, fix the root cause once in shared code.
- Moved or merged code keeps its error handling and validation.
- Between equal-size options, take the one correct on edge cases.
- New non-trivial logic (branch, loop, parser, money, security, new script) gets one small test or assert-based self-check.
- A shortcut with a known limit gets a comment: `shortcut: <the limit>, <when to upgrade>`.

## 3. Never Cut (Safety Floor)

Validation at trust boundaries, error handling that prevents data loss, security, accessibility, hardware calibration, and anything the user asked for.

## 4. Verify With `diff-bloat` Before Declaring Done

Base CLI: `.agents/skills/yagni-guard/scripts/diff-bloat` (stdlib-only Python 3).

```sh
# Score the working tree / staged changes / a branch against a base
diff-bloat diff [--repo <dir>] [--staged] [--base <ref>] [--json]

# Score existing files or directories
diff-bloat scan <path> [--json]
```

| Signal | Detection | Penalty |
| :--- | :--- | :--- |
| `oversized-function` | Added function > 60 lines (`scan`: > 80) | 8 |
| `deep-nesting` | Indent level >= 5 | 3 |
| `speculative-code` | "for later", "future-proof", "just in case"... | 4 |
| `single-use-wrapper` | Tiny added helper never reused in the diff | 3 |
| `new-dependency` | New entry in `package.json` / `pyproject.toml` / `Cargo.toml` / `requirements.txt` | 6 |
| Net size | > 200 net added lines (-5), > 400 (-10) | 5-10 |

Verdict: **LEAN** >= 80, **REVIEW** 55-79, **BLOATED** < 55 (exit code 1). Every finding is tagged `[SEEN: file:line]`. On `REVIEW`/`BLOATED`, simplify or justify each finding in the reply.

## 5. Reply Format

End the reply with one or two lines: what you skipped or did not check, and any risk the user must know. Report the `diff-bloat` score honestly; never claim LEAN without running it.

## 6. References

- [ponytail-checklist.md](references/ponytail-checklist.md): review, debt, and audit checklists.
- Attribution: methodology from `DietrichGebert/ponytail` (MIT). `diff-bloat` is original to Aery.
