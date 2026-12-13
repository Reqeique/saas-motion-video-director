---
name: saas-motion-video-director
description: Single-style AI SaaS product film director dedicated exclusively to the 2026 Editorial Agentic Product Film style (unified from Apollo/EliseAI, Meet ChatGPT Work, and Perplexity Computer): warm off-white orthographic 2D macro UI, electric violet accents, blur-rack/typed kinetic interstitials, live Working timer rails, app-icon action carousels, subagent progress tables, clickable file-chip to live artifact reveals, interactive triage/approval cards, async toasts, split-screen rolling-verb showcases, and a single dark brand climax. Enforces coss ui Particles via Vite pre-bundling and scripts/audit_render.py.
---
# SaaS Motion Video Director (v6.1 — Editorial Agentic Style)

Direct and engineer studio-grade AI SaaS product films in **one pure, unpolluted signature style**: the **Editorial Agentic Product Film** grammar unified from **Apollo / EliseAI** (`NEkJOd-bQT4`), **Meet ChatGPT Work** (`yRc5HcGJ-Cs`), and **Perplexity Computer** (`qOsEYyQuxbU`). Every aesthetic, typographic, camera, timing, artifact-proof, and audio decision is locked to this single coherent orthographic 2D visual language — zero multi-style dilution, zero 2.5D tilt-shift gimmicks, and zero polarity strobing.

## Hard Requirements (Non-Negotiable)

1. **Single-Style Visual Purity (`references/apollo-style-bible.json`)**
   - **Surface World**: Warm paper off-white canvas (`#FCFCFA`) or crisp editorial white (`#FFFFFF`), pure white hairline cards (`#FFFFFF`, `1px solid rgba(15, 23, 42, 0.08)`), soft stone user bubbles (`#F3F4F6`), charcoal body ink (`#111827`), muted reasoning ink (`#71717A`), and a single disciplined primary accent (default electric indigo/violet `#635BFF`, or brand blue/teal if user-specified).
   - **Strictly Orthographic 2D Macro Framing**: Zero 3D `rotateX`/`rotateY` perspective tilts or floating isometric card clouds. Use flat, razor-sharp editorial framing with smooth `1.0x → 2.6x` macro zooms onto focal prompts, reasoning rails, file chips, live artifacts, and approval cards (`55%–85%` viewport occupancy).
   - **Polarity Discipline**: Live on the light paper canvas throughout the narrative, reserving **at most ONE** dark brand climax reveal (`#0D0E18` + luminous violet radial aura) or dark interactive artifact cutaway (e.g., dark supply-chain node graph).
   - **Zero Dead Black Frame 0**: Frame 0 (`0.00s`) must start immediately on a lit brand emblem, desktop establisher, or macro prompt composer — never a blank black frame.

2. **Default UI System & Build Enforcement (`references/coss-ui-hyperframes-pipeline.md`)**
   - Unless the user explicitly provides their own UI reference (screenshots, Figma, brand tokens, or a named component library), **every UI surface MUST use real coss ui Particles (`@coss/style`, Base UI + Tailwind v4)** with its official `Inter` / `Geist Mono` typography, `--radius: 0.625rem`, and translucent hairline borders.
   - When coding a HyperFrames composition, you **MUST** read and execute `references/coss-ui-hyperframes-pipeline.md`: scaffold `ui-src/` with Vite + React + Tailwind v4, build deterministic local `assets/ui/coss-bundle.js` and `assets/ui/coss-bundle.css`, and import them into `index.html`. Never hand-code fake CDN/Babel lookalikes.

