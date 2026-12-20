# Ponytail Checklist (YAGNI Review, Debt, Audit)

Distilled from `DietrichGebert/ponytail` (MIT). Use during review or before finishing a change.

## Review (per diff)
- [ ] Does every added line serve the stated task? Name anything skipped in one line.
- [ ] Is there an existing helper/component/pattern in this codebase that already does it?
- [ ] Could stdlib or a platform feature replace new code? Could an installed dependency?
- [ ] Any new dependency added for only a few lines? Remove it.
- [ ] Any wrapper/abstraction/option/config/boilerplate with exactly one caller or "for later"? Inline or delete.
- [ ] Any new function > 60 lines or nesting >= 5 levels? Split or flatten.
- [ ] Did moved/merged code keep its validation and error handling?
- [ ] Is there one small test or assert-based self-check for new non-trivial logic (branch, loop, parser, money, security)?

## Debt (known shortcuts)
Mark deliberate shortcuts in a code comment: `shortcut: <the limit>, <when to upgrade>`.
Track them; revisit when the stated upgrade trigger occurs.

## Audit (whole area)
- [ ] Unused exports, dead flags, single-use abstractions, speculative extension points.
- [ ] Duplicate logic that a single shared helper would remove.
- [ ] Net lines: could the same behavior ship with fewer lines than today?

## Never cut
Validation at trust boundaries, error handling that prevents data loss, security, accessibility, hardware calibration, anything the user explicitly asked for.
