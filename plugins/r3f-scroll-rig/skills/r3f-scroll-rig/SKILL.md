---
name: r3f-scroll-rig
description: "Synchronize 3D React Three Fiber meshes with HTML DOM elements on scroll using @14islands/r3f-scroll-rig."
---

# R3F Scroll Rig (`@14islands/r3f-scroll-rig`)

Use this skill when syncing Three.js / React Three Fiber 3D meshes to scrolling HTML DOM elements using **@14islands/r3f-scroll-rig** (`https://github.com/14islands/r3f-scroll-rig`).

## Installation
```bash
npm install @14islands/r3f-scroll-rig @react-three/fiber three
```

## Core Architecture
- Render a single `<GlobalCanvas />` at the root of the app so all DOM-synced WebGL scenes share **one WebGL context**.
- Wrap the scrollable page in `<SmoothScrollbar>` (which uses Lenis under the hood).
- Track any DOM element with a `ref`, then tunnel its 3D counterpart into the global canvas via `<UseCanvas>` + `<ScrollScene track={elRef}>` or `<StickyScrollScene>`.

## Compatibility Notes
- **Requires React Three Fiber** (`react-three-fiber`).
- **Overlaps with standalone `lenis`**: `<SmoothScrollbar>` bundles Lenis internally; do not instantiate a second Lenis instance on `window`.
- **Replaces `curtainsjs`** for React/R3F apps — do not use both `r3f-scroll-rig` and `curtainsjs` on the same page.
