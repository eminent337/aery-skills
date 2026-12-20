# Deterministic Motion Contract (`motion-studio`)

Distilled from the deterministic HTML-timeline contract of HyperFrames (zero telemetry, zero cloud upsells) and `seam-gate` transition hygiene.

## 1. The 12 Deterministic Rules

1. Root `#root` declares `data-duration` (seconds), `data-fps`, `data-width`, and `data-height`.
2. Every timed element uses `class="clip"`, `data-start`, and `data-duration` in seconds.
3. Register one deterministic entry point after setup:
   - `window.__motion = { duration, fps, width, height, seek(t) }`
   - and/or `window.__timelines = { root: { time(t), seek(t), progress(p) } }`.
4. **No `Date.now()`, `performance.now()`, unseeded `Math.random()`, `setTimeout`, or `setInterval`.** Every visible pixel is a pure function of `t`.
5. **No `transition: all`.** Never animate `left`, `top`, `width`, or `height` — animate `transform` (`translate3d`, `scale`) and `opacity` only.
6. Never call `.play()` / `.pause()` directly on media; drive timing deterministically from `t`.
7. Every `<audio>` tag carries a unique `id`.
8. Local assets live under `assets/...` with relative paths (no leading `/`) so static HTTP serving works identically everywhere.
9. Avoid external CDN font/script fetches inside render scenes — bundle locally or use reliable installed system stacks.
10. Keep all interactive/action elements inside the **90% action-safe box** and headlines/captions inside the **80% title-safe box**.
11. End animations cleanly just before `data-duration` so the final frame holds or exits smoothly without popping.
12. Always run `motion-studio check` and visually inspect `motion-studio preview` PNGs before running a full MP4 `render`.

## 2. Presets & Safe Zones

| Preset | Dimensions | Use Case | Title-Safe Inset |
| :--- | :--- | :--- | :--- |
| `landscape` | `1920×1080` | LinkedIn video posts, YouTube, product demos | `10%` (`192×108px`) |
| `vertical` | `1080×1920` | Shorts, Reels, mobile vertical clips | `10%` (avoid bottom UI overlay zone) |
| `square` | `1080×1080` | Social cards, before/after unslop loops | `10%` (`108px`) |

## 3. Easing & Seam Hygiene

- Default entrance: exponential ease-out (`1 - 2^(-10x)`), `0.45–0.70s`.
- Exit: quick ease-out in the final `10–15%` of clip duration.
- **Velocity Continuity (from `seam-gate`):** When cutting between two scenes on the same motion axis, match exit and entry direction and keep entry/exit speed ratio within `<= 3:1` so cuts feel intentional rather than jarring.
- Keep `<= 1` dominant motion beat per shot; avoid idle bouncing/pulsing.

## 4. Combining With `linkedin-demo-studio`

1. Render crisp intro title card (`intro.mp4`) and outro callout (`outro.mp4`) with `motion-studio`.
2. Record real live product footage (`demo.mp4`, e.g., Aerynel working live — keeping source code private) via `linkedin-demo-studio`.
3. Concatenate or speed-ramp with `ffmpeg` (`-filter_complex` concat + `libx264 -pix_fmt yuv420p -movflags +faststart`).
4. Pass copy to `@socialbot` / `ai-humanizer` (`rewrite` + `detect` = 0% AI, 0 AI dashes) before queuing approval.