3. **AE-Verified Motion Physics & Zero-Miss Cursor Causality**
   - **Curves**: Dominant camera & UI easing `cubic-bezier(0.33, 0, 0.00, 1)` (fast launch, long silky deceleration); snappy state snaps `cubic-bezier(0.17, 0, 0.00, 1)`; exit whip wind-ups `cubic-bezier(1.00, 0, 0.67, 1)`; Smart Bounce damped-sine overshoot (`amp=0.042, freq=2.6, decay=7.5`) on checkmark confirm, toast pops, and emblem reveals.
   - **Kinetic Interstitials**: Centered grotesque sans (`Inter` Medium, `-0.03em` tracking, max 2 short lines), using either `180ms` word-by-word Gaussian blur-rack (`blur(10px) → 0`) or crisp fast character-typing.
   - **Zero-Miss Cursor Causality**: Every click (`Send`, `Shown`, `Save Note`, `Allow`, `Open`, `Connect`, `New Chat`) is driven by a real macOS pointer landing on live `getBoundingClientRect()` coordinates with tactile `scale(0.88)` press compression and immediate UI state transition.
   - **Strict Scene Isolation**: Every scene lives in its own `position: absolute; inset: 0; overflow: hidden` layer and hard-unmounts (`display: none`) on cut frame `F`. Zero overlapping text or ghost bleed.

4. **Mandatory Render-Inspect-Fix Loop (`scripts/audit_render.py`)**
   - Whenever you render an `.mp4`, run `python3 scripts/audit_render.py <output.mp4>`, verify automated `PASS` on Frame 0, static/active motion envelope, and transition velocity, and **visually inspect `audit_sheet.jpg`** (plus watch the rendered `.mp4`) before delivering.

## Architecture

- `references/apollo-style-bible.json`: Complete design tokens, scalable act structure (`30s / 45s / 60s / 90–114s`), optical-flow envelope, and audio/SFX arc.
- `references/apollo-primitives.md`: The **16 unified Editorial Agentic orthographic primitives (`A1`–`A16`)** combining Apollo (`A1`–`A10`) with ChatGPT Work & Perplexity Computer (`A11`–`A16`).
- `references/anti-patterns.md`: Banned cliches and anti-pollution rules.
- `references/coss-ui-hyperframes-pipeline.md`: Deterministic local Vite pre-bundle workflow for coss ui Particles in HyperFrames.
- `scripts/audit_render.py`: Automated single-style optical-flow + frame-0 + 24-frame contact sheet verifier.

## Execution Workflow

### Step 1: Load the Editorial Agentic Style Bible & Primitives
Read `references/apollo-style-bible.json`, `references/apollo-primitives.md`, and `references/anti-patterns.md`. Lock UI components to **coss ui Particles (`@coss/style`)** unless the user provides their own UI tokens/screenshots.

### Step 2: Map the User's Product to the Scalable Act Arc
Choose the runtime tier based on the user's request:
- **15–30s Teaser (1 Scenario Act)**: `A2/A11` Macro Prompt -> `A3` Kinetic Interstitial -> `A4` Working Rail or `A12` App-Icon Action Carousel -> `A8` Approval Card or `A14` Clickable File Chip -> Artifact Reveal -> `A10_dark_climax` or `A16` Rolling-Verb Lockup.
- **45–60s Launch Film (2 Scenario Acts)**: Adds a second escalating scenario with `A13` Multi-Agent Progress Table/Stack, `A14` Real Artifact Pan/Scroll/Inline Edit, and `A15` Async Toast / Connector Toggle.
- **90–114s Flagship Film (3 Scenario Acts)**: Full 3-act escalation (`Knows` -> `Does` -> `Acts` or `Research` -> `Build` -> `Schedule`) combining `A1`–`A16`, concluding with `A10` Platform Orchestra / `A16` Split-Screen Showcase + Brand Climax.

### Step 3: Output Frame-Exact Production Spec (or Build & Render)
For every shot, specify: `shot_id`, `start_s`, `end_s`, `frame_range` (30fps or 60fps), `primitive_id` (`A1`–`A16`), `polarity` (`offwhite` or `dark_climax`), `camera_transform`, `easing`, `ui_events[]`, and `sfx_cues[]`. If coding for HyperFrames without custom user UI, execute `references/coss-ui-hyperframes-pipeline.md` first.

### Step 4: Audit & Visually Verify
Run `python3 scripts/audit_render.py <output.mp4>` and inspect `audit_sheet.jpg` (and watch the rendered `.mp4`) until every visual, cursor, typography, and motion check passes.
