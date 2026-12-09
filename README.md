# saas-motion-video-director

Directive AI agent skill for directing, specifying, and generating AI SaaS product launch and UI motion-design sizzle videos (20-95s, 16:9, 30fps) calibrated with 30fps Farneback dense optical flow and Lucas-Kanade affine camera tracking—strictly excluding live-action actors.

## Structure

- `SKILL.md` — Core directive workflow, optical-flow physics rules, hard bans, and QA gates
- `references/master-spec.json` — Production JSON parameter spec (`v3.1.0`) with measured optical-flow motion physics, 5 archetype presets (including `repo_authentic_monochrome`), kinetic cursor physics, optical shader refraction, genre-driven audio presets, easing curves, and anti-patterns
- `references/scene-primitives.md` — 12 reusable 30fps scene blueprints (`P1`–`P12`) plus Surface Textures, Optical Shader Refraction, and Headless Chromium Rendering recipes
- `references/anti-patterns.md` — Banned motion, typography, UI, lighting, and audio clichés with required replacements

## Usage

Install or symlink this repository into your agent's skills directory (e.g., `~/.claude/skills/saas-motion-video-director`), or import directly via your skill manager.
