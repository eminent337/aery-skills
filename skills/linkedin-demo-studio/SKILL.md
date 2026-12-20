---
name: linkedin-demo-studio
description: Use when recording live GPU 60fps Hyprland product demo videos, editing LinkedIn showcase clips with ffmpeg, or drafting and publishing LinkedIn posts via Aery's logged-in profile.
---

# LinkedIn Demo Video & Post Studio (`linkedin-demo-studio`)

Battle-tested workflow for capturing crisp 60fps real-app demos on Hyprland/Wayland, cutting tight LinkedIn showcase videos, and publishing human-toned posts safely (used by both Aery and `@socialbot`).

## 1. Real GPU 60fps Capture (Avoid Headless SwiftShader)
Always record the **real GPU-accelerated desktop app** — never headless Chromium/Playwright SwiftShader for 3D/WebGL apps:

1. **Focus & fullscreen target window** (Hyprland Lua dispatcher syntax):
   ```sh
   hyprctl dispatch 'hl.dsp.focus({window = "class:aerynel-desktop"})'
   hyprctl dispatch 'hl.dsp.window.fullscreen(0)'
   ```
2. **Start `wf-recorder`** (60fps, hardware-ready H.264):
   ```sh
   wf-recorder -r 60 -c libx264 -f raw_demo.mp4
   ```
3. **Drive real pointer/keyboard actions smoothly:**
   - `ydotool` absolute coordinates use **`0.5×` scaling on 1920×1080**:
     ```sh
     YDOTOOL_SOCKET=/run/user/1000/.ydotool_socket ydotool mousemove -a -x <px_x/2> -y <px_y/2>
     ```
   - Type cleanly with `wtype "prompt text"`.
4. **Finalize MP4 cleanly (CRITICAL):**
   - Stop `wf-recorder` with **`kill -INT <pid>`** (NEVER `SIGKILL` — it skips writing the `moov` atom).
   - Wait **3–4 seconds** before reading or transcoding `raw_demo.mp4`.

## 2. FFmpeg Post-Production
- Speed-ramp slow waits (e.g., 2×–6×) so the final LinkedIn clip lands tightly around **20–45 seconds** at `1920x1080`, `60fps`, `h264`, `yuv420p`, `+faststart`.
- **Safe `drawtext` glyphs:** `NotoSans-Bold.ttf` renders Unicode arrows (`→`) as empty boxes (`□`). Stick to ASCII (`-`, `|`, `:`).
- Extract a sharp cover thumbnail PNG (`aerynel_cover.png`) from the peak visual frame.
- Verify output duration, codec, resolution, and file size with `ffprobe` before posting.

## 3. LinkedIn Copy & Confidentiality Rules
1. **Opening hook (<145 characters):** Write a crisp, concrete first sentence that lands **above LinkedIn's `...more` fold** on video posts.
2. **Sell the outcome, not the toolbar:** Lead with what the workflow solves (e.g., AI autonomously running an engineering study), not a list of menu buttons.
3. **Confidentiality:** **NEVER** expose private/closed-source code, internal ports, tokens, or repo links (keep Aerynel source closed).
4. **Mandatory `ai-humanizer` gate:**
   - Run `ai-humanizer rewrite <draft>`
   - Verify with `ai-humanizer detect <output>` → require **0% AI probability and 0 AI dashes** before showing/publishing.

## 4. Publishing Safety Gate
- **Always** queue external LinkedIn posts for explicit approval first (`bot(action="queue_approval", handle="socialbot", action_type="linkedin_post", ...)`).
- Publish via Aery's persistent logged-in LinkedIn profile (`~/.aery/agent/linkedin-browser-profile`) and `createLinkedInPost` in `aery/packages/coding-agent/src/connectors/linkedin-browser.ts` — verify no stale `SingletonLock` remains afterward.

## 5. Pre-Publish Checklist
- [ ] Real GPU capture (`wf-recorder` stopped with `SIGINT`, `moov` intact).
- [ ] `ffprobe` confirms H.264 `yuv420p`, crisp aspect/fps, reasonable size.
- [ ] No missing font boxes (`□`) or leaked secrets/source code in frames.
- [ ] Opening sentence `< 145` chars, `ai-humanizer detect` passed (0% AI, 0 AI dashes).
- [ ] Explicit user approval granted before live publish.
