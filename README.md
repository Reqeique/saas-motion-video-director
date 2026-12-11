# saas-motion-video-director (Modular v4.0)

Modular AI agent skill for directing, specifying, and generating AI SaaS product launch and UI motion-design videos (10-95s, 16:9, 30fps) without live-action actors.

Instead of forcing one monolithic style, the router selects **one self-contained style module** based on user intent and enforces it consistently end-to-end on top of universal craft invariants.

## Structure

- `SKILL.md` — Intent router, architecture rules, and 4-step workflow
- `references/shared-invariants.json` — Universal laws (0% humans, onset sync >= 0.75, curved cursors, universal QA gates)
- `references/anti-patterns.md` — Shared banned clichés and required replacements
- `references/scene-primitives.md` — 13 reusable 30fps scene blueprints (`P1`–`P13`)
- `references/styles/` — 5 self-contained, internally consistent style modules:
  - `micro-interaction-loop.json` — 10-18s flat 2D macro-zoom social loop (Benji Taylor style)
  - `enterprise-sizzle.json` — 60-95s 2.5D tilt-shift B2B sizzle (Numtera style)
  - `agentic-workspace.json` — 45-95s calm AI agent workflow & approvals (Apollo/EliseAI style)
  - `mobile-editorial-dark.json` — 30-50s dark phone-bezel editorial serif chat (Gabi style)
  - `event-kinetic-teaser.json` — 20-35s bokeh gradient blur-rack & parallax cloud (Moonlake/Atlas style)
