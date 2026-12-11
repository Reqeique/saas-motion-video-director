# Mandatory coss ui Particles Pre-Bundle Pipeline for HyperFrames

Because HyperFrames renders standard HTML documents using headless Chrome and captures frames deterministically, **never** hand-code fake HTML/CSS lookalikes, **never** use Babel Standalone, and **never** rely on remote CDNs for React, Tailwind, or fonts.

Whenever you build a HyperFrames composition and the user has **not** provided their own UI reference, you **MUST** execute this exact Vite pre-bundle workflow so real `coss ui` (`@coss/style`) components and local fonts render cleanly on frame 0 with zero unstyled flashes.

## Step 1: Scaffold `ui-src/` and Install `@coss/style`

Inside the HyperFrames project directory, initialize a dedicated Vite + React + TypeScript + Tailwind CSS v4 build folder and install `@coss/style` plus local fonts:

```bash
npm create vite@latest ui-src -- --template react-ts
cd ui-src
npm install
npm install -D tailwindcss @tailwindcss/vite
npm install @fontsource/inter @fontsource/geist-mono
npx shadcn@latest init @coss/style
```

Add any specific coss ui primitives or particles needed by the storyboard (e.g., `npx shadcn@latest add @coss/ui` or individual components like `card`, `button`, `badge`, `table`, `dialog`, `tabs`, `input-group`, `command`, `popover`).

## Step 2: Mount Real coss ui Components (`ui-src/src/main.tsx`)

Import real coss ui components from `./components/ui/...`, import local fonts so headless Chrome never waits on remote font requests, and wrap every mount root in `<div className="isolate relative font-sans">` so Base UI portals (Dialogs, Popovers, Menus, Selects) stack cleanly and default body typography stays in `Inter` (reserving `Geist Mono` for code/`<kbd>`):

```tsx
import '@fontsource/inter/400.css';
import '@fontsource/inter/500.css';
import '@fontsource/inter/600.css';
import '@fontsource/inter/700.css';
import '@fontsource/geist-mono/400.css';
import '@fontsource/geist-mono/500.css';
import './index.css';

import { createRoot } from 'react-dom/client';
import { Card, CardHeader, CardTitle, CardContent } from './components/ui/card';
import { Button } from './components/ui/button';

const container = document.getElementById('coss-ui-mount');
if (container) {
  createRoot(container).render(
    <div className="isolate relative font-sans">
      <Card className="w-[480px]">
        <CardHeader>
          <CardTitle>Product Demo Overlay</CardTitle>
        </CardHeader>
        <CardContent>
          <Button>Get Started</Button>
        </CardContent>
      </Card>
    </div>
  );
}
```

For multi-shot compositions, register a map of scene mount IDs (e.g., `#coss-scene-1`, `#coss-scene-2`) in `main.tsx` and mount each scene's real coss ui Particle tree into its matching `.clip` container.

## Step 3: Lock Deterministic Output Filenames (`ui-src/vite.config.ts`)

Configure Vite so rebuilds always write predictable, hash-free local files into `../assets/ui/`:

```ts
import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';
import tailwindcss from '@tailwindcss/vite';

export default defineConfig({
  plugins: [react(), tailwindcss()],
  build: {
    outDir: '../assets/ui',
    emptyOutDir: true,
    rollupOptions: {
      output: {
        entryFileNames: 'coss-bundle.js',
        assetFileNames: 'coss-bundle.[ext]',
      },
    },
  },
});
```

Build the bundle from `ui-src/`:

```bash
npm run build
```

Verify that both `../assets/ui/coss-bundle.js` and `../assets/ui/coss-bundle.css` exist and are non-empty before touching the HyperFrames HTML.

## Step 4: Reference the Local Bundle in HyperFrames `index.html`

Load the pre-bundled local CSS and JS inside your HyperFrames composition `index.html`, wrap each mount node in a `.clip` container, and drive all motion through HyperFrames' paused GSAP timeline (`window.__timelines`) using snappy exponential easing (`expo.out`) and transform/blur motion (never opacity-only fade-ins):

```html
<!doctype html>
<html>
  <head>
    <meta charset="UTF-8" />
    <link rel="stylesheet" href="./assets/ui/coss-bundle.css" />
    <script src="./assets/vendor/gsap.min.js"></script>
  </head>
  <body>
    <div data-composition-id="main" data-start="0" data-width="1920" data-height="1080">
      <div class="clip" data-start="0" data-duration="5" data-track-index="1">
        <!-- React mounts real coss ui Particles right here -->
        <div id="coss-ui-mount"></div>
      </div>
    </div>

    <script type="module" src="./assets/ui/coss-bundle.js"></script>
    <script>
      const tl = gsap.timeline({ paused: true });
      tl.from("#coss-ui-mount", {
        y: 36,
        scale: 0.96,
        filter: "blur(8px)",
        opacity: 0,
        duration: 0.42,
        ease: "expo.out"
      });
      window.__timelines = { main: tl };
    </script>
  </body>
</html>
```

## Key Caveats for Headless Chrome / HyperFrames Rendering

1. **Zero Runtime Transpilers or Remote CDNs**: Never load `@babel/standalone`, Tailwind CDN, or remote Google Fonts links in `index.html`. Bundle everything (React, coss ui, Tailwind CSS v4, Inter, Geist Mono, and GSAP) locally so frame 0 renders identically on every run.
2. **No `font-mono` Leak on Root**: Some `@coss/style` starters apply `font-mono` on `<html>`. Explicitly set `font-sans` on your root/mount wrapper so UI chrome renders in `Inter` and only code/`<kbd>` elements render in `Geist Mono`.
3. **Base UI Portal Isolation**: Always keep `isolation: isolate` (`className="isolate relative"`) on the mounted wrapper so portaled coss ui Dialogs, Popovers, and Menus never clip behind sibling layers.
4. **Deterministic Timeline Seeking**: Do not rely on CSS `animation: infinite` keyframes (such as unpaused shimmer loops) for hero motion; drive stateful reveals, shimmers, and transforms through the paused GSAP timeline (`window.__timelines`) so HyperFrames can seek cleanly to any frame.
5. **Mandatory Preflight Verification**: Before finishing any HyperFrames build, verify on disk:
   - `ui-src/src/components/ui/` contains the installed coss ui components.
   - `assets/ui/coss-bundle.js` and `assets/ui/coss-bundle.css` exist and are non-empty.
   - `index.html` imports `./assets/ui/coss-bundle.css` and `./assets/ui/coss-bundle.js` with zero Babel Standalone tags and zero hand-coded fake HTML/CSS UI cards replacing coss ui.
