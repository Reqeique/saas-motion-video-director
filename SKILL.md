---
name: saas-motion-video-director
description: Direct, specify, and generate AI SaaS product launch and motion-design sizzle videos using UI-first 2.5D animation, kinetic typography, and onset-synced pacing. Use when the user asks to create, plan, storyboard, script, or code an AI SaaS launch video, product sizzle reel, UI motion graphic ad, or Remotion/After Effects/HyperFrames product showcase without live-action actors.
---

# SaaS Motion Video Director

Direct and engineer high-polish AI SaaS product launch videos driven by rebuilt vector UI choreography, kinetic typography, 2.5D perspective camera sweeps, and onset-synced sound design. Strictly exclude live-action humans, raw screen recordings, and generic motion clichés.

## Mandatory References

Before generating any spec, storyboard, or video code, consult all three bundled references:

- `references/master-spec.json` for exact numeric defaults, 4 archetype presets, easing curves, audio targets, anti-patterns, and QA gates.
- `references/scene-primitives.md` for the 7 reusable scene blueprints, layer stacks, and 30fps frame-timing recipes.
- `references/anti-patterns.md` for banned motion, typography, UI, lighting, and audio clichés with required replacements.

## When to Use

- Directing an AI SaaS product launch ad, agent demo sizzle reel, or feature/event promo (20-95s).
- Producing a machine-readable JSON motion-design spec or shot-by-shot production sheet.
- Writing Remotion, HyperFrames, HTML/Canvas, or After Effects build specs for UI-driven product videos.

## Non-Negotiable Directives

1. **Zero Live-Action Humans**: Never include actors, talking heads, hands, or over-the-shoulder desk/monitor framing shots. Every frame lives inside the digital canvas.
2. **Rebuild UI, Never Screen-Record**: Never drop raw unzoomed dashboard recordings into the timeline. Rebuild simplified, high-contrast vector UI components with enlarged focal copy (minimum 28px effective body at 1080p) and stripped navigation clutter.
3. **Enforce Onset-Synced Cuts**: Align 75-100% of scene cuts and major UI arrivals to audio onsets and SFX transients (clicks, pops, whooshes, sub-hits) rather than locking blindly to musical downbeats.
4. **Maintain Sub-Second Micro-Motion**: Keep median shot length at 2.2-3.6s (up to 6-12s only for continuous multi-step agent demos) and trigger a visible micro-event (typing burst, focus rack, card slide, cursor click, badge pop) every 0.45-0.60s.
5. **Enforce Light/Dark Polarity Rhythm**: Alternate crisp light UI canvases (`#FFFFFF` / `#F8FAFC`) with pure dark kinetic breaks (`#000000` / `#090D16`) or radial ambient mesh glows. Never leave flat mid-grey backgrounds.
6. **Cap Frame Complexity**: Limit every kinetic title card to 1-5 words and every UI shot to one focal interaction at a time.

## Hard Bans (What to Avoid)

Reject any draft, spec, or code containing these clichés (full table in `references/anti-patterns.md`):

- **No generic opacity fade-ins** (`opacity: 0 -> 1` alone): Replace with `word_blur_rack` (`blur: 16px -> 0px` + scale) or `panel_enter` (`translateY` + exponential ease-out).
- **No cross-dissolves or PowerPoint wipes**: Replace with 0-frame onset hard cuts, 8-frame whip-zooms, or 12-frame radial bloom wipes.
- **No linear or symmetrical `ease-in-out` UI entrances**: Always use `cubic-bezier(0.16, 1, 0.3, 1)` for panels and spring `(320, 24, 0.9)` for small chips/buttons.
- **No straight-line cursor travel**: Move cursors on quadratic bezier arcs with pre-click deceleration and `1 -> 0.92 -> 1` click squash.
- **No rubber-band bounce on large cards**: Restrict spring overshoot to compact pills, badges, and buttons (`<= 160px`).
- **No static holds > 0.8s**: Keep subtle 1-2% continuous camera drift during reading beats.
- **No AI slop motifs**: Ban glowing neon brains, floating circuit lines, purple matrix grids, and excessive sparkle badges.
- **No silent UI interactions**: Every keystroke burst, click, card pop, and transition must carry a timed Foley SFX cue.

## Execution Workflow

### Step 1: Lock Archetype and Runtime

Select one preset from `references/master-spec.json` (`preset_archetypes`) based on the product:

