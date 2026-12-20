---
name: cybersec
description: Use when inspecting codebases for vulnerabilities, auditing diffs/PRs, running trust-boundary security audits, auditing host posture or supply chain dependencies, triaging web/auth logs, or applying defensive security hardening patch recipes.
license: MIT
---

# cybersec v2: Trust-Boundary Security Audit & Hardening Framework

`cybersec` combines Aery's zero-dependency Python scanner/hardener with Cloudflare's MIT-licensed **`security-audit-skill`** (`scripts/cf-audit/`) for evidence-backed, low-false-positive audits.

---

## 1. Operating Modes (Choose First)

- **Guidance Mode (Default):** Focused questions, snippets, or quick triage. Answer inline with no heavy audit artifacts.
- **Diff Review Mode:** Security review of one commit, branch, PR, or uncommitted change. Run `cybersec diff-packet` and report only defects introduced by the change.
- **Full Unit Audit Mode:** Explicit codebase audit or pen-test request. Run `cybersec advise <repo>` first to inspect scope, warnings, and symlink policy, then `cybersec plan-units <repo>`.

---

## 2. Core Workflow: Trust-Boundary Proof + Hunter / Validator Split

1. **Turn 1 — Surface & Automated Recon:**
   - Run `cybersec scan <path>`, `cybersec deps <manifest>`, `cybersec host`, or `cybersec advise <repo> --json`.
   - Map entry points, auth guards, stored state, IPC/HTTP boundaries, and dangerous sinks.
2. **Turn 2 — Hunter Pass & Source-to-Sink Trace:**
   - Trace `lower-trust input -> intended control -> crossed boundary -> affected resource -> sink`.
   - Consult [Trust-Boundary Audit](references/trust-boundary-audit.md), [OWASP Top 10](references/owasp-top10.md), and [GTFOBins](references/gtfobins.md).
3. **Turn 3 — Adversarial Validator Pass:**
   - Challenge every candidate (ideally via a fresh Aery `subagent`) to actively *disprove* it: check framework defaults, upstream middleware, reachability, and same-principal authority.
   - Assign exactly one evidence tag to every claim:
     - **`[CONFIRMED: file:line]`** — Proven cross-boundary violation with concrete impact.
     - **`[NEEDS-VALIDATION: file:line]`** — Source-grounded hypothesis blocked by an external/deployment fact (assign **no severity**).
     - **`[POTENTIAL: file:line]`** — Suspicious sink needing runtime context.
     - **`[CLEAN: component]`** — Audited with verified defense controls in place.
4. **Turn 4 — Smallest Effective Fix & Verify:**
   - Apply targeted fixes at the last trusted decision point (`cybersec patch <recipe>` for standard patterns).
   - Re-run `cybersec scan` / `cybersec validate <findings.json>` and project tests.

**Never** report checklist deviations, style nits, or self-impact as vulnerabilities. Never probe live external services; keep any local reproduction offline (`npm_config_offline=true`, `CARGO_NET_OFFLINE=true`, `PIP_NO_INDEX=1`).

---

## 3. CLI Reference (`scripts/cybersec`)

Base path: `.agents/skills/cybersec/scripts/cybersec` (executable directly or via `python3`).

```sh
# Local SAST & high-entropy secret scanning
cybersec scan <path> [--deep] [--json]

# Dependency manifest & supply chain hook audit
cybersec deps <manifest> [--json]

# Host posture, listening ports, SUID/SGID GTFOBins audit
cybersec host [--json]

# Web access & auth log intrusion triage
cybersec triage <logfile> [--type=auto|web|auth] [--json]

# Production defensive patch recipes
cybersec patch <safe-path|sql-param|security-headers|timing-safe|rate-limiter> [--json]

# Cloudflare trust-boundary audit engine (scripts/cf-audit/)
cybersec advise <repo> [--request audit|change|deep] [--scope <path>] [--skip-symlinks] [--json]
cybersec plan-units <repo> [--scope <path>] [--skip-symlinks] [--out <dir>]
cybersec diff-packet [args...]
cybersec validate <findings.json> [args...]
```

### Command Matrix

| Subcommand | Target | Primary Checks |
| :--- | :--- | :--- |
| `scan` | File / directory | API keys, AWS creds, JWTs, private keys, SQLi, command injection, path traversal, weak crypto |
| `deps` | `package.json`, `requirements.txt`, `Pipfile`, `Cargo.toml` | Malicious install hooks, wildcards, untrusted index URLs |
| `host` | Local OS | Open TCP/UDP ports, GTFOBins SUID/SGID, world-writable paths, SSH posture |
| `triage` | Web / auth logs | Attacking IPs, 4xx/5xx anomalies, injection probes, SSH brute force |
| `patch` | Recipe name | Copy-pasteable Python & TypeScript hardening templates |
| `advise` | Git repo | Recommends audit mode, unit count, warnings, and domain companions |
| `plan-units` | Git repo | Deterministic ~12-file review units for parallel auditing |
| `diff-packet` | Git diff / branch | Bounded packet for diff-review mode |
| `validate` | `findings.json` | Validates structured findings against Cloudflare `report-schema.json` |

---

## 4. Defensive Playbooks

- **Leaked Secrets:** Revoke immediately at provider -> purge from git history (`git filter-repo`) -> isolate in `.env` (`chmod 600`, `.gitignore`) -> re-run `cybersec scan`.
- **Injections (SQL / Command / Path):** Use parameterized queries (`cybersec patch sql-param`), argument arrays with `shell=False` / `spawn()`, and canonicalized base-dir checks (`cybersec patch safe-path`).
- **Supply Chain:** Enforce `ignore-scripts=true` / `npm ci --ignore-scripts`, pin exact versions, keep committed lockfiles, run `cybersec deps`.
- **Severity Calibration:** Critical (unauth RCE / full DB / arbitrary ATO) > High (auth bypass / cross-tenant R/W / stored XSS) > Medium (narrow blast radius) > Low (non-secret leak) > Informational.

---

## 5. Reference Manuals

- **[Trust-Boundary Audit Methodology](references/trust-boundary-audit.md):** Cloudflare operating modes, 6-fact proof rule, Hunter/Validator split, severity anchors.
- **[OWASP Top 10 Reference](references/owasp-top10.md):** Vulnerability categories, payloads, and Python/TS mitigations.
- **[GTFOBins Manual](references/gtfobins.md):** Unix SUID/sudo breakout binaries and hardening steps.
- **Cloudflare Deep Companions (`scripts/cf-audit/`):** `ATTACK-CLASSES.md`, `HUNTING.md`, `DIFF-REVIEW.md`, `UNIT-REVIEW.md`, `AI-AND-LLM.md`, `DESKTOP-MOBILE-AND-LOCAL-IPC.md`, `WEB-PROTOCOL-AND-AUTH.md`, `DATA-ISOLATION-AND-LIFECYCLE.md`.

---

## 6. Attribution

Integrates zero-dependency audit scripts and methodology from Cloudflare's [`security-audit-skill`](https://github.com/cloudflare/security-audit-skill) under the MIT License (`scripts/cf-audit/LICENSE`).
