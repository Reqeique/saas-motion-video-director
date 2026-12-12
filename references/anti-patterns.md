# Anti-Patterns (What to Avoid)

Every banned pattern below breaks the high-craft AI SaaS sizzle aesthetic. Replace each with its mandated alternative.

## Motion and Transitions

- **Generic opacity fade-ins (`opacity: 0 -> 1` alone) and fade-ins from black**: Feels like a slide deck. Fade-in from black is not permitted in either the main or reduced-motion variant. Replace with `word_blur_rack` (`blur: 16px -> 0px` + `scale: 0.96 -> 1`) or `panel_enter` (`translateY` + `cubic-bezier(0.16, 1, 0.3, 1)`).
- **Cross-dissolves between scenes**: Kills rhythmic punch outside accessibility variants. Replace with 0-frame `hard_cut_onset`, 8-frame `whip_zoom_in`, or 12-frame `radial_bloom_wipe`. **Explicit accessibility carve-out (`references/admitted-spec-v3.1.0.md`, Change 1)**: in the `micro_interaction_loop` reduced-motion variant only, `150-250ms` crossfades between outgoing and incoming content are permitted (with crossfade midpoint aligned within `1/30s` of an audio onset when audio is present; fade-in from black remains forbidden).
- **Textbook `ease-in-expo` (peak `1.0`) and `ease-out-expo` (peak `0.0`) on `late_peak_to_early_peak_handoff` cuts**: Non-conforming per Change 2 (`references/admitted-spec-v3.1.0.md`). Use Gaussian-velocity easing (`mu_exit` default `0.94`, `mu_entry` default `0.13`, `sigma` default `0.18`).
- **Linear or symmetrical `ease-in-out` on UI entrances**: Looks robotic and sluggish. Replace with exponential ease-out (`cubic-bezier(0.16, 1, 0.3, 1)`) for arrivals and spring `(320, 24, 0.9)` for clicks/chips.
- **Bouncy rubber-band overshoot on large cards**: Cheapens enterprise UI. Reserve spring overshoot strictly for small pills, badges, and buttons (`<= 160px`).
- **Linear straight-line cursor travel**: Immediately exposes fake animation. Move cursors along quadratic bezier arcs (`280-420ms`) with pre-click deceleration and `1 -> 0.92 -> 1` click squash.
- **Dead static holds (`> 0.8s` with zero pixel motion)**: Kills momentum. Maintain subtle 1-2% continuous camera drift (`scale` or `translateY`) during any reading beat.
- **Simultaneous all-at-once element dumps**: Overwhelms the eye. Stagger sibling items by `40-140ms` (`1-4 frames` at 30fps).

## Typography

- **Paragraphs or > 5 words on kinetic title cards**: Unreadable at 1.2-2.4s shot lengths. Cut to 1-5 punchy words.
- **Default loose tracking (`0em`+) on large display headers**: Looks unstyled. Tighten hero display tracking to `-0.04em` and UI headings to `-0.02em`.
- **Rainbow gradients, heavy drop shadows, or thick strokes on text**: Looks dated. Use crisp solid `#FFFFFF` or `#090D16` with >= 7:1 contrast (or >= 4.5:1 text / >= 3:1 handles in conditional skeleton-wireframe shots per Change 3); use blur-rack or subtle opacity contrast for hierarchy.
- **Generic typewriter cursor on non-prompt headlines**: Reserve blinking carets strictly for prompt bars, dates, or hook openers.

## UI and Framing

