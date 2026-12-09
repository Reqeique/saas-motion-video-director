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
- **Motion**: `translateY: 40px -> 0` (`320ms`), macro zoom-and-follow (`2.10x -> 2.24x`) panning horizontally in lockstep with the blinking caret as text types, then smooth pull-back to frame the submit CTA.
- **SFX**: `keystroke_soft` every 2nd char; `ui_click_crisp` on submit.

## P3_AGENT_APPROVAL_STACK

- **Duration**: 3.0-8.5s (90-255 frames)
- **Layer Stack**: `#FAFAFA` canvas -> 2-3 stacked action cards (completed upper card dimmed to `opacity: 0.42`, active card `1.5px` accent border) -> macOS arrow cursor (`36px`).
- **Motion**: Card slides up (`320ms`), cursor travels on quadratic bezier (`340ms`) to CTA, click squash (`1 -> 0.92 -> 1`, `140ms`), status flips to "Sent", next card promotes.
- **SFX**: `spinner_tick` on reasoning; `ui_click_crisp` + `chime_confirm` on CTA.

## P4_2_5D_TILT_SHIFT_UI

- **Duration**: 2.0-4.5s (60-135 frames)
- **Layer Stack**: Radial glow backdrop -> rebuilt vector UI plane (`perspective(1200px) rotateX(8deg) rotateY(-12deg) rotateZ(-3deg)`) -> peripheral tilt-shift mask (`blur: 8-12px` outside 45% focal band).
- **Motion**: Continuous orbit + **cursor-coupled UI block panning** (pan and zoom the entire UI plane toward each hovered card/panel/button while computing live cursor waypoints via `getBoundingClientRect()`).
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

## P10_SPLIT_POLARITY_PIPELINE

- **Duration**: 2.2-4.0s (66-120 frames)
- **Use**: Showing messy input converting into automated AI resolution (Numtera `t=29.2s` pattern).
- **Layer Stack**: Left panel light-mode input list (`#F8FAFC`), right panel dark-mode AI execution checklist (`#06152B`) with animated checkmarks and a glowing accent directional arrow bridging the split seam.
- **Motion**: Seam wipes horizontally (`320ms`), right-side checklist items stagger in every `4f` (`133ms`).
- **SFX**: `whoosh_filtered` on split; `chip_pop` on each checkmark.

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


## Surface Textures, Optical Shader Refraction & Render Performance

### Split Screen-Grain Architecture
- **Static Micro-Pixel Grain (UI Blocks Only)**: Generate a subtle `128x128` monochrome micro-pixel + 2px subpixel-grid PNG tile and lock it onto UI containers via `::after` (`opacity: 0.25-0.32`, `image-rendering: pixelated`). Because it is static and attached to the card, it moves/tilts/zooms with the UI without boiling or fuzzing text.
- **Animated Film Grain (Title Cards & Outro Only)**: Render a deterministic 30fps PRNG grain canvas (`480x270`, `opacity: 0.04-0.06`, no `mix-blend-mode`) exclusively on non-UI kinetic typography and outro cards.

### Dual-Layer Optical Shader Refraction
- **WebGL GLSL Overlay (`480x270` upscaled bilinearly to `1080p`)**: Compute Snell-inspired fluted-glass caustics with Abbe RGB dispersion, subtle peripheral curved-lens edge bevels, and a cursor-coupled Fresnel lens halo + expanding click shockwave.
- **Live DOM Pixel Refraction (`#optical-refract` SVG filter)**: Apply `<feDisplacementMap>` + subtle R/B `<feOffset>` chromatic dispersion to the scene wrapper strictly during shot cuts and click impulses (`0.25-0.35s` decay), relaxing to `filter: none` on steady reading frames so UI text remains razor-sharp.

### Deterministic Headless Chromium / HyperFrames Rendering Notes
- Launch headless Chromium with `--enable-unsafe-swiftshader` when WebGL shaders are present.
- Avoid full-screen CSS `mix-blend-mode` on 30fps noise canvases; pipe CDP `Page.captureScreenshot({ format: "jpeg", quality: 96 })` (`-vcodec mjpeg`) directly into FFmpeg H.264 (`-crf 17`) for fast 840-frame renders.
- Base64-inline local `.ttf`/`.woff2` fonts when exporting a standalone single-file HTML preview.
