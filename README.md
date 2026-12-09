# saas-motion-video-director

Directive AI agent skill for directing, specifying, and generating AI SaaS product launch and UI motion-design sizzle videos (20-95s, 16:9, 30fps) without live-action actors.

## Structure

- `SKILL.md` — Core directive workflow, non-negotiable rules, hard bans, and QA gates
- `references/master-spec.json` — Production JSON parameter spec (`v2.1.0`) with 4 visual archetype presets, easing physics, audio targets, and anti-patterns
- `references/scene-primitives.md` — 7 reusable 30fps scene blueprints (`P1`–`P7`)
- `references/anti-patterns.md` — Banned motion, typography, UI, lighting, and audio clichés with required replacements

## Usage

Install or symlink this repository into your agent's skills directory (e.g., `~/.claude/skills/saas-motion-video-director`), or import directly via your skill manager.