- **Background graph-paper / matrix grids to fake pixel motion**: Screams low-craft template and games optical-flow checks without adding visual quality. Use clean solid `#FFFFFF` / `#FAFAFA` / `#000000` / `#06152B` studio canvases or subtle noise-textured ambient washes.
- **Spinning branded logo wiper doors between scenes (e.g., a 3D brand card sweeping across cuts)**: Looks like a 2012 PowerPoint transition. Use true 6-10f `#camera-rig` whip-zoom cuts and reserve the brand logo strictly for the single final `P7_LOGO_LOCK_OUTRO`.
- **Uniform Ken Burns slow-zoom creep (`scale: 0.95 -> 1.15` over 3s) on static slides**: Flat, lifeless pacing. Pair crisp reading holds with real live UI interactions and high-contrast whip bursts (`p99 / median >= 3.5x`).
- **Generic wavy SVG area charts and text-only dark-gray toast clouds**: Immediately reads as synthetic placeholder UI. Use real `@coss/style` coss ui Particles with rich typography, badges, avatars, and authentic product states.
- **Dead black frame 0 (`0.00s` blank void)**: Kills instant autoplay retention. Frame 0 must already display the opening hero UI or kinetic typography in motion.
- **Tiny floating cards (`< 45%` viewport width) stranded in 70% empty white/black void**: Looks like an unframed CSS sandbox. Scale focal coss ui Particles to occupy 55%-85% of the 1920x1080 viewport (with `>= 28px-42px` effective UI text).
- **Overlapping un-unmounted scenes or semi-transparent overlays colliding with card text**: Instantly looks broken. Strictly isolate every scene in `position: absolute; inset: 0; overflow: hidden` and hard-unmount Shot `N` at the exact cut frame of Shot `N+1`.
- **Static camera slideshows (`> 50%` static frames with sluggish `0.8s` micro-nudges)**: Feels like PowerPoint. Wrap every scene in `#camera-rig` with continuous drift and real 6-10f whip transitions hitting `>= 1,500-2,500+ px/s`.
- **Two raw blurry CSS `radial-gradient` circles on `#000000`**: Screams LLM-generated CSS slop. Use crisp `@coss/style` architectural surfaces, subtle grain, or tightly art-directed ambient washes.
- **Hand-coding fake HTML/CSS UI lookalikes or using Babel Standalone / remote CDNs in HyperFrames**: Fails deterministic frame-0 rendering in headless Chrome and breaks coss ui fidelity. Always pre-bundle real `@coss/style` React components and local fonts via `ui-src/` Vite build into `assets/ui/coss-bundle.js` and `assets/ui/coss-bundle.css` (see `references/coss-ui-hyperframes-pipeline.md`).
- **Inventing ad-hoc UI styling, custom palettes, or non-coss fonts when the user did not supply a UI reference**: Strictly forbidden. Default to **coss ui Particles** (`@coss/style`, https://coss.com/ui/particles) using its exact default neutral/semantic tokens, translucent alpha borders (`--border`, `--input`), `0.625rem` radius, and `Inter` + `Geist Mono` fonts.
- **Raw unzoomed 100% screen recordings**: Tiny unreadable text and noisy chrome. Rebuild simplified vector UI and macro-zoom `1.35x-2.25x` into the active component.
- **Busy full sidebars, 10-column tables, or real dense dashboards**: Strips focus. Show 2-4 clean rows and blur peripheral UI outside the 35-55% focal band.
- **Generic AI visual clichés (glowing neon brains, floating circuit lines, purple matrix grids, excessive sparkle icons)**: Screams template/slop. Let realistic prompts, clean cards, and authentic product typography carry the AI narrative.
- **Harsh dark drop shadows (`rgba(0,0,0,0.5)`) on light cards**: Looks muddy. Use diffused ambient shadows (`0 24px 64px -16px rgba(15,23,42,0.18)`) plus a crisp `1px` border.
- **Flat 2D ortho-only dashboards for the entire runtime (where `tilt_2_5d` is `allowed`)**: Lacks depth in presets where `references/capability-matrix.json` sets `tilt_2_5d: allowed`. Inject at least 1-3 `P4_2_5D_TILT_SHIFT_UI` hero planes (`rotateX/Y` + peripheral DOF blur). Presets where `references/capability-matrix.json` sets `tilt_2_5d: forbidden` (such as `micro_interaction_loop`) use orthographic projection without perspective foreshortening.

## Color and Lighting

- **Flat mid-grey backgrounds (`#777`–`#CCC`)**: Washes out contrast. Stick to crisp light (`#FFFFFF`/`#FAFAFA`) or pure dark (`#000000`/`#06152B`) with soft radial ambient blooms.
- **Clashing multi-hue palettes (> 2 accent colors)**: Breaks brand cohesion. Lock to 1 primary accent + 1 analogous glow stop.
- **Unmotivated continuous light mode with zero polarity breaks**: Feels monotonous past 30s. Insert 2-7 deliberate dark/light polarity flips at act boundaries.

## Audio and Pacing

- **Silent UI interactions (clicking, typing, or popping cards with zero Foley)**: Breaks tactile feel. Pair every interaction with `keystroke_soft`, `ui_click_crisp`, `chip_pop`, or `whoosh_filtered`.
- **Cutting off-onset (visual cuts drifting away from audio transients)**: Feels amateur. Keep `cuts_on_onset_ratio >= 0.75` (and see `references/admitted-spec-v3.1.0.md` for `micro_interaction_loop` onset & reduced-motion crossfade alignment rules).
- **Uniform 4-second shots from start to finish**: Predictable rhythm. Vary shot lengths between 1.2s kinetic snaps and 6-10s hero agent sequences (median `2.2-3.6s`).
- **Overly loud music masking voiceover or SFX**: Keep music `-24` to `-19 dBFS` under VO, or `-16` to `-12 dBFS` when instrumental-only.

## Subjects

- **Live-action humans, talking heads, hands, or desk/monitor framing**: Strictly banned. Keep 100% of frames inside the digital canvas.
- **Stock corporate B-roll or generic lifestyle clips**: Breaks immersion unless explicitly requested for a travel/consumer vertical—even then, prefer product-embedded cards over full-bleed stock footage.
