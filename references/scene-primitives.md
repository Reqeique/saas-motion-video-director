# Scene Primitives Library (30fps)

Use these 12 modular scene blueprints (verified via optical-flow and peak-frame inspection) to assemble any 20-95s AI SaaS motion video.

## P1_KINETIC_BLUR_RACK

- **Duration**: 1.2-2.4s (36-72 frames)
- **Layer Stack**: Solid `#000000`/`#FFFFFF` canvas -> drifting off-axis radial orb (`blur: 120px`) -> centered geometric sans (`96-148px`, `-0.04em`).
- **Motion**: Word stagger `4f` (`blur: 16px -> 0px`, `opacity: 0.25 -> 1`, `scale: 0.96 -> 1`, peak at `t=0.33`).
- **SFX**: `sub_hit_low` on frame 0; `whoosh_filtered` 4f before exit.

## P2_PROMPT_MACRO_TYPE

- **Duration**: 2.5-6.0s (75-180 frames)
- **Layer Stack**: `#FAFAFA` canvas -> macro-zoomed command bar (`1.6x-2.0x`, `radius: 20px`) or frosted glassmorphism pill (`blur: 24px`) -> blinking caret + typed prompt (`18-26 chars/sec`).
- **Motion**: `translateY: 40px -> 0` (`320ms`), continuous `8.5-13%/s` push-in while typing, submit pill pulses on Enter.
- **SFX**: `keystroke_soft` every 2nd char; `ui_click_crisp` on submit.

## P3_AGENT_APPROVAL_STACK

- **Duration**: 3.0-8.5s (90-255 frames)
- **Layer Stack**: `#FAFAFA` canvas -> 2-3 stacked action cards (completed upper card dimmed to `opacity: 0.42`, active card `1.5px` accent border) -> macOS arrow cursor (`36px`).
- **Motion**: Card slides up (`320ms`), cursor travels on quadratic bezier (`340ms`) to CTA, click squash (`1 -> 0.92 -> 1`, `140ms`), status flips to "Sent", next card promotes.
- **SFX**: `spinner_tick` on reasoning; `ui_click_crisp` + `chime_confirm` on CTA.

## P4_2_5D_TILT_SHIFT_UI

- **Duration**: 2.0-4.5s (60-135 frames)
- **Layer Stack**: Radial glow backdrop -> rebuilt vector UI plane (`perspective(1200px) rotateX(8deg) rotateY(-12deg) rotateZ(-3deg)`) -> peripheral tilt-shift mask (`blur: 8-12px` outside 45% focal band).
- **Motion**: Continuous slow orbit (`rotateY: -14deg -> -6deg`) + `13-20%/s` active zoom drift.
- **SFX**: `riser_soft` leading in; `chip_pop` on focal widget.

## P5_MOBILE_CHAT_STREAM

- **Duration**: 3.5-10.5s (105-315 frames)
- **Layer Stack**: Pure `#000000` canvas -> centered dark-bezel phone (`height: 84%`, `radius: 44px`) -> vertical chat feed (editorial serif agent replies + geometric sans user prompts + rendered product cards + bottom CTA).
- **Motion**: Macro zoom (`1.35x`) into active message, vertical spring scroll (`400ms`, peak up to `5500-6000 px/s` on whip scroll), zoom-out on final CTA tap.
- **SFX**: `token_stream` ticks; `chip_pop` on asset reveal; `ui_click_crisp` on CTA.

## P6_CONTRAST_POLARITY_SNAP

- **Duration**: 1.8-3.6s (54-108 frames)
- **Layer Stack**: Hard polarity flip between `#FFFFFF` (old way) and `#06152B`/`#000000` (new way), or dual-opacity serif contrast on `#000000`.
- **Motion**: 0-frame hard cut on SFX onset + optional `1.06x` punch-scale.
- **SFX**: `sub_hit_low` on flip frame.

## P7_LOGO_LOCK_OUTRO

