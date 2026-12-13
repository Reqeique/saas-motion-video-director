# Editorial Agentic Primitives (`A1`–`A16`)

Every shot in a video MUST use one of these 16 strictly orthographic 2D primitives on the `#FCFCFA` / `#FFFFFF` light canvas (except `A10_dark_climax` or a single dark artifact cutaway). Zero 3D/2.5D tilts, zero polarity strobing, zero metric-gaming grids.

## Core Narrative & Execution Primitives (`A1`–`A10`, Apollo Foundation)

### `A1` — Desktop Window Establisher & Zoom-Through Entry / Exit
- Clean app window floating over a soft periwinkle-violet desktop wallpaper halo (or warm desk monitor frame). Smooth `cubic-bezier(0.33, 0, 0.00, 1)` zoom-in straight into the prompt composer (`1.0x → 2.6x`), mirrored on exit.

### `A2` — Macro Prompt Composer (Live Typing + Pull-Back + Send Click)
- Starts tight (`1.9x–2.45x`) on top-left of a crisp white rounded prompt box (`border: 1.5px solid rgba(99, 91, 255, 0.36)`), typing real operational copy at `28–44 chars/s`. Pulls back smoothly to `1.28x` revealing context selectors and the primary Send button, clicked pixel-exact by the macOS cursor.
- **Variant `A2_split`**: Split-screen with live calendar/data grid on left (`45%`) and docked AI prompt pane on right (`55%`).

### `A3` — Kinetic Typographic Interstitial (Blur-Rack or Fast-Typed)
- Pure light canvas, centered `Inter` Medium (`76–90px`, `-0.032em` tracking, `#111827`), strictly **1–2 short lines** (`"You ask, / Apollo knows"`, `"Turn rough ideas into / finished work"`, `"Computer works."`).
- Reveals via `180ms` word-by-word Gaussian blur-rack (`blur(11px) → 0`) OR crisp fast character typing with an accent-colored final keyword (e.g., `ChatGPT Work`). Subtle continuous scale breathing (`0.93 → 1.09`).

### `A4` — `"Working • 0.1s"` Chevron Morph + Vertical Hairline Reasoning Rail
- Starts on a macro centered rounded chevron icon (`[^v]`, `2.5x`), glides left to reveal `"Working • 0.1s"` with a live tenths-of-a-second counter (`0.1s → 1.5s`), draws a `1px` vertical hairline downward, streams concise gray reasoning text, and cascades staggered tool-call chips (`>_ Loading leasing & calendar data`).

### `A5` — Centered Single-Step Tool Carousel
- Isolated light canvas with a single centered horizontal step row (`[icon chip] Verifying Unit 4C & work orders`) at `1.5x` macro scale, rolling vertically every `0.45s–0.85s` with active-word ink contrast (`#18181B` vs `#9CA3AF`).

### `A6` — Gradient Shimmer Status Beat
- Centered single-line status phrase (`"Planning next moves"`, `52–58px` `Inter` Medium) on `#FCFCFA` with a luminous sweeping text gradient (`#4F46E5 → #8B5CF6 → #EC4899`) gliding smoothly across the letterforms.

### `A7` — Interactive Triage Pills + Inline Note Composer
- `"Worked for a few seconds"` header -> stacked entity rows with rounded pills (`[✓ Shown]` / `[× Not Shown]`) and `+ Add Note`. Cursor clicks `[✓ Shown]` (soft violet tint + border), scrolls to next row, opens inline textarea, types a human note, and clicks `[Save Note]`.

### `A8` — Human-in-the-Loop Approval Card Stack
- Bordered white action card with recipient/action metadata, preview body, `[Deny Esc]` on left, and primary `[Allow]` on right. Cursor clicks `[Allow]` -> button flips immediately to muted `[Sent]` -> crisp vertical scroll brings next queued card center-frame.

### `A9` — Checkmark Confirm Morph & Sidebar `New Chat` Cut
- **`A9_confirm`**: Centered `"Yes"` compresses and morphs via Smart Bounce into a glowing periwinkle-violet rounded square with an animated crisp white SVG checkmark stroke.
- **`A9_sidebar`**: Macro left-edge framing (`1.8x`) of the sidebar over periwinkle wallpaper blur; cursor hovers `New Chat` and clicks straight into a fresh composer.

