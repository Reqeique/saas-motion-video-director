---
name: saas-motion-video-director
description: Direct, specify, and generate AI SaaS product launch and motion-design sizzle videos using UI-first 2.5D animation, kinetic typography, and onset-synced pacing. Use when the user asks to create, plan, storyboard, script, or code an AI SaaS launch video, product sizzle reel, UI motion graphic ad, or Remotion/After Effects/HyperFrames product showcase without live-action actors.
---

# SaaS Motion Video Director

Direct and engineer high-polish AI SaaS product launch videos driven by rebuilt vector UI choreography, kinetic typography, 2.5D perspective camera sweeps, optical-flow-calibrated motion physics, and onset-synced sound design. Strictly exclude live-action humans, raw screen recordings, and generic motion clichés.

## Mandatory References

Before generating any spec, storyboard, or video code, consult all three bundled references:

- `references/master-spec.json` (`v3.1.0`) for optical-flow physics benchmarks, 5 archetype presets, easing curves, audio targets, anti-patterns, and QA gates.
- `references/scene-primitives.md` for all 12 reusable 30fps scene blueprints (`P1`-`P12`), layer stacks, and timing recipes.
- `references/anti-patterns.md` for banned motion, typography, UI, lighting, and audio clichés with required replacements.

## When to Use

- Directing an AI SaaS product launch ad, agent demo sizzle reel, or feature/event promo (20-95s).
- Producing a machine-readable JSON motion-design spec or shot-by-shot production sheet.
- Writing Remotion, HyperFrames, HTML/Canvas, or After Effects build specs for UI-driven product videos.

## Non-Negotiable Directives

1. **Zero Live-Action Humans**: Never include actors, talking heads, hands, or over-the-shoulder desk/monitor framing shots. Every frame lives inside the digital canvas.
2. **Rebuild UI, Never Screen-Record**: Never drop raw unzoomed dashboard recordings into the timeline. Rebuild simplified, high-contrast vector UI components with enlarged focal copy (minimum 28px effective body at 1080p) and stripped navigation clutter.
3. **Enforce Onset-Synced Cuts**: Align 75-100% of scene cuts and major UI arrivals to audio onsets and SFX transients (clicks, pops, whooshes, sub-hits) rather than locking blindly to musical downbeats.
4. **Calibrate to Optical-Flow Physics**: Keep motion bursts to `200-420ms` peaking at `t=0.33` (expo-out arrivals) or `t=0.44-0.47` (asymmetric whip transitions). Maintain active camera zoom drift (`8.5-20.6%/s`) on 41-74% of sizzle frames, with whip-zoom peaks of `120-306%/s` and `2200-6300 px/s` at 1080p.
5. **Match Axis to Format**: Drive desktop/event sizzles primarily horizontally (`65-79%` lateral sweeps/orbits) and mobile/agent feeds vertically (`46-55%` scroll/card promotions).
6. **Enforce Light/Dark Polarity Rhythm**: Alternate crisp light UI canvases (`#FFFFFF` / `#FAFAFA`) with dark kinetic breaks (`#09090B` / `#000000` / `#0D0C1D`) matching the product palette—never force `#06152B` blue glows onto monochrome/neutral apps.
7. **Cap Frame Complexity**: Limit every kinetic title card to 1-5 words and every UI shot to one focal interaction at a time.
8. **Strict Repo-UI Fidelity**: When a target repository is provided, every UI shot must come strictly from real components and real brand marks in the repo—never invent custom SVG diagrams, split-screen feature blocks, or placeholder monogram logo badges.
9. **Bundle Custom Fonts Locally**: Never rely on external font CDNs that silently fall back to system fonts in headless Chromium; embed local or base64-inlined `@font-face` fonts (`Host Grotesk`, `JetBrains Mono`, etc.) and avoid defaulting to `Instrument Serif`.

## Hard Bans (What to Avoid)

Reject any draft, spec, or code containing these clichés (full table in `references/anti-patterns.md`):

- **No generic opacity fade-ins** (`opacity: 0 -> 1` alone): Replace with `word_blur_rack` (`blur: 16px -> 0px` + scale) or `panel_enter` (`translateY` + exponential ease-out).
- **No cross-dissolves or PowerPoint wipes**: Replace with 0-frame onset hard cuts, 8-frame whip-zooms, 9-frame Z-axis typography fly-throughs (`P8`), or 11-frame 3D card edge flips (`P9`).
- **No linear or symmetrical `ease-in-out` UI entrances**: Always use `cubic-bezier(0.16, 1, 0.3, 1)` peaking at `t=0.33` for panels and spring `(320, 24, 0.9)` for small chips/buttons.
- **No stiff or tiny cursors**: Use a consistent `48-56px` cursor on quadratic bezier arcs (`280-420ms`) with velocity-reactive banking (`±18deg`), subtle speed stretch, 2 motion-trail ghosts on fast swoops, spring click squash (`1 -> 0.80 -> 1`), dual click ripples, and cursor-coupled UI block panning.
- **No rubber-band bounce on large cards**: Restrict spring overshoot to compact pills, badges, and buttons (`<= 160px`).
- **No static dead holds > 0.8s**: Keep continuous `8.5-18%/s` zoom drift or `24-140 px/s` pan drift during reading beats.
- **No AI slop motifs**: Ban glowing neon brains, floating circuit lines, purple matrix grids, and excessive sparkle badges; use SVG branch connectors, gradient shimmer status text, and clean approval cards (`P12`).
- **No silent UI interactions or stock whoosh/ding spam**: Pair typing and clicks with dry tactile Foley, and let genre-driven music transients (e.g., 130 BPM dark Phonk, minimal techno) carry cuts instead of forcing stock whooshes or chimes.