- **Duration**: 2.5-5.0s (75-150 frames)
- **Layer Stack**: Solid dark/light backdrop + subtle halo -> centered icon (`scale: 0.85 -> 1.0`, spring) + wordmark + 3-6 word tagline `8f` later.
- **Motion**: Settle by 60% duration, gentle `8.5%/s` micro-drift, clean end cut.
- **SFX**: `chime_confirm` + music tail decay.

## P8_Z_AXIS_TYPE_FLYTHROUGH

- **Duration**: 0.6-1.2s (18-36 frames)
- **Use**: High-velocity bridge between kinetic text and UI canvas (Numtera pattern, `~5000 px/s`).
- **Layer Stack**: Bold geometric sans word (`160px+`) scaling aggressively through the camera plane (`scale: 1.0 -> 8.5`, `blur: 0 -> 18px`) with next scene emerging through the letterform counter.
- **Motion**: `cubic-bezier(0.76, 0, 0.24, 1)` peaking at `t=0.45`.
- **SFX**: `whoosh_heavy` starting 5 frames before peak.

## P9_3D_CARD_EDGE_FLIP

- **Duration**: 1.0-1.6s (30-48 frames)
- **Use**: Swapping between two product views over a radial glow backdrop (`~4500 px/s`).
- **Layer Stack**: Floating UI card rotating around Y-axis (`rotateY: 0deg -> 90deg -> 180deg`) over soft gradient sky/glow. Swap front/back UI face cleanly at `90deg` edge-on frame.
- **Motion**: Whip ease-in-out (`360ms` flip) + subtle settle drift.
- **SFX**: `whoosh_short` synced to `90deg` edge frame.

## P11_Z_DEPTH_PARALLAX_CLOUD

- **Duration**: 2.5-5.0s (75-150 frames)
- **Use**: Demonstrating scale, ecosystem variety, or multi-output generation (Moonlake `t=12.5s` pattern).
- **Layer Stack**: Pure `#000000` canvas + 6-10 rounded media/UI cards placed at staggered Z-depths (`scale: 0.45x` to `1.15x`), sweeping horizontally/diagonally at differential speeds (`parallax residual ~1.4px` at 1080p).
- **Motion**: Continuous `20%/s` zoom-through + horizontal drift (`2600-3100 px/s` foreground cards).
- **SFX**: `riser_soft` + rapid subtle `chip_pop` ticks.

## P12_SVG_BRANCH_AND_SHIMMER

- **Duration**: 1.5-3.2s (45-96 frames)
- **Use**: Agent reasoning states, completion wipes, and conceptual architecture (Apollo + Gabi patterns).
- **Variants**:
  - **Gradient Shimmer Status**: Centered phrase (`"Planning next moves"`) with horizontal 2-stop gradient sweep (`1400ms`).
  - **SVG Tree Connector**: `1.5px` accent stroke drawing symmetrically (`stroke-dashoffset`) under product name to branch into sub-agents.
  - **Full-Screen Checkmark Confirm**: Soft radial accent wash + crisp animated vector checkmark stroke (`280ms`).
  - **Minimal Ring Loader**: Thin `1.5px` segmented white ring spinning on `#0D0C1D` dark reset beat.
- **SFX**: `spinner_tick` or `chime_confirm`.

## P13_LIVE_WIREFRAME_MANIPULATION

- **Duration**: 1.2-4.8s (36-144 frames)
- **Use**: Micro-interaction layout/editor demos (Benji Taylor pattern, flat orthographic 2D, `3.5x-6x` macro-zoom).
- **Layer Stack**: Pure `#FFFFFF` canvas -> `#E5E7EB` skeleton wireframe blocks -> `#3B82F6` active selection bounds + `#141414` live `W x H` dimension badge + curved SVG Bezier drag-move tether + dark floating command popover (`#141414`).
- **Motion**: Expo-in whip-out (`peak_pos_ratio: 0.92-0.96`) directly into expo-out macro arrival (`peak_pos_ratio: 0.06-0.20`), `26%/s` continuous zoom drift, corner-handle drag morph (`127x58 -> 104x34`), and seamless frame-0 pill reset.
- **SFX**: `ui_click_crisp`, `chip_pop` on toolbar icon insert, `whoosh_filtered` on macro whip-zooms.
