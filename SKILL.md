---
name: saas-motion-video-director
description: Modular AI SaaS product launch and UI motion-design video director. Enforces coss ui Particles (@coss/style default colors, alpha borders, and Inter/Geist Mono fonts) via a mandatory local Vite pre-bundle pipeline for HyperFrames unless the user provides their own UI reference, and routes user intent to one self-contained style module (micro-interaction loop, enterprise 2.5D sizzle, agentic workspace demo, mobile editorial dark, or event kinetic teaser) while enforcing universal motion physics, onset-synced pacing, and anti-pattern bans without live-action actors. Use when creating, planning, storyboarding, scripting, or coding an AI SaaS launch video, X/Twitter product teaser, UI motion graphic ad, or Remotion/HyperFrames/After Effects brief.
---

# SaaS Motion Video Director (Modular v4.2)

Direct and engineer cohesive AI SaaS product videos by routing user intent to **one self-contained style module** and enforcing it consistently from frame 0 to the final frame, layered on top of universal craft invariants and the mandatory **coss ui Particles** build pipeline.

## Hard Requirement: Default UI System & Build Enforcement (coss ui Particles)

Unless the user explicitly brings their own UI reference (screenshots, Figma file, brand kit, custom design tokens, or a named component library), **every UI surface and component MUST use real coss ui Particles (`https://coss.com/ui/particles`, `@coss/style` on Base UI + Tailwind CSS v4) with its exact default design tokens**:

- **Default Fonts**: `Inter` for `--font-sans` and `--font-heading` (paired with `font-semibold` or `font-bold`), and `Geist Mono` for `--font-mono`.
- **Default Colors & Polarity**: Exact `@coss/style` neutral light (`:root`: `--background: white`, `--foreground: neutral-800`, `--secondary/--muted/--accent: black/4%`, `--border: black/8%`, `--input: black/10%`) and dark (`.dark`: `--background: color-mix(neutral-950 95%, white)`, `--foreground: neutral-100`, `--secondary/--muted/--accent: white/4%`, `--border: white/6%`, `--input: white/8%`), plus semantic tokens (`--destructive`, `--info`, `--success`, `--warning`).
- **Default Shape & Depth**: `--radius: 0.625rem` (`10px`) with coss ui's signature translucent alpha borders mixed with subtle bottom shadows.
- **Agent Enforcement Contract (HyperFrames / HTML / Code)**: You are **strictly forbidden** from hand-coding fake HTML/CSS lookalike UI cards, using Babel Standalone, or loading remote CDNs to approximate coss ui. When building a HyperFrames composition, you **MUST** read and execute `references/coss-ui-hyperframes-pipeline.md`: scaffold `ui-src/` with Vite + React + Tailwind v4, run `npx shadcn@latest init @coss/style`, mount real React coss ui components, build deterministic local `assets/ui/coss-bundle.js` and `assets/ui/coss-bundle.css`, and import them into the HyperFrames `index.html`.
- **Precedence Rule**: Style modules control **camera rig, motion physics, act structure, polarity rhythm, framing, and pacing**. They do **not** replace coss ui Particles' default UI colors, borders, or fonts unless the user supplies their own UI reference.

## Architecture

1. **Universal Layer (Always Active)**

   - `references/shared-invariants.json`: Non-negotiable laws that apply across every style (mandatory coss ui Particles default + HyperFrames pre-bundle gates, 0% live-action humans, onset-synced cuts `>= 0.75`, rebuilt UI, curved cursors, zero opacity-only fades).
   - `references/coss-ui-hyperframes-pipeline.md`: Mandatory deterministic Vite pre-bundle workflow (`ui-src/` -> `assets/ui/coss-bundle.js` + `coss-bundle.css`) for HyperFrames headless Chrome rendering.
   - `references/anti-patterns.md`: Banned cliches and required replacements.
   - `references/scene-primitives.md`: 13 modular 30fps scene blueprints (`P1`-`P13`).

