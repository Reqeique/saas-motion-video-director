# Anti-Patterns (What to Avoid)

Every banned pattern below breaks the high-craft AI SaaS sizzle aesthetic. Replace each with its mandated alternative.

## Motion and Transitions

- **Generic opacity fade-ins (`opacity: 0 -> 1` alone)**: Feels like a slide deck. Replace with `word_blur_rack` (`blur: 16px -> 0px` + `scale: 0.96 -> 1`) or `panel_enter` (`translateY` + `cubic-bezier(0.16, 1, 0.3, 1)`).
- **Cross-dissolves between scenes**: Kills rhythmic punch. Replace with 0-frame `hard_cut_onset`, 8-frame `whip_zoom_in`, or 12-frame `radial_bloom_wipe`.
- **Linear or symmetrical `ease-in-out` on UI entrances**: Looks robotic and sluggish. Replace with exponential ease-out (`cubic-bezier(0.16, 1, 0.3, 1)`) for arrivals and spring `(320, 24, 0.9)` for clicks/chips.
- **Bouncy rubber-band overshoot on large cards**: Cheapens enterprise UI. Reserve spring overshoot strictly for small pills, badges, and buttons (`<= 160px`).
- **Stiff, tiny, or straight-line cursors**: Immediately exposes fake animation. Use a consistent `48-56px` cursor on quadratic bezier arcs (`280-420ms`) with velocity-reactive banking (`±18deg`), motion-trail ghost echoes, `1 -> 0.80 -> 1` spring click squash, dual ripples, and cursor-coupled UI block panning.
- **Dead static holds (`> 0.8s` with zero pixel motion)**: Kills momentum. Maintain subtle 1-2% continuous camera drift (`scale` or `translateY`) during any reading beat.
- **Simultaneous all-at-once element dumps**: Overwhelms the eye. Stagger sibling items by `40-140ms` (`1-4 frames` at 30fps).

## Typography

- **Paragraphs or > 5 words on kinetic title cards**: Unreadable at 1.2-2.4s shot lengths. Cut to 1-5 punchy words.
- **Default loose tracking (`0em`+) on large display headers**: Looks unstyled. Tighten hero display tracking to `-0.04em` and UI headings to `-0.02em`.
- **Rainbow gradients, heavy drop shadows, or thick strokes on text**: Looks dated. Use crisp solid `#FFFFFF` or `#090D16` with >= 7:1 contrast; use blur-rack or subtle opacity contrast for hierarchy.
- **Generic typewriter cursor on non-prompt headlines**: Reserve blinking carets strictly for prompt bars, dates, or hook openers.
- **Unbundled CDN fonts or defaulting to `Instrument Serif`**: Headless Chromium often falls back silently to generic system fonts when external CDNs fail. Bundle local or base64-inlined `@font-face` fonts (e.g., `Host Grotesk` + `JetBrains Mono`).

## UI and Framing

- **Raw unzoomed 100% screen recordings**: Tiny unreadable text and noisy chrome. Rebuild simplified vector UI and macro-zoom `1.35x-2.25x` into the active component.
- **Busy full sidebars, 10-column tables, or real dense dashboards**: Strips focus. Show 2-4 clean rows and blur peripheral UI outside the 35-55% focal band.
- **Generic AI visual clichés (glowing neon brains, floating circuit lines, purple matrix grids, excessive sparkle icons)**: Screams template/slop. Let realistic prompts, clean cards, and authentic product typography carry the AI narrative.
- **Harsh dark drop shadows (`rgba(0,0,0,0.5)`) on light cards**: Looks muddy. Use diffused ambient shadows (`0 24px 64px -16px rgba(15,23,42,0.18)`) plus a crisp `1px` border.
- **Flat 2D ortho-only dashboards for the entire runtime**: Lacks depth. Inject at least 1-3 `P4_2_5D_TILT_SHIFT_UI` hero planes (`rotateX/Y` + cursor-coupled panning).
- **Inventing custom UI blocks, SVG diagrams, or monogram logo badges when a repo is provided**: Breaks product authenticity. Build every UI shot strictly from real components and real brand marks in the codebase.
- **Boiling animated grain over UI text**: Makes small UI labels fuzzy. Lock static micro-pixel grain onto UI cards and reserve animated film grain for kinetic title cards and outros.

## Color and Lighting

- **Flat mid-grey backgrounds (`#777`–`#CCC`) or forced blue glows on monochrome apps**: Washes out contrast or clashes with neutral products. Stick to `#FAFAFA`/`#FFFFFF` and `#09090B`/`#000000` for monochrome dev tools.
- **Clashing multi-hue palettes (> 2 accent colors)**: Breaks brand cohesion. Lock to 1 primary accent + 1 analogous glow stop.
- **Unmotivated continuous light mode with zero polarity breaks**: Feels monotonous past 30s. Insert 2-7 deliberate dark/light polarity flips at act boundaries.

## Audio and Pacing

- **Silent UI interactions or generic stock whoosh/ding SFX**: Pair typing and clicks with dry tactile Foley, and let genre-driven music transients (e.g., dark Phonk, minimal techno) carry cuts instead of cheesy stock whooshes or chimes.
- **Cutting off-onset (visual cuts drifting away from audio transients)**: Feels amateur. Keep `cuts_on_onset_ratio >= 0.75`.
- **Uniform 4-second shots from start to finish**: Predictable rhythm. Vary shot lengths between 1.2s kinetic snaps and 6-10s hero agent sequences (median `2.2-3.6s`).
- **Overly loud music masking voiceover or SFX**: Keep music `-24` to `-19 dBFS` under VO, or `-16` to `-12 dBFS` when instrumental-only.

## Subjects

- **Live-action humans, talking heads, hands, or desk/monitor framing**: Strictly banned. Keep 100% of frames inside the digital canvas.
- **Stock corporate B-roll or generic lifestyle clips**: Breaks immersion unless explicitly requested for a travel/consumer vertical—even then, prefer product-embedded cards over full-bleed stock footage.
