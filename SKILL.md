---
name: saas-motion-video-director
description: Modular AI SaaS product launch and UI motion-design video director. Enforces coss ui Particles (@coss/style default colors, alpha borders, and Inter/Geist Mono fonts) via a mandatory local Vite pre-bundle pipeline for HyperFrames unless the user provides their own UI reference, enforces studio framing/camera-rig motion physics and a mandatory render audit loop (scripts/audit_render.py), and routes user intent to one self-contained style module (micro-interaction loop, enterprise 2.5D sizzle, agentic workspace demo, mobile editorial dark, or event kinetic teaser) without live-action actors. Use when creating, planning, storyboarding, scripting, or coding an AI SaaS launch video, X/Twitter product teaser, UI motion graphic ad, or Remotion/HyperFrames/After Effects brief.
---

# SaaS Motion Video Director (Modular v5.1)

Direct and engineer studio-grade AI SaaS product videos by routing user intent to **one self-contained style module** and enforcing it consistently from frame 0 to the final frame, layered on top of universal motion/framing craft laws, the admitted round-11 normative specification (`references/admitted-spec-v3.1.0.md`) and exclusive preset capability matrix (`references/capability-matrix.json`), the mandatory **coss ui Particles** build pipeline, and an automated **render-inspect-fix audit loop**.

## Hard Requirements (Non-Negotiable Across Every Video)

1. **Default UI System & Build Enforcement (coss ui Particles)**

   Unless the user explicitly brings their own UI reference (screenshots, Figma file, brand kit, custom design tokens, or a named component library), **every UI surface and component MUST use real coss ui Particles (`https://coss.com/ui/particles`, `@coss/style` on Base UI + Tailwind CSS v4) with its exact default design tokens** (`Inter` for `--font-sans`/`--font-heading`, `Geist Mono` for `--font-mono`, `--radius: 0.625rem`, translucent alpha borders `--border`/`--input`, and official light/dark neutral + semantic palette).

   - **Agent Enforcement Contract (HyperFrames / HTML / Code)**: You are **strictly forbidden** from hand-coding fake HTML/CSS lookalike UI cards, using Babel Standalone, or loading remote CDNs to approximate coss ui. When building a HyperFrames composition, you **MUST** read and execute `references/coss-ui-hyperframes-pipeline.md`: scaffold `ui-src/` with Vite + React + Tailwind v4, run `npx shadcn@latest init @coss/style`, mount real React coss ui components, build deterministic local `assets/ui/coss-bundle.js` and `assets/ui/coss-bundle.css`, and import them into `index.html`.
   - **Precedence Rule**: Style modules control **camera rig, motion physics, act structure, polarity rhythm, framing, and pacing**. They do **not** replace coss ui Particles' default UI colors, borders, or fonts unless the user supplies their own UI reference. Capability flags (`kinetic_title_cards`, `tilt_2_5d`) are assigned **exclusively** in `references/capability-matrix.json`.

2. **Studio Framing, Camera Rig & Layer Hygiene (`references/studio-craft-and-camera-rig.md`)**

   - **Zero Dead Black Frame 0**: Frame 0 (`0.00s`) must never be a blank black screen. Start immediately on an active visual frame.
   - **55%-85% Macro Viewport Occupancy**: Focal UI surfaces must fill 55%-85% of the 1920x1080 viewport width (or bleed off edges at `3.5x-6x` macro zoom) with `>= 28px-42px` effective UI text height. Never float tiny cards in 70% empty voids and never render zoomed-out full-page dashboards (`sidebar + KPIs + chart + 6-col table`) at `1.0x`.
   - **Strict Scene Isolation**: Every scene lives in its own `position: absolute; inset: 0; overflow: hidden` container and hard-unmounts (`display: none` / `visibility: hidden`) on cut frame `F`. Zero overlapping headlines, zero text-on-text collisions, and zero mobile notch clipping.
   - **Zero Metric-Gaming Hacks**: Strictly ban background graph-paper grids, repeating mid-video logo wiper doors, uniform Ken Burns slow-zoom creep, generic wavy SVG area charts, and text-only dark-gray toast clouds. Achieve whip velocity exclusively through real `#camera-rig` whip-zoom cuts (using Gaussian-velocity easing on `late_peak_to_early_peak_handoff` cuts per `references/admitted-spec-v3.1.0.md`) and live UI interactions.
   - **Continuous Camera Rig**: Wrap scenes in `#camera-rig` with continuous drift (`scale` / pan / 2.5D orbit where `tilt_2_5d: allowed`) and real whip transitions. Never ship 55%-95% static slideshows.

3. **Mandatory Render-Inspect-Fix Loop (`scripts/audit_render.py`)**

   Whenever you render an `.mp4`, you **MUST** run `python3 scripts/audit_render.py <output.mp4> --module <module_id>`, verify automated `PASS` on Frame 0, `static_pct`, `active_pct`, and `p99_px_s`, and **visually inspect `audit_sheet.jpg`** for layout collisions, tiny cards, or cheap CSS blobs. Fix and re-render until all checks pass before delivering.

## Architecture