### `A10` — Full Platform Orchestra Reveal + Single Dark-Indigo Brand Climax
- **`A10_orchestra`**: Full-bleed dreamy periwinkle gradient backdrop framing a crisp floating multi-panel workspace (slim dark icon rail + 2×2 `Tasks / Calendar / Residents / Move-Ins` cards + docked AI chat pane). Enters as clean skeletons and crossfades staggered into live rows with continuous push-in.
- **`A10_dark_climax`**: The **only** dark polarity flip — `#0D0E18` deep midnight-indigo canvas with drifting luminous purple top-right radial aura; spinning brand mark settles center and parts horizontally to reveal `"Meet [Mark] [Product]"`.

---

## Artifact Proof, Multi-Agent & Async Primitives (`A11`–`A16`, ChatGPT Work + Perplexity Computer)

### `A11` — Mode Toggle / File Drop / Voice Waveform Prompt
- Extends `A2` with three high-craft input openings:
  1. **Segmented Mode Toggle**: Macro pill switching `Ask` → `Computer` (or `Chat` → `Work`) via real cursor click before the prompt expands.
  2. **Drag-and-Drop File Attachment**: Cursor drops an `.xlsx` / `.pdf` file chip directly into the composer header (`NVDA_Val_Model_v119.xlsx · 47.5 KB`).
  3. **Live Voice Dictation Waveform**: Animated vertical audio bars scrolling right-to-left with live `0:06` timer and stop/send buttons, snapping cleanly into transcribed text.

### `A12` — Full-Screen App-Icon Action Carousel
- Pure light canvas with a centered crisp brand/app icon (`48–56px`) paired with a single muted action phrase (`[Gmail] Searching for suppliers` → `[Slack] Analyzing team feedback` → `[Sheets] Building scorecards` → `[Notion] Reading project notes`), switching cleanly every `0.55s–0.85s` with subtle opacity/translate snap.

### `A13` — Multi-Agent Progress Table & Stacked Progress Cards
- **`A13_table`**: Clean bordered card titled `"Researching [topic]  0.5s → 2.5s"` with columns (`Research Agent`, `Source site`, `Result`) where skeleton bars snap row-by-row into live checkmarked completions (`Zillow`, `Google Maps`, `Airbnb`, etc.).
- **`A13_stack`**: Vertical stack of 3–4 compact rounded cards (`Downloading`, `Trimming clip`, `Adding text overlay`, `Rendering final 61%`) with live mini progress bars and percentage counters, or `"Running Subagents"` rows tagged with model/role pills.

### `A14` — Clickable File Chip → Real Artifact Pan / Scroll / Inline Edit
- Cursor clicks a compact bordered file chip (`NVDA_Val_Model_v120.xlsx [Open]` or `Leadership-Deck.pptx [Open]`), immediately expanding into a **real, legible artifact**:
  - **Spreadsheet Pan**: Crisp P&L / financial model with yellow highlighted forecast cells (`#FEF08A`), smoothly panning horizontally across columns (`2025 → 2027`) at `1.3x–1.6x` macro zoom.
  - **Vertical Slide Strip**: Numbered slides (`1`, `2`, `3`...) scrolling smoothly up the center, or an **inline comment popover** on a slide that transforms a line chart into a highlighted bar chart live.
  - **Interactive Webapp Cutaway**: Optional single dark interactive visualization (e.g., supplier/customer node graph) before returning to the light canvas.

### `A15` — Async Notification Toast & Connector Toggle
- **`A15_connect`**: Clean centered authorization card (`[Slack] Connect Slack · Authorize access`) where the cursor clicks gray `[Connect]` -> snaps immediately to crisp green `[Connected]` (`#16A34A`).
- **`A15_toast`**: Floating rounded notification card (`● Ready for Review · 1s ago` / `"Here's your 36 second clip"` or incoming Slack message banner above a `Scheduled` tasks list) proving background autonomy.

### `A16` — Split-Screen Rolling-Verb Showcase & Orbital App Cloud
- **`A16_orbit`**: Centered `"Connect to thousands of apps"` surrounded by a clean radial cloud of crisp app icons with gentle outward parallax drift.
- **`A16_split_reel`**: Left `62%` vertically scrolls real finished web apps, dashboards, and docs; right `38%` anchors the product noun (`Computer`) while cycling crisp verbs (`researches` → `builds` → `codes` → `schedules` → `creates`) every `0.55s–0.75s`, snapping into centered `"[Product] works."` -> clean brand lockup!
