---
name: saas-motion-video-director
description: Modular AI SaaS product launch and UI motion-design video director. Routes user intent to one self-contained style module (micro-interaction loop, enterprise 2.5D sizzle, agentic workspace demo, mobile editorial dark, or event kinetic teaser) while enforcing universal motion physics, onset-synced pacing, and anti-pattern bans without live-action actors. Use when creating, planning, storyboarding, scripting, or coding an AI SaaS launch video, X/Twitter product teaser, UI motion graphic ad, or Remotion/HyperFrames/After Effects brief.
---

# SaaS Motion Video Director (Modular v4.0)

Direct and engineer cohesive AI SaaS product videos by routing user intent to **one self-contained style module** and enforcing it consistently from frame 0 to the final frame, layered on top of universal craft invariants.

## Architecture

1. **Universal Layer (Always Active)**

   - `references/shared-invariants.json`: Non-negotiable laws that apply across every style (0% live-action humans, onset-synced cuts `>= 0.75`, rebuilt UI, curved cursors, zero opacity-only fades).
   - `references/anti-patterns.md`: Banned clichés and required replacements.
   - `references/scene-primitives.md`: 13 modular 30fps scene blueprints (`P1`-`P13`).

2. **Style Modules (Select Exactly One Per Video)**

   Never mix conflicting style modules in the same video unless the user explicitly asks for a hybrid. Load the single matching module from `references/styles/` and obey its typography, UI treatment, camera physics, audio targets, allowed primitives, and QA gates throughout:

   - `references/styles/micro-interaction-loop.json` — **10-18s X/Social Feature Loop** (Benji Taylor style: flat 2D, `3.5x-6x` macro-zoom, skeleton wireframe abstraction, 0% kinetic title cards, expo-in -> expo-out whip handoffs, frame-0 seamless loop).
   - `references/styles/enterprise-sizzle.json` — **60-95s B2B Launch Sizzle** (Numtera style: 2.5D tilt-shift planes, 4-7 light/dark polarity flips, Z-axis type fly-throughs, 3D card edge flips, split-screen pipeline).
   - `references/styles/agentic-workspace.json` — **45-95s AI Agent / Copilot Demo** (Apollo/EliseAI style: calm reading beats, macro prompt bar, approval card stacks with cursor clicks, gradient shimmer status, checkmark confirm wipes).
   - `references/styles/mobile-editorial-dark.json` — **30-50s Mobile AI / Consumer Launch** (Gabi style: pure `#000000` canvas, centered phone bezel, editorial serif + geometric sans chat stream, vertical whip scrolls, SVG branch diagrams).
   - `references/styles/event-kinetic-teaser.json` — **20-35s Launch / Competition Teaser** (Moonlake/Atlas style: bokeh gradient backdrops, word blur-rack typography, hero stat counters, 3D Z-depth parallax card clouds).

## Execution Workflow

### Step 1: Route User Intent to One Style Module

Match the user's goal, runtime, and platform to one module:

- Feature drop, design/dev tool teaser, or looping X/LinkedIn clip (`10-18s`) -> `micro-interaction-loop.json`
- Full enterprise B2B SaaS launch or Series A/B sizzle (`60-95s`) -> `enterprise-sizzle.json`
- Multi-step AI agent / copilot workflow proof (`45-95s`) -> `agentic-workspace.json`
- Mobile-first AI app or visual/commerce assistant (`30-50s`) -> `mobile-editorial-dark.json`
- High-energy announcement, event, hackathon, or short teaser (`20-35s`) -> `event-kinetic-teaser.json`

State the selected module upfront and load its JSON file before writing a single shot.

### Step 2: Build the Module-Consistent Spec

- Follow the selected module's exact **act structure**, **allowed primitives**, **UI treatment** (e.g., flat 2D skeleton vs 2.5D tilt-shift vs mobile bezel), **typography rules**, **optical-flow velocity/zoom envelope**, and **audio mix targets**.
- Apply `references/shared-invariants.json` and `references/anti-patterns.md` globally (zero live-action humans, zero opacity-only fade-ins, zero cross-dissolves, zero linear cursors, zero AI-slop motifs, `cuts_on_onset_ratio >= 0.75`).

### Step 3: Output Frame-Exact Production JSON (and Code if Requested)

For every shot, output: `shot_id`, `start_s`, `end_s`, `frame_range` (30fps), `primitive_id`, `polarity`, `camera_transform`, `easing`, `ui_events[]`, and `sfx_cues[]`.

### Step 4: Verify Both Universal and Module QA Gates

Pass every gate in `references/shared-invariants.json` **plus** every `module_qa_gates` item in the chosen `references/styles/<module>.json` before delivering.
