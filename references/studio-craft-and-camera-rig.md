# Studio Craft, Framing, Camera Rig & Render Audit (v5.0)

This guide closes the exact gap between studio-grade AI SaaS launch films and flat, static, AI-generated HTML slideshows. Follow every rule below whenever storyboarding or coding a video.

## 1. Frame-0 Live Canvas Lock

- **Frame 0 (`0.00s`) MUST NEVER be a solid black or blank screen.**
- Start immediately on an active visual frame (the hero toolbar pill, crisp opening kinetic word, or macro-framed UI canvas already in motion).
- If a dark canvas is intentional (`mobile-editorial-dark`, `event-kinetic-teaser`), the opening typographic or UI focal element must already be visible and moving by frame 0-2.

## 2. Macro Viewport Occupancy (Kill "Tiny Card in Empty Void")

- **55%-85% Viewport Rule**: The active focal UI component (a coss ui Card, Command dialog, Approval stack, or Toolbar) MUST occupy **55%-85%** of the 1920x1080 frame width—or bleed past the viewport edges during `3.5x-6x` macro shots (`micro-interaction-loop`).
- **No Full Zoomed-Out Dashboards**: NEVER render a full-page SaaS app (`sidebar + topbar + 4 KPI cards + area chart + 6-column table`) at `1.0x` scale. Crop ruthlessly to **one** focal coss ui Particle (e.g., 1 focused card, 2-4 clean rows, or 1 live control) scaled up via CSS `transform: scale(...)` so body text renders at **>= 28px-42px effective screen height** on 1080p.
- **No Empty Mobile Voids**: In `mobile-editorial-dark`, fill the phone screen cleanly with chat bubbles, inline rendered cards, and bottom controls—never leave 40% dead white space at the bottom of the phone bezel.

## 3. Strict Layer Isolation & Zero-Collision Hygiene

- **Absolute Scene Isolation**: Every shot/scene MUST live inside its own full-bleed container (`position: absolute; inset: 0; overflow: hidden`).
- **Hard Unmount on Cut**: When Shot `N+1` starts at frame `F`, Shot `N` MUST immediately switch to `display: none` / `visibility: hidden; opacity: 0` on frame `F` (unless executing an intentional 6-10f whip-zoom or mask wipe). NEVER leave a previous headline visible underneath a logo outro or next scene.
- **No Overlay-on-Text Collisions**: Status confirmations (such as a checkmark confirm wipe) MUST use an opaque or solid-washed full-screen backdrop (`opacity: 1` radial wash) or replace the card cleanly—never float a semi-transparent checkmark badge directly over readable body text.
- **Mobile Notch Safe Zone**: In `mobile-editorial-dark`, place scrollable chat streams inside an inner clipped viewport (`overflow: hidden`) starting strictly below the top status bar / Dynamic Island (`padding-top >= 64px`) so scrolled bubbles never collide with the notch.

## 4. Mandatory Camera Rig Layer (Kill Static Slideshows)

Static element tweaks inside a frozen viewport produce 60%-95% static frames and feel like PowerPoint. Every scene MUST be wrapped in a `#camera-rig` container (`transform-origin: center center; will-change: transform, filter`) driven by the paused GSAP timeline:

- **Continuous Camera Life**: Even during reading beats, keep `#camera-rig` drifting (`scale` +6% to +15%/s, subtle pan, or gentle 2.5D `rotateY` orbit of 4-8 deg) so there are zero dead static holds `> 0.6s`.
- **Real High-Velocity Whip Transitions**: Studio transitions hit **1,500-7,500+ px/s** at 1080p. Achieve this by moving `#camera-rig` across **700-1920px** or **1.8x-3.5x scale** inside **6-10 frames (`200-330ms`)**:
  - **Whip Exit**: `ease: "expo.in"` (`cubic-bezier(0.7, 0, 0.95, 0.2)`) + transient motion blur (`filter: blur(0px -> 14px)`).
  - **Whip Arrival**: `ease: "expo.out"` (`cubic-bezier(0.12, 1, 0.22, 1)`) + blur clear (`filter: blur(14px -> 0px)`).
- **Never Substitute Slow Nudges**: Do not replace camera whips with slow `0.8s power2.out` `y: 30` fades.

## 5. Art Direction & Lighting Craft (Kill "AI CSS Slop")

- **Ban Dual Blurry CSS Circles**: Never fake studio bokeh by placing two raw `radial-gradient` / `blur(80px)` pink/brown circles on `#000000`. Use subtle, tightly controlled architectural lighting—either crisp `@coss/style` neutral surfaces with fine SVG noise/grain (`opacity: 0.03-0.04`) or layered soft-edge ambient washes integrated into the composition.
- **Real Depth Hierarchy in Parallax Clouds (`P11`)**: Do not scatter identical tiny dark toast cards behind a flat black rectangle label. Build 3 genuine Z-depth planes (`scale: 0.55` blurred `4px`, `scale: 0.95` sharp, `scale: 1.35` foreground fast-sweep) moving at `0.5x / 1.0x / 1.8x` relative speed with clean typographic separation.

## 6. Mandatory Render-Inspect-Fix Loop

Before delivering any rendered `.mp4`, you **MUST** run `scripts/audit_render.py <output.mp4> --module <module_id>` and visually inspect the generated 24-frame contact sheet (`audit_sheet.jpg`):

1. **Automated Gate Check**: Confirm PASS on Frame-0 luma/content, `static_pct` ceiling, and `p99_px_s` whip velocity floor.
2. **Visual Inspection**: Open `audit_sheet.jpg` and check every tile for:
   - Dead black frame 0.
   - Overlapping/colliding text or un-unmounted previous scenes.
   - Tiny cards occupying `< 50%` of the frame width.
   - Unreadable microscopic UI text or full zoomed-out sidebar+table dashboards.
   - Clipped mobile notch content or cheap dual-circle CSS blobs.
3. **Fix and Re-Render**: If any automated gate or visual check fails, fix the code and re-render before handing the video to the user.
