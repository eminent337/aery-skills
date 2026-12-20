---
name: frontend-design-system
description: Use when designing, building, auditing, polishing, or unslopping web UIs, dashboards, landing pages, design tokens, component libraries, or DESIGN.md systems. Ships zero-telemetry CLI engines for BM25 design-system/token search (ui-studio search), mechanical anti-slop linting (ui-studio sloplint), WCAG contrast verification (ui-studio contrast), live snapshots, and Unslop morph stories.
license: MIT + CC-BY-4.0
---

# frontend-design-system v2: Intentional UI Engine & Anti-Slop Studio

Build cohesive, intentional, accessible interfaces — never generic AI template defaults. Powered locally by four real zero-telemetry engines unified under `scripts/ui-studio`: **UI/UX Pro Max** (BM25 palette/typography/UX search + W3C CSS/DTCG tokens), **Hallmark** (`sloplint.mjs` mechanical gate checker), **Unslop** (9-pass redline + `snapshot.mjs`/`story.mjs`), and **Impeccable** (4 surface modes + craft floor).

---

## 1. Pick the Surface Mode First

Choose the mode from the surface, not the company:
- **Persuade** (landing pages, pricing, launches): bold hierarchy, real product visuals, one clear action.
- **Operate** (dashboards, apps, tools, settings): scanability, quiet neutral chrome, dense tabular alignment.
- **Read** (docs, reports, articles): comprehension first, 65–75ch measure, calm spacing.
- **Experience** (portfolios, showcases): the artifact leads, chrome recedes.

**Core rules:** The user's brief wins over defaults. **Refinement preserves** the incumbent brand/layout; **redesign replaces** it cleanly rather than polishing a discarded look.

---

## 2. The 3-Turn UI Workflow

### Turn 1: Recon, Search & Direction Contract
1. Inspect existing tokens (`tokens.css`, `DESIGN.md`, `tailwind.config.*`) before changing anything.
2. For new surfaces or visual directions, query the local BM25 dataset (no network required):
   ```sh
   ui-studio search "<product type> <tone>" --design-system --tokens css
   ```
   Optional dials: `--variance <1-10> --motion <1-10> --density <1-10>`. Narrow domain queries: `--domain style|color|typography|ux|chart|icons|gsap` or `--stack react|nextjs|html-tailwind|shadcn|...`.
3. Lock a 5-line **Direction** (from Unslop) before editing:
   - **Product** (what it does, for whom), **Character** (2–3 concrete words; never "clean/modern/sleek/premium"), **World** (material/setting that tints neutrals & accent), **Moments** (1–2 rich focal elements), **Signature** (1 consistent product-specific detail).

### Turn 2: Build or 9-Pass Unslop Redline
When building or refactoring UI, apply passes strictly in order:
1. **Spacing** — 4px/8px grid; same thing, same size; tighter inside groups than between groups.
2. **Color** — One tinted neutral ramp, 3 text roles (`primary`, `secondary`, `muted`), 1 quiet accent, semantic colors only for meaning.
3. **Icons** — One icon set (16/18px, 1.5 stroke); zero emojis used as UI icons.
4. **Copy** — Plain product-specific headlines, no exclamation marks, no hype words (`supercharge`, `seamless`, `unlock`, `magic`), no invented metrics/logos/quotes.
5. **Type** — 1–2 font families max, weights 400–600, sentence case everywhere (no tracked uppercase eyebrows), `tabular-nums` for numbers.
6. **Layout** — Real app/viewport proportions, hero headline + summary + primary action visible at `1280×800`, `minmax(0, 1fr)` on image grid tracks.
7. **Details** — Nested radius math (`inner = outer - padding`), quiet hairlines, visible `:focus-visible`, hairline/surface active states.
8. **Visuals** — Real product previews, charts, or media; delete floating blobs, orbs, glows, and hand-drawn fake OS windows.
9. **Motion** — Animate `transform`/`opacity` only (never `transition: all` or `width`/`height`/`top`/`left`), include `prefers-reduced-motion: reduce`, remove idle pulsing.

