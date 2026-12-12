# Studio Craft, Framing, Camera Rig & Render Audit (v5.1)

This guide closes the exact gap between studio-grade AI SaaS launch films and AI-generated HTML slideshows—including banning metric-gaming hacks like moving graph-paper grids, spinning logo wiper doors, and uniform Ken Burns slow-zoom creep.

## 1. Frame-0 Live Canvas Lock

- **Frame 0 (`0.00s`) MUST NEVER be a solid black or blank screen.**
- Start immediately on an active visual frame (the hero toolbar pill, crisp opening kinetic word, or macro-framed UI canvas already in motion).

## 2. Macro Viewport Occupancy & Real Product Focus

- **55%-85% Viewport Rule**: The active focal UI component (a real `@coss/style` coss ui Particle—Card, Command dialog, Approval stack, or Toolbar) MUST occupy **55%-85%** of the 1920x1080 frame width—or bleed past the viewport edges during `3.5x-6x` macro shots (`micro-interaction-loop`).
- **Mobile Macro Zoom (`mobile-editorial-dark`)**: Start on the full-height phone bezel (`84%` viewport height), then zoom `#camera-rig` **`1.55x-1.85x`** directly into the active chat bubbles and CTA button so text is large, crisp, and effortless to read—never leave the phone as a narrow static column for the entire video.
- **No Full Zoomed-Out Dashboards or Fake Wavy Charts**: NEVER render a full-page SaaS app (`sidebar + topbar + 4 KPI cards + generic wavy SVG area chart + 6-column table`) at `1.0x` scale. Crop ruthlessly to **one** focal coss ui Particle scaled so body text renders at **>= 28px-42px effective screen height** on 1080p.

## 3. Strict Layer Isolation & Zero-Collision Hygiene

- **Absolute Scene Isolation**: Every shot/scene MUST live inside its own full-bleed container (`position: absolute; inset: 0; overflow: hidden`).
- **Hard Unmount on Cut**: When Shot `N+1` starts at frame `F`, Shot `N` MUST immediately switch to `display: none` / `visibility: hidden; opacity: 0` on frame `F`. NEVER leave a previous headline visible underneath a logo outro or next scene.
- **No Overlay-on-Text Collisions**: Status confirmations (such as a checkmark confirm wipe) MUST use an opaque full-screen wash (`opacity: 1`) or cleanly replace the card—never float a semi-transparent badge over readable body text.
- **Mobile Notch Safe Zone**: Place scrollable chat streams inside an inner clipped viewport (`overflow: hidden`) starting strictly below the top status bar / Dynamic Island (`padding-top >= 64px`).

## 4. Real Studio Transitions & Camera Choreography (NO Metric-Gaming Hacks)

**STRICTLY BANNED SHORTCUTS (Never use these to fake motion or spike velocity):**

- **NO Background Graph-Paper / Matrix / Wireframe Grids**: Never place a scrolling or static graph-paper grid behind scenes to reduce `static_pct` or fill empty space. Use clean `#FFFFFF` / `#FAFAFA` / `#000000` / `#06152B` studio canvases or subtle noise-textured ambient washes.
- **NO Spinning Logo Wiper Doors Between Scenes**: Never wipe a giant branded logo card (`"K KRONOS"` / 3D spinning door) across the screen between shots. The brand logo/wordmark appears **ONCE** in the final outro lock (`P7_LOGO_LOCK_OUTRO`).
- **NO Uniform Ken Burns Slow-Zoom Creep**: Do not slap a constant linear `scale: 0.95 -> 1.15` crawl onto a static slide and call it animation.

**REQUIRED STUDIO MOTION RECIPES:**

- **True Whip-Zoom Cut (Zero Logo Door)**:
  - Last 6 frames of Shot `N`: animate `#camera-rig` `scale: 1.0 -> 2.2` (or `translateX: 0 -> -900px`) with `ease: "expo.in"` + `filter: blur(0px -> 14px)`.
  - Exact cut frame `F`: hard-unmount Shot `N` (`display: none`), show Shot `N+1`.
  - First 8 frames of Shot `N+1`: animate `#camera-rig` `scale: 0.72 -> 1.0` (or `translateX: 900px -> 0`) with `ease: "expo.out"` + `filter: blur(14px -> 0px)`.
- **Kinetic Word Focus-Rack**: `110-180px` tight-tracked (`-0.04em`) display typography; stagger each word by 3-4 frames (`blur: 16px -> 0px`, `scale: 0.94 -> 1.0`, `y: 18px -> 0`, `ease: "expo.out"`). Hard cut cleanly on the next beat.
- **Living UI Interactions**: Drive real state changes inside the `@coss/style` UI (curved quadratic-bezier cursor clicks with `1 -> 0.92 -> 1` squash, card stack promotions, live resize handles with updating `W x H` badges, realistic prompt typing, spring-popped status pills) paired with subtle `3-6%` camera follow-through—NOT dead slides with background grids.

## 5. Art Direction & Lighting Craft

- **Ban Dual Blurry CSS Circles**: Never fake studio bokeh by placing two raw `radial-gradient` / `blur(80px)` circles on `#000000`.
- **No Text-Only Dark-Gray Toast Clouds**: For `P11_Z_DEPTH_PARALLAX_CLOUD`, use visually distinct, rich coss ui Particles (badges, avatars, progress rings, structured headers) at 3 genuine Z-depth planes (`scale: 0.55` blurred `4px`, `scale: 0.95` sharp, `scale: 1.35` foreground fast-sweep)—never 6 identical dark gray text rectangles behind a flat black label box.

## 6. Mandatory Render-Inspect-Fix Loop

Before delivering any rendered `.mp4`, run `python3 scripts/audit_render.py <output.mp4> --module <module_id>` and **visually inspect `audit_sheet.jpg`** for:

1. Automated `PASS` on Frame-0 luma, motion pacing, and whip-burst velocity.
2. Zero background graph-paper grids and zero mid-video logo wiper doors.
3. Zero dead black frame 0, zero overlapping scenes/text, zero tiny `< 50%` floating cards, zero full zoomed-out dashboards, and zero clipped mobile notch bubbles.

Fix and re-render until every automated and visual check passes.
