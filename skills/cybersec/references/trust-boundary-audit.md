# Trust-Boundary Audit Methodology (Cloudflare `security-audit-skill`)

Adapted from Cloudflare's MIT-licensed `security-audit-skill` (`scripts/cf-audit/LICENSE`). Use alongside `scripts/cybersec` to eliminate false positives and checklist noise.

## 1. Choose the Operating Mode First

- **Guidance Mode (Default):** Focused security questions, single snippets, or triage. Answer inline; do not generate heavy audit directories.
- **Diff Review Mode:** One commit, branch, PR, or uncommitted patch. Run `cybersec diff-packet` to isolate the changed surface and review only regressions introduced by the change.
- **Unit Review Mode (Full Audit):** Explicit codebase audit or pen-test request. Run `cybersec advise <repo>` first to inspect scope, warnings, and cost; then `cybersec plan-units <repo>` to partition into reviewable units.
- **Threat Model Draft:** When no `THREAT-MODEL.md` exists, document assumed attackers, trust boundaries, assets, and invariants before hunting.

## 2. The Trust-Boundary Proof Rule

Never elevate a missing best practice, style issue, or self-impact into a vulnerability. Every candidate finding MUST specify all six facts:

1. **Lower-trust principal** (who initiates the input/action)
2. **Accepted input or action** (entry point, route, IPC command, file, CLI arg)
3. **Intended control** (auth check, allowlist, parameterization, sandbox, origin guard)
4. **Crossed trust boundary** (exact transition where trust changes)
5. **Affected principal or resource** (whose data/process/secret is reached)
6. **Concrete observed result** (minimum source-proven or locally reproduced effect)

If a decisive fact depends on external deployment/proxy config not visible in source, mark it **`[NEEDS-VALIDATION: file:line]`** with the exact missing fact and NO severity.

## 3. Hunter / Validator Adversarial Split

1. **Hunter Pass:** Trace source -> validation -> sink; collect structured candidate findings (file, line, boundary, exploit path, smallest fix).
2. **Validator Pass (Independent):** Use a fresh pass or Aery `subagent` acting strictly as devil's advocate. Try to *disprove* every candidate:
   - Is the input actually controlled by a lower-trust principal?
   - Does an upstream middleware, framework default, or type invariant block it?
   - Is the sink unreachable or same-principal only?
3. Promote to **`[CONFIRMED: file:line]`** only if the candidate survives validation. Drop refuted claims or downgrade unproven runtime assumptions to `[NEEDS-VALIDATION: file:line]`.

## 4. Severity Calibration Anchors

- **Critical:** Unauthenticated RCE, full datastore compromise, or arbitrary account takeover.
- **High:** Full defeat of an explicit security control (auth bypass, cross-tenant R/W, stored XSS affecting others, authenticated RCE, unauth remote DoS of shared service).
- **Medium:** Real boundary violation with limited blast radius, uncommon preconditions, or narrow resource impact.
- **Low:** Non-secret internal disclosure or minimal gain requiring sustained effort.
- **Informational:** Confirmed minimal-impact prerequisite useful inside a chain.

## 5. Safe Execution Rules

- Source inspection is read-only; never probe live/deployed endpoints or external services.
- Run target builds/tests/reproductions only offline (`npm_config_offline=true`, `CARGO_NET_OFFLINE=true`, `PIP_NO_INDEX=1`) with dummy fixtures and no credentials.
- Prefer the **smallest effective fix** at the last trusted decision point plus a targeted regression test.

## 6. Deep Companion Manuals (`scripts/cf-audit/`)

- `ATTACK-CLASSES.md`, `HUNTING.md`, `VALIDATION-AND-REPORTING.md`, `DIFF-REVIEW.md`, `UNIT-REVIEW.md`
- Domain specialists: `WEB-PROTOCOL-AND-AUTH.md`, `AI-AND-LLM.md`, `DESKTOP-MOBILE-AND-LOCAL-IPC.md`, `DATA-ISOLATION-AND-LIFECYCLE.md`, `SUPPLY-CHAIN-AND-RELEASE.md`
