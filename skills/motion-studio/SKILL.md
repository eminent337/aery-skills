---
name: motion-studio
description: Use when creating, checking, previewing, or rendering deterministic HTML/CSS/JS motion graphics, product launch intros, animated explainers, title cards, captions, or vertical/square social video clips to MP4 locally via Chromium CDP and ffmpeg (zero telemetry, zero npm installs).
license: MIT
---

# motion-studio: Zero-Telemetry Deterministic HTML → MP4 Renderer

Build frame-accurate product launch videos, animated explainers, title cards, and LinkedIn/Shorts clips using plain HTML/CSS/JS driven by a deterministic clock (`window.__motion.seek(t)`), rendered locally via headless Chromium CDP + `ffmpeg` (auto-detects `h264_nvenc` GPU or `libx264` CPU).

**Zero telemetry, zero cloud upsells, zero npm installs.**

---

## 1. The 3-Turn Video Workflow

Base CLI: `MOTION=.agents/skills/motion-studio/scripts/motion-studio`

### Turn 1: Doctor & Scaffold
```sh
$MOTION doctor --json
$MOTION init <dir> --preset landscape|vertical|square --style dark|editorial --title "<Title>" --subtitle "<Subtitle>" --duration 6 --fps 30
```
Edit `index.html`, `scene.css`, and `timeline.js` to tell the product story. Follow [references/motion-contract.md](references/motion-contract.md) (all motion is a pure function of `t`).

### Turn 2: Contract Check & Keyframe Preview
```sh
# Enforce deterministic timeline, CSS, and asset rules
$MOTION check <dir>

# Render keyframe PNGs BEFORE running the full encode
$MOTION preview <dir> --out <dir>/preview --at 0,25%,50%,75%,100%
```
Inspect the rendered PNGs visually to verify typography, safe margins (80% title-safe), contrast, and pacing.

### Turn 3: Full MP4 Render & Verify
```sh
$MOTION render <dir> --out <dir>/output.mp4 --fps 30 --encoder auto --crf 18 --json
```
Verify the returned `ffprobe` metadata (`width`, `height`, `codec_name`, `duration`, `size`).

---

## 2. CLI Command Matrix

| Command | Purpose | Key Flags |
| :--- | :--- | :--- |
| `motion-studio doctor` | Verify Node >=22 (WebSocket), Chromium, `ffmpeg`, `ffprobe`, NVENC | `--json` |
| `motion-studio init <dir>` | Scaffold deterministic HTML/CSS/JS scene | `--preset landscape\|vertical\|square`, `--style dark\|editorial`, `--title`, `--subtitle`, `--duration`, `--fps` |
| `motion-studio check <dir>` | Static validator for the 12-rule deterministic contract | `--json` |
| `motion-studio preview <dir>` | Capture PNG keyframes via raw Chromium CDP | `--out <dir>`, `--at 0,25%,50%,75%,100%`, `--width`, `--height`, `--json` |
| `motion-studio render <dir>` | Step frame-by-frame and pipe PNGs into `ffmpeg` | `--out <file.mp4>`, `--fps`, `--duration`, `--encoder auto\|x264\|nvenc`, `--crf`, `--no-check`, `--json` |

---

## 3. Core Rules (Summary)

- Every visual state must be a pure function of timeline time `t` (`window.__motion.seek(t)` or `window.__timelines`).
- Never use `Date.now()`, `performance.now()`, `Math.random()`, `setTimeout`, or `setInterval`.
- Never use `transition: all` or animate `left`/`top`/`width`/`height` — animate `transform` and `opacity` only.
- Keep all critical text inside the **80% title-safe box** and actions inside the **90% action-safe box**.
- Keep local assets under `assets/` with relative paths; avoid external CDNs for offline reproducibility.
- Never expose closed-source project source code in public promo videos (showcase workflows, visuals, and outcomes).

---

## 4. Pairing With Aery Bots & Skills

- Pair with **`linkedin-demo-studio`** to wrap live product recordings with crisp `motion-studio` intro/outro cards.
- Pair with **`@socialbot`** and **`ai-humanizer`** (`rewrite` + `detect` = 0% AI, 0 AI dashes) before queuing LinkedIn approval.
- Pair with **`frontend-design-system`** (`ui-studio`) to match palette tokens and WCAG contrast inside video scenes.

---

## 5. References & Inspiration

- **[Motion Contract & Seam Hygiene](references/motion-contract.md):** Full 12-rule deterministic contract, safe zones, easing curves, `seam-gate` velocity rules, and `ffmpeg` concat recipe.
- Timeline determinism contract adapted from [`heygen-com/hyperframes`](https://github.com/heygen-com/hyperframes) (reimplemented cleanly from scratch with zero telemetry or external dependencies).