## Execution Workflow

### Step 1: Lock Archetype and Runtime

Select one preset from `references/master-spec.json` (`preset_archetypes`):

- `enterprise_blue_polarity` (60-95s, 130-145 BPM): B2B workflow/ops SaaS with light/dark flips, 2.5D blue-glow UI planes, Z-axis fly-throughs, and 3D card edge flips.
- `agentic_violet_workspace` (45-95s, 95-110 BPM): AI copilot/agent platforms using macro-zoomed prompt bars, gradient shimmer status, approval card stacks, and full-screen confirm wipes.
- `mobile_editorial_dark` (30-50s, 115-130 BPM): Consumer/vertical AI mobile apps pairing serif agent copy + sans user prompts inside a phone bezel on `#000000` with SVG branch diagrams.
- `event_gradient_kinetic` (20-35s, 98-118 BPM): Fast launches or teasers driven by word-level blur-rack typography, gradient hero stat counters, and 3D Z-depth parallax clouds.
- `repo_authentic_monochrome` (22-45s, 120-136 BPM): Developer tools and modern monochrome/shadcn SaaS apps using `#09090B`/`#FAFAFA` polarity flips, strict repo-UI fidelity, kinetic cursor-coupled UI panning, static micro-pixel UI grain, title-card film grain, optional optical shader refraction, and genre-driven percussion (e.g., dark Phonk).

### Step 2: Build the 5-Act Beat Sheet

Allocate runtime strictly across 5 acts:

- **Act 1 - Hook (0-15%)**: Blinking caret, single-word blur-rack burst, or stark problem statement.
- **Act 2 - Product Reveal (15-30%)**: Brand pill/mark snap or tilted 2.5D command-center reveal over radial bloom.
- **Act 3 - Prompt-to-Action Loop (30-75%)**: Macro-zoomed prompt typing (`18-26 chars/sec`) -> shimmer/spinner beat (`0.6-1.2s`) -> cascading approval cards, split-screen polarity pipeline, or live mobile asset stream.
- **Act 4 - Scale and Contrast (75-90%)**: 3D Z-depth parallax cloud, 3D card edge flip, SVG branch diagram, or 2-card problem-vs-solution contrast burst.
- **Act 5 - Brand Lock (90-100%)**: Centered logo mark + 3-6 word tagline + clean snap to solid end frame.

### Step 3: Compose Shots from the 12 Scene Primitives

Map every shot to `references/scene-primitives.md` (`P1`-`P12`):

- Core UI & Type: `P1_KINETIC_BLUR_RACK`, `P2_PROMPT_MACRO_TYPE`, `P3_AGENT_APPROVAL_STACK`, `P4_2_5D_TILT_SHIFT_UI`, `P5_MOBILE_CHAT_STREAM`, `P6_CONTRAST_POLARITY_SNAP`, `P7_LOGO_LOCK_OUTRO`
- Optical-Flow Signature Bridges: `P8_Z_AXIS_TYPE_FLYTHROUGH`, `P9_3D_CARD_EDGE_FLIP`, `P10_SPLIT_POLARITY_PIPELINE`, `P11_Z_DEPTH_PARALLAX_CLOUD`, `P12_SVG_BRANCH_AND_SHIMMER`

For each shot, specify exact `start_s`, `end_s`, `frame_range` (30fps), `primitive_id`, `polarity`, `camera_transform`, `dof_blur_px`, `easing`, `ui_events[]`, and `sfx_cues[]`.

### Step 4: Map Audio and SFX Onsets

- Match instrumental electronic/ambient-tech score to archetype BPM; mix RMS `-16` to `-12 dBFS` (or `-24` to `-19 dBFS` under VO).
- Choose a genre-appropriate score preset (`dark_phonk_130bpm`, `minimal_percussive_tech`, or `ambient_electronic_foley`). For modern dev tools, let music transients carry cuts and keep Foley to dry tactile `keystroke_soft` + `ui_click_crisp` rather than stock whooshes or chimes.

### Step 5: Run Mandatory QA Gates Before Delivery

Verify every gate passes before outputting the final JSON spec or code:

- [ ] 0% live-action humans, hands, or physical monitor/desk shots.
- [ ] Zero generic opacity-only fade-ins, cross-dissolves, linear cursor paths, or AI cliché motifs.
- [ ] Motion burst durations average `200-420ms` with peak velocity at `t=0.33` (arrivals) or `t=0.44-0.47` (whips).
- [ ] Every kinetic card has <= 5 words and contrast ratio >= 7:1.
- [ ] Median micro-event interval is <= 0.60s and no static hold exceeds 0.80s.
- [ ] At least 75% of shot cuts align with a named SFX or audio onset cue.
- [ ] Strict repo-UI fidelity: zero invented SVG diagrams, split slop blocks, or placeholder monogram badges when a repo is provided.
- [ ] All custom fonts are locally bundled or base64-inlined (zero silent system-font fallback).
- [ ] Surface textures are properly split: static micro-pixel grain on UI blocks only; subtle animated film grain on title/outro cards only.
