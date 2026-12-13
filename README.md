# SaaS Motion Video Director (v6.1 — Editorial Agentic Style)

A single-style AI SaaS product film director skill dedicated exclusively to the **2026 Editorial Agentic Product Film** grammar unified from:
- **Apollo / Atlas by EliseAI** (ObiN Studio / Apollo Studio)
- **Meet ChatGPT Work** (OpenAI)
- **Perplexity Computer** (Perplexity)

## What Changed in v6.1

- **Single-Style Purity**: Removed all 5 legacy multi-style modules (`references/styles/*`, `capability-matrix.json`, `admitted-spec-v3.1.0.md`, `shared-invariants.json`, `studio-craft-and-camera-rig.md`, `scene-primitives.md`) to eliminate cross-style pollution.
- **Unified Orthographic 2D Grammar (`A1`–`A16`)**: Combines Apollo's warm off-white macro UI, live `"Working • 0.1s"` reasoning rails, triage/approval cards, and single dark-indigo brand climax (`A1`–`A10`) with ChatGPT Work & Perplexity Computer's mode/file/voice prompt inputs (`A11`), full-screen app-icon action carousels (`A12`), multi-agent research tables (`A13`), clickable file-chip to live artifact reveals (`A14`), async toasts/connector toggles (`A15`), and split-screen rolling-verb showcases (`A16`).
- **Default coss ui Particles Pipeline**: Enforces local Vite pre-bundling of `@coss/style` + `Inter` / `Geist Mono` (`references/coss-ui-hyperframes-pipeline.md`).
- **Automated Optical-Flow Audit**: Simplified single-style `scripts/audit_render.py` verifying Frame 0 luminance, static/active motion envelope, transition velocity (`p99 >= 800 px/s`), and a 24-frame contact sheet.

## Repository Layout

- `SKILL.md` — Core single-style director instructions and scalable act tiers (`15–30s`, `45–60s`, `90–114s`)
- `references/apollo-style-bible.json` — Surface/ink tokens, AE-verified Bezier physics, optical-flow thresholds, and audio/SFX arc
- `references/apollo-primitives.md` — Unified `A1`–`A16` orthographic 2D primitives
- `references/anti-patterns.md` — Style-protection guardrails
- `references/coss-ui-hyperframes-pipeline.md` — Deterministic Vite pre-bundle workflow for coss ui Particles in HyperFrames
- `scripts/audit_render.py` — Automated render audit and contact-sheet generator