1. **Universal Layer (Always Active)**

   - `references/shared-invariants.json`: Non-negotiable laws and machine-checkable QA gates across every style.
   - `references/admitted-spec-v3.1.0.md`: Admitted round-11 normative specification (provenance tags, re-baselining caveat, `micro_interaction_loop` audio/seam/flash/reduced-motion/cap rules, `late_peak_to_early_peak_handoff` Gaussian-velocity easing & verification, conditional skeleton-wireframe abstraction, truthfulness & evidence-index gate, and migration audit table).
   - `references/capability-matrix.json`: Exclusive single source of `kinetic_title_cards` and `tilt_2_5d` assignments across all presets.
   - `references/studio-craft-and-camera-rig.md`: Mandatory framing occupancy, camera-rig motion physics, layer unmount hygiene, art direction, and render audit protocol.
   - `references/coss-ui-hyperframes-pipeline.md`: Mandatory deterministic Vite pre-bundle workflow (`ui-src/` -> `assets/ui/coss-bundle.js` + `coss-bundle.css`) for HyperFrames headless Chrome rendering.
   - `references/anti-patterns.md`: Banned cliches and required replacements (including the reduced-motion `150-250ms` crossfade accessibility carve-out).
   - `references/scene-primitives.md`: 13 modular 30fps scene blueprints (`P1`-`P9`, `P11`-`P14`; `P10` removed).
   - `scripts/audit_render.py`: Automated optical-flow + frame-0 + 24-frame contact sheet verifier.

2. **Style Modules (Select Exactly One Per Video)**

   Never mix conflicting style modules in the same video unless the user explicitly asks for a hybrid. Load the single matching module from `references/styles/` and check its capability flags in `references/capability-matrix.json` before writing a single shot:

   - `references/styles/micro-interaction-loop.json`: **10-18s Single-Interaction Seamless-Loop Teaser** (orthographic projection derived from `capability-matrix.json` `tilt_2_5d: forbidden`, `3.5x-6x` macro-zoom on designated macro shots, conditional skeleton wireframe abstraction, Gaussian-velocity `late_peak_to_early_peak_handoff`, sample-exact audio & seam contract, WCAG 2.3.1 flash safety, reduced-motion variant).
   - `references/styles/enterprise-sizzle.json`: **60-95s B2B Launch Sizzle** (Numtera style: 2.5D tilt-shift planes, 4-7 light/dark polarity flips, Z-axis type fly-throughs, 3D card edge flips).
   - `references/styles/agentic-workspace.json`: **45-95s AI Agent / Copilot Demo** (Apollo/EliseAI style: calm reading beats, macro prompt bar, approval card stacks with cursor clicks, gradient shimmer status, checkmark confirm wipes).
   - `references/styles/mobile-editorial-dark.json`: **30-50s Mobile AI / Consumer Launch** (Gabi style: dark canvas, centered phone bezel, editorial chat stream, vertical whip scrolls, SVG branch diagrams).
   - `references/styles/event-kinetic-teaser.json`: **20-35s Launch / Competition Teaser** (Moonlake/Atlas style: ambient gradient washes, word blur-rack typography, hero stat counters, 3D Z-depth parallax card clouds).

## Execution Workflow

### Step 1: Lock UI System & Load Core Craft Rules

- Read `references/shared-invariants.json`, `references/admitted-spec-v3.1.0.md`, `references/capability-matrix.json`, and `references/studio-craft-and-camera-rig.md`.
- If the user did **not** provide a UI reference, lock UI components, colors, borders, radius, and fonts to **coss ui Particles (`@coss/style`)**. If coding for HyperFrames, immediately load `references/coss-ui-hyperframes-pipeline.md`.
- If the user **did** provide a UI reference, lock to their supplied UI tokens while enforcing all universal motion, framing, and audit invariants.

### Step 2: Route User Intent to One Style Module

Match the user's goal, runtime, and platform to one module:

- Feature drop, design/dev tool teaser, or looping X/LinkedIn clip (`10-18s`) -> `micro-interaction-loop.json`
- Full enterprise B2B SaaS launch or Series A/B sizzle (`60-95s`) -> `enterprise-sizzle.json`
- Multi-step AI agent / copilot workflow proof (`45-95s`) -> `agentic-workspace.json`
- Mobile-first AI app or visual/commerce assistant (`30-50s`) -> `mobile-editorial-dark.json`
- High-energy announcement, event, hackathon, or short teaser (`20-35s`) -> `event-kinetic-teaser.json`

State the selected module, its capability flags from `references/capability-matrix.json`, and the active UI system upfront before writing a single shot.

### Step 3: Build the Module-Consistent Spec (and Pre-Bundled UI if Coding)

- Follow the selected module's exact **act structure**, **allowed primitives**, **camera/UI dimension mode**, **optical-flow velocity/zoom envelope**, and **audio mix targets**, plus all normative rules in `references/admitted-spec-v3.1.0.md`.
- When coding for HyperFrames without a custom user UI reference, execute `references/coss-ui-hyperframes-pipeline.md` (`ui-src/` Vite build -> `assets/ui/coss-bundle.js` + `assets/ui/coss-bundle.css`) and verify both files exist on disk before assembling `index.html`.
- Apply `references/studio-craft-and-camera-rig.md` and `references/anti-patterns.md` globally (non-black frame 0, 55%-85% focal occupancy, strict scene unmount on cuts, continuous `#camera-rig` motion, zero live-action humans, `cuts_on_onset_ratio >= 0.75`).

### Step 4: Output Frame-Exact Production JSON (or Rendered Video)

For every shot, output: `shot_id`, `start_s`, `end_s`, `frame_range` (30fps), `primitive_id`, `ui_system`, `polarity`, `camera_transform`, `easing`, `ui_events[]`, and `sfx_cues[]`.

### Step 5: Run Mandatory Audit & Verify All QA Gates

- If an `.mp4` was rendered, run `python3 scripts/audit_render.py <output.mp4> --module <module_id>` and visually inspect `audit_sheet.jpg`. Fix any failures and re-render before delivery.
- Pass every gate in `references/shared-invariants.json`, every normative rule in `references/admitted-spec-v3.1.0.md`, and every `module_qa_gates` item in the chosen `references/styles/<module>.json`.