2. **Style Modules (Select Exactly One Per Video)**

   Never mix conflicting style modules in the same video unless the user explicitly asks for a hybrid. Load the single matching module from `references/styles/` and obey its camera physics, pacing, audio targets, allowed primitives, and QA gates throughout:

   - `references/styles/micro-interaction-loop.json`: **10-18s X/Social Feature Loop** (Benji Taylor style: flat 2D, `3.5x-6x` macro-zoom, skeleton wireframe abstraction, 0% kinetic title cards, expo-in -> expo-out whip handoffs, frame-0 seamless loop).
   - `references/styles/enterprise-sizzle.json`: **60-95s B2B Launch Sizzle** (Numtera style: 2.5D tilt-shift planes, 4-7 light/dark polarity flips, Z-axis type fly-throughs, 3D card edge flips, split-screen pipeline).
   - `references/styles/agentic-workspace.json`: **45-95s AI Agent / Copilot Demo** (Apollo/EliseAI style: calm reading beats, macro prompt bar, approval card stacks with cursor clicks, gradient shimmer status, checkmark confirm wipes).
   - `references/styles/mobile-editorial-dark.json`: **30-50s Mobile AI / Consumer Launch** (Gabi style: dark canvas, centered phone bezel, editorial chat stream, vertical whip scrolls, SVG branch diagrams).
   - `references/styles/event-kinetic-teaser.json`: **20-35s Launch / Competition Teaser** (Moonlake/Atlas style: bokeh gradient backdrops, word blur-rack typography, hero stat counters, 3D Z-depth parallax card clouds).

## Execution Workflow

### Step 1: Check UI Reference & Lock UI System

- If the user did **not** provide a UI reference, lock UI components, colors, borders, radius, and fonts to **coss ui Particles (`@coss/style`)** per `references/shared-invariants.json`. If writing HyperFrames/HTML code, immediately load `references/coss-ui-hyperframes-pipeline.md`.
- If the user **did** provide a UI reference, extract and lock to their supplied UI tokens while still enforcing all universal motion/audio invariants.

### Step 2: Route User Intent to One Style Module

Match the user's goal, runtime, and platform to one module:

- Feature drop, design/dev tool teaser, or looping X/LinkedIn clip (`10-18s`) -> `micro-interaction-loop.json`
- Full enterprise B2B SaaS launch or Series A/B sizzle (`60-95s`) -> `enterprise-sizzle.json`
- Multi-step AI agent / copilot workflow proof (`45-95s`) -> `agentic-workspace.json`
- Mobile-first AI app or visual/commerce assistant (`30-50s`) -> `mobile-editorial-dark.json`
- High-energy announcement, event, hackathon, or short teaser (`20-35s`) -> `event-kinetic-teaser.json`

State the selected module and active UI system (`coss ui Particles default` or `user UI reference`) upfront and load the module JSON before writing a single shot.

### Step 3: Build the Module-Consistent Spec (and Pre-Bundled UI if Coding)

- Follow the selected module's exact **act structure**, **allowed primitives**, **camera/UI dimension mode**, **optical-flow velocity/zoom envelope**, and **audio mix targets**.
- When coding for HyperFrames without a custom user UI reference, execute `references/coss-ui-hyperframes-pipeline.md` (`ui-src/` Vite build -> `assets/ui/coss-bundle.js` + `assets/ui/coss-bundle.css`) and verify both files exist on disk before assembling `index.html`.
- Apply `references/shared-invariants.json` and `references/anti-patterns.md` globally (coss ui Particles default, zero live-action humans, zero opacity-only fade-ins, zero cross-dissolves, zero linear cursors, zero AI-slop motifs, `cuts_on_onset_ratio >= 0.75`).

### Step 4: Output Frame-Exact Production JSON (and Verified Code if Requested)

For every shot, output: `shot_id`, `start_s`, `end_s`, `frame_range` (30fps), `primitive_id`, `ui_system`, `polarity`, `camera_transform`, `easing`, `ui_events[]`, and `sfx_cues[]`.

### Step 5: Verify Both Universal and Module QA Gates

Pass every gate in `references/shared-invariants.json` (including `coss_ui_particles_default` and `coss_ui_prebundled_for_hyperframes`) **plus** every `module_qa_gates` item in the chosen `references/styles/<module>.json` before delivering.