### Turn 3: Mechanical Verification & Contrast Gate
Run the bundled checks and fix every `FAIL` before reporting completion:
```sh
# 1. Mechanical anti-slop gate (reads .html, .css, .jsx, .tsx, .vue, .svelte, .astro)
ui-studio sloplint <path-or-dir> --scope app|page|component

# 2. Numeric WCAG AA/AAA contrast verification
ui-studio contrast --css path/to/tokens.css
ui-studio contrast --pair "#f8fafc:#0f172a" --pair "#94a3b8:#0f172a"
```
Verify live layout at desktop (`1280×800`) and mobile (`390×844`) viewports when a server or file is available.

---

## 3. Non-Waivable Craft Floor (12 Rules)

1. All colors and font families go through `:root` / theme tokens — no raw hex soup in components.
2. Never `transition: all`. Never animate `width`, `height`, `top`, or `left`.
3. Every interactive element has visible `:focus-visible` and full states (default, hover, focus, active, disabled, loading, empty, error).
4. Every animation respects `@media (prefers-reduced-motion: reduce)`.
5. Normal text contrast **>= 4.5:1**; large text & UI controls **>= 3.0:1**.
6. `overflow-x: clip` on `html`/`body` (avoid `100vw` horizontal overflow traps).
7. Never purple-to-blue/pink default gradients, gradient text, nested card-inside-card soup, or decorative status dots/blobs.
8. Never eyebrow kickers in tracked ALL-CAPS or small caps above headings.
9. Never emojis standing in for UI icons; use one consistent SVG icon set.
10. Never fabricate metrics, customer counts, testimonials, or logo walls.
11. One primary button style, consistent radius scale, `tabular-nums` on figures.
12. Tag verified UI audit findings with `[SEEN: file:line]` rather than vague claims.

---

## 4. CLI Reference (`scripts/ui-studio`)

Base path: `.agents/skills/frontend-design-system/scripts/ui-studio` (executable directly or via `python3`).

| Command | Purpose | Example |
| :--- | :--- | :--- |
| `ui-studio search` | Local BM25 search over 80 styles, 194 palettes, 74 font pairings, 141 UX rules, 23 stacks + CSS/DTCG tokens | `ui-studio search "saas dashboard dark" --design-system --tokens css` |
| `ui-studio sloplint` | Hallmark zero-dep CSS/HTML/JSX/Tailwind anti-slop linter (`FAIL` / `REFLEX` / `WARN`) | `ui-studio sloplint src/ --scope app --json` |
| `ui-studio contrast` | Numeric WCAG AA/AAA luminance ratio audit for pairs or CSS token files | `ui-studio contrast --css src/tokens.css` |
| `ui-studio capture` | Capture live page screenshots | `ui-studio capture http://127.0.0.1:5173 --out shots/` |
| `ui-studio snapshot` | Save a live URL or local HTML file into standalone HTML | `ui-studio snapshot https://example.com out.html` |
| `ui-studio story` | Render step-by-step Unslop CSS-morph MP4 (requires Playwright + `ffmpeg`) | `ui-studio story story.html out.mp4` |

---

## 5. Reference Manuals

- **[Hallmark Gates](references/hallmark-gates.md):** Full Floor, Reflex, and Finish gate IDs emitted by `ui-studio sloplint`.
- **[Unslop Signs](references/unslop-signs.md):** Complete catalog of AI-generated UI tells for redline audits.
- **[Unslop Tokens](references/unslop-tokens.md):** Concrete spacing, neutral ramp, type, radius, and motion token scales.
- **[Surface Modes & Craft Floor](references/surface-modes.md):** Impeccable's 4 modes (`Persuade`, `Operate`, `Read`, `Experience`) and visual verification checklist.

---

## 6. Attribution

Combines local zero-telemetry components adapted from **Hallmark** (Together AI), **UI/UX Pro Max** (`nextlevelbuilder/ui-ux-pro-max-skill`), **Unslop** by Damir Sokolovsky (`@heydamir`, CC-BY-4.0 — keep credit in any copy or adaptation of `story.mjs`/unslop references), and **Impeccable** (`pbakaus/impeccable`).