- `enterprise_blue_polarity` (60-95s, 130-145 BPM): B2B workflow/support/ops SaaS with bold light/dark flips and 2.5D blue-glow UI planes.
- `agentic_violet_workspace` (45-95s, 95-110 BPM): AI copilot/agent platforms using macro-zoomed prompt bars, thinking spinners, and approval card stacks.
- `mobile_editorial_dark` (30-50s, 115-130 BPM): Consumer/vertical AI mobile apps pairing serif agent copy + sans user prompts inside a phone bezel on pure `#000000`.
- `event_gradient_kinetic` (20-35s, 98-118 BPM): Fast launches, competitions, or teasers driven by word-level blur-rack typography over dark bokeh gradients.

### Step 2: Build the 5-Act Beat Sheet

Allocate runtime strictly across 5 acts:

- **Act 1 - Hook (0-15%)**: Blinking caret, single-word blur-rack burst, or stark problem statement.
- **Act 2 - Product Reveal (15-30%)**: Brand pill/mark snap or tilted 2.5D command-center reveal over radial bloom.
- **Act 3 - Prompt-to-Action Loop (30-75%)**: Macro-zoomed prompt typing (18-26 chars/sec) -> spinner/status beat (0.6-1.2s) -> cascading output cards, cursor hover/click squash, or live asset render.
- **Act 4 - Scale and Contrast (75-90%)**: 2.5D multi-panel flyover or 2-card problem-vs-solution contrast burst.
- **Act 5 - Brand Lock (90-100%)**: Centered logo mark + 3-6 word tagline + clean snap to solid end frame.

### Step 3: Compose Shots from Scene Primitives

Map every shot to one of the 7 blueprints in `references/scene-primitives.md`:

- `P1_KINETIC_BLUR_RACK`
- `P2_PROMPT_MACRO_TYPE`
- `P3_AGENT_APPROVAL_STACK`
- `P4_2_5D_TILT_SHIFT_UI`
- `P5_MOBILE_CHAT_STREAM`
- `P6_CONTRAST_POLARITY_SNAP`
- `P7_LOGO_LOCK_OUTRO`

For each shot, specify exact `start_s`, `end_s`, `frame_range` (30fps), `primitive_id`, `polarity`, `camera_transform`, `dof_blur_px`, `easing`, `ui_events[]`, and `sfx_cues[]`.

### Step 4: Enforce Motion Physics and Camera

- Use `cubic-bezier(0.16, 1, 0.3, 1)` (320-480ms) for UI panels entering frame.
- Use `cubic-bezier(0.76, 0, 0.24, 1)` (200-320ms) for whip-zooms and polarity wipes.
- Use spring `(stiffness: 320, damping: 24, mass: 0.9)` for buttons, pills, badges, and cursor click squash (`scale: 1 -> 0.92 -> 1` over 140ms).
- Apply 2.5D perspective (`perspective: 1200px`, `rotateY: -18..18deg`, `rotateX: -10..12deg`) with peripheral tilt-shift blur (`6-14px`) outside the focal band on hero UI reveals.
- Stagger sibling UI elements by 40-140ms; never pop an entire screen in at once.

### Step 5: Map Audio and SFX Onsets

- Select instrumental electronic/ambient-tech score matching the chosen archetype BPM; mix RMS between `-16` and `-12 dBFS` (or `-24` to `-19 dBFS` under optional voiceover).
- Place a discrete SFX cue on every shot cut and major UI event: `keystroke_soft` on typing, `ui_click_crisp` at cursor click frame, `whoosh_filtered` starting 4 frames before a whip transition, `sub_hit_low` on dark kinetic cards, and `chime_confirm` on approval/completion.

### Step 6: Run Mandatory QA Gates Before Delivery

Verify every item passes before outputting the final JSON spec or code:

- [ ] 0% live-action humans, hands, or physical monitor/desk shots.
- [ ] Zero generic opacity-only fade-ins, cross-dissolves, linear cursor paths, or AI cliché motifs.
- [ ] Every kinetic card has <= 5 words and readable contrast ratio >= 7:1.
- [ ] Median micro-event interval across the timeline is <= 0.60s and no static hold exceeds 0.80s.
- [ ] At least 75% of shot cuts align with a named SFX or audio onset cue.
- [ ] Every shot defines exact timestamps, easing curve, camera transform, polarity, and SFX cues.
