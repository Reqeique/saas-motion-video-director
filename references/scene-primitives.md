# Scene Primitives Library (30fps)

Use these 7 modular scene blueprints to assemble any 20-95s AI SaaS motion video.

## P1_KINETIC_BLUR_RACK

- **Duration**: 1.2-2.4s (36-72 frames)
- **Use**: Hook, act transitions, high-impact 1-5 word statements.
- **Layer Stack**:
  1. Solid `#000000` or `#FFFFFF` canvas
  2. Off-axis radial gradient orb (`blur: 120px`, drifting 20px)
  3. Centered geometric sans text (`96-148px`, `-0.04em` tracking)
- **Motion**: Stagger each word by 4 frames (`blur: 16px -> 0px`, `opacity: 0.25 -> 1`, `scale: 0.96 -> 1`, `cubic-bezier(0.16,1,0.3,1)`).
- **SFX**: `sub_hit_low` on frame 0; `whoosh_filtered` 4 frames before exit.

## P2_PROMPT_MACRO_TYPE

- **Duration**: 2.5-6.0s (75-180 frames)
- **Use**: Starting an agent workflow without showing cluttered chrome.
- **Layer Stack**:
  1. Clean `#FAFAFA` or `#FFFFFF` backdrop
  2. Floating rounded command bar (`radius: 20px`, `scale: 1.6x-2.0x`) with context selector pills (e.g., workspace/model dropdown)
  3. Blinking caret + typed user prompt (`18-26 chars/sec`)
- **Motion**: Bar enters `translateY: 40px -> 0`, subtle `scale: 1.0 -> 1.03` push-in while typing, submit button pulses on Enter.
- **SFX**: `keystroke_soft` on every 2nd character; `ui_click_crisp` on submit.

## P3_AGENT_APPROVAL_STACK

- **Duration**: 3.0-8.5s (90-255 frames)
- **Use**: Showing AI reasoning, tool calls, and human-in-the-loop actions (Apollo/EliseAI pattern).
- **Layer Stack**:
  1. Pure `#FAFAFA` canvas
  2. Vertical stack of 2-3 action cards (`radius: 16px`, completed upper card dimmed to `opacity: 0.42`, active card at `1.0` with `1.5px` accent border)
  3. macOS arrow cursor (`36px`)
- **Motion**: Active card slides up (`320ms`), cursor travels on quadratic bezier (`340ms`) to primary CTA ("Allow"/"Send"), button squashes (`1 -> 0.92 -> 1`, `140ms`), label flips to muted "Sent", next card promotes upward.
- **SFX**: `spinner_tick` on reasoning; `ui_click_crisp` + `chime_confirm` on CTA click.

## P4_2_5D_TILT_SHIFT_UI

- **Duration**: 2.0-4.5s (60-135 frames)
- **Use**: Hero dashboard reveals, multi-channel convergence, workflow builder scale (Numtera pattern).
- **Layer Stack**:
  1. Radial glow backdrop (`primary_accent` -> `#FFFFFF` or `#06152B`)
  2. Rebuilt vector UI plane with `perspective(1200px) rotateX(8deg) rotateY(-12deg) rotateZ(-3deg)`
  3. Peripheral tilt-shift mask (`blur: 8-12px` outside middle 45% focal band)
- **Motion**: Continuous slow orbit (`rotateY: -14deg -> -6deg`) + highlight pulse on focal widget.
- **SFX**: `riser_soft` leading in; `chip_pop` on highlighted widget.

## P5_MOBILE_CHAT_STREAM

- **Duration**: 3.5-10.5s (105-315 frames)
- **Use**: Mobile-first AI assistants and visual/commerce generators (Gabi pattern).
- **Layer Stack**:
  1. Pure `#000000` canvas
  2. Minimalist dark-bezel phone frame centered (`height: 84%`, `radius: 44px`)
  3. Scrolling chat thread: editorial serif agent replies + geometric sans user prompt pills + inline generated product cards + sticky bottom CTA ("Produce" / "Drop")
- **Motion**: Macro zoom (`1.35x`) into active message bubble, smooth spring scroll (`400ms`) as each visual card renders, zoom-out on final CTA tap.
- **SFX**: `token_stream` subtle ticks; `chip_pop` on asset card reveal; `ui_click_crisp` on CTA.

## P6_CONTRAST_POLARITY_SNAP

- **Duration**: 1.8-3.6s (54-108 frames)
- **Use**: Old-way vs new-way positioning ("They close tickets" -> "Auto-resolved").
- **Layer Stack**:
  1. Hard polarity flip between `#FFFFFF` (old way, stark black sans) and `#06152B` / `#000000` (new way, glowing white/accent sans)
- **Motion**: 0-frame hard cut on SFX onset; optional 1.06x punch-scale on impact word.
- **SFX**: `sub_hit_low` on flip frame.

## P7_LOGO_LOCK_OUTRO

- **Duration**: 2.5-5.0s (75-150 frames)
- **Use**: Clean final brand stamp.
- **Layer Stack**:
  1. Solid dark or light backdrop with subtle radial halo
  2. Centered brand icon (`scale: 0.85 -> 1.0`, spring) + wordmark + 3-6 word tagline fading in 8 frames later
- **Motion**: Settle by 60% of shot duration; hold clean with 1% micro-scale drift, then cut/fade to solid frame.
- **SFX**: `chime_confirm` + music tail decay.
