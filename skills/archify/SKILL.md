---
name: archify
description: Use when visualizing codebases, systems, PR diffs, or plans as validated standalone HTML/SVG diagrams (architecture, workflow, sequence, dataflow, lifecycle, ERD, class, tree, timeline, waterfall), running local repository coupling/cycle analysis, or building on-demand explainer pages.
license: Apache-2.0
---

# archify: Evidence-Backed Architecture & System Diagrammer

Turn any codebase, protocol, PR diff, or plan into a **validated, interactive standalone HTML or static SVG diagram** using the bundled zero-install Node engine (`scripts/archify`).

**Zero-nag defaults for Aery:**
- **Explainer mode is strictly on-demand only.** Never auto-generate or proactively offer unsolicited explainer pages unless the user explicitly asks for a page/explainer.
- **No update nags.** Do not emit upstream version-update banners unless the user asks to check updates.

---

## 1. Evidence Discipline (`leanai`-Grade)

When diagramming a real repository:
1. Never invent components, routes, tables, or guards that are not present in repo source.
2. Start with `archify draft ... --repo-root <repo>` and inspect `EVIDENCE.md` excerpts; expand missing lines before writing edges.
3. Tag every key claim or verification note with `[SEEN: file:line]`, `[INFERRED]`, or `[UNKNOWN]`.
4. Always show the **decisive guard / failure path and outcome**, not only the happy path.

---

## 2. 10-Diagram Type Router

| Type | Use For | Schema | Example |
| :--- | :--- | :--- | :--- |
| `architecture` | Components, services, IPC/cloud/security boundaries | `schemas/architecture.schema.json` | `examples/web-app-auto.architecture.json` |
| `workflow` | Processes, approval gates, tool calls, CI/CD | `schemas/workflow.schema.json` | `examples/agent-tool-call.workflow.json` |
| `sequence` | API call chains, request lifecycles, async traces | `schemas/sequence.schema.json` | `examples/cache-miss-request.sequence.json` |
| `dataflow` | Pipelines, ETL/ELT, lineage, consumers | `schemas/dataflow.schema.json` | `examples/product-analytics.dataflow.json` |
| `lifecycle` | State/status transitions, retries, terminal states | `schemas/lifecycle.schema.json` | `examples/deployment-release.lifecycle.json` |
| `erd` | Tables, entities, PK/FK/UK keys, cardinality | `schemas/erd.schema.json` | `examples/orders.erd.json` |
| `class` | Classes, interfaces, selected members, relations | `schemas/class.schema.json` | `examples/payments.class.json` |
| `tree` | Single-parent module, capability, or org trees | `schemas/tree.schema.json` | `examples/payment-platform.tree.json` |
| `timeline` | Chronological events, incidents, release histories | `schemas/timeline.schema.json` | `examples/payment-incident.timeline.json` |
| `waterfall` | Span durations, overlap, and nesting on a clock | `schemas/waterfall.schema.json` | `examples/checkout-request.waterfall.json` |

If the right diagram type is ambiguous:
```sh
.agents/skills/archify/scripts/archify guide "<scenario>" --json
```

---

## 3. Core 3-Turn Workflows

Base CLI: `ARCHIFY=.agents/skills/archify/scripts/archify`

### A. Repository-Backed Native Diagram
Keep artifacts together in a fresh `.archify/<type>-<slug>-<YYYYMMDD-HHMMSS>/` folder.
```sh
# Turn 1: Inspect contract & gather repo evidence
$ARCHIFY guide --draft <type>
$ARCHIFY draft <type> --repo-root <repo> --brief "<question>" [--scope <dir>] [--entry <path-or-symbol>]

# Turn 2: Write candidate.json grounded in EVIDENCE.md (expand missing lines if needed)
$ARCHIFY draft --session <session-file> --expand src/file.ts:20-60

# Turn 3: Validate, deliver, check, and verify via finalize
$ARCHIFY finalize <type> <candidate.json> <output.html> --repo-root <repo> --quality showcase --json
```
A non-zero exit is never success — read the compact diagnostic and repair the failed gate before claiming delivery.

### B. Static SVG Export (for READMEs & Docs)
```sh
node .agents/skills/archify/bin/export-svg.mjs <diagram.html> <output.svg> [auto|light|dark]
```

### C. Local Repository Code Analysis (Coupling, Cycles, Hotspots)
No candidate JSON required:
```sh
$ARCHIFY code-analysis prepare <repo-root> --out <analysis-dir> [--language ts|py|java|go|rust|c|cpp]
```
Outputs `analysis/repo.analysis.html` with module dependency health, cycles, layer violations, and hotspots.

### D. PR / Diff Visual Review & On-Demand Extras
- **PR / `git diff` diagram:** Read [references/pr-review.md](references/pr-review.md) and use `$ARCHIFY pr validate|build|attach`.
- **Guided walkthrough / SVG / video:** Read [references/story-authoring.md](references/story-authoring.md) and use `$ARCHIFY story ...`.
- **One-page Explainer (only when explicitly requested):** Read [references/explainer-authoring.md](references/explainer-authoring.md) and run `$ARCHIFY finalize explainer ...`.

---

## 4. Mermaid Conversion Rules

Never dump Mermaid styling mechanically — map topology into fresh native JSON:
- `flowchart` / `graph` -> `workflow` (or `architecture` for component maps)
- `sequenceDiagram` -> `sequence`
- `stateDiagram` -> `lifecycle`
- `erDiagram` -> `erd`
- `classDiagram` -> `class`

---

## 5. Diagnostics & References

```sh
$ARCHIFY doctor
```

Key manuals inside `references/`:
- [references/repository-authoring.md](references/repository-authoring.md) — evidence extraction, compact graphs, reader checks
- [references/authoring-defaults.md](references/authoring-defaults.md) — shared defaults and ERD rules
- [references/delivery-contract.md](references/delivery-contract.md) — repair loops, provenance, optional capture evidence
- [references/architecture-layout-repair.md](references/architecture-layout-repair.md) — fixing tangled routes

---

## 6. Attribution

Powered by the zero-install runtime from [`tt-a1i/archify`](https://github.com/tt-a1i/archify) under the Apache-2.0 License (`LICENSE`, `NOTICE`, `THIRD_PARTY_NOTICES.md`).
