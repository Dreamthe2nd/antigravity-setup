---
name: animejs
description: "Build lightweight web animations, timelines, staggers, spring physics, and SVG morph/line-draw effects with Anime.js (juliangarnier/anime)."
---

# Anime.js

Use this skill when building animations with **Anime.js** (`https://animejs.com`, `https://github.com/juliangarnier/anime`).

## Installation
```bash
npm install animejs
```

## Core Patterns (v4 ESM)
```js
import { animate, createTimeline, stagger, svg } from 'animejs';

animate('.card', {
  translateY: [24, 0],
  opacity: [0, 1],
  delay: stagger(60),
  duration: 600,
  ease: 'outExpo',
});
```

## Timelines & SVG
- Use `createTimeline({ defaults: { duration: 500, ease: 'outQuad' } })` to orchestrate multi-step sequences.
- Use `svg.createDrawable('path')` for stroke dashoffset line-drawing animations.
- Clean up animations in React `useEffect` via `createScope()` and `scope.revert()` to prevent leaks in Strict Mode.

## Best Practices & Compatibility
- Animate GPU-composited properties (`transform`, `opacity`, `clip-path`) instead of layout properties (`top`, `left`, `width`, `height`).
- **Avoid pairing Anime.js with GSAP** on the same project unless strictly scoped to separate modules; pick one primary tween/timeline engine.
