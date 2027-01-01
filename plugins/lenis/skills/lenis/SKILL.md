---
name: lenis
description: "Implement accessible, native-scrollbar smooth scrolling and sync it with GSAP ScrollTrigger, React, or WebGL using Lenis (darkroomengineering/lenis)."
---

# Lenis Smooth Scroll

Use this skill when adding smooth scrolling with **Lenis** (`https://lenis.dev`, `https://github.com/darkroomengineering/lenis`).

## Installation
```bash
npm install lenis
```

## Vanilla / GSAP ScrollTrigger Sync
```js
import Lenis from 'lenis';
import gsap from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';

gsap.registerPlugin(ScrollTrigger);
const lenis = new Lenis();

lenis.on('scroll', ScrollTrigger.update);
gsap.ticker.add((time) => lenis.raf(time * 1000));
gsap.ticker.lagSmoothing(0);
```

## React / Next.js
Use `import { ReactLenis } from 'lenis/react'` and wrap your layout with `<ReactLenis root>`.
Add `data-lenis-prevent` on scrollable modals, code blocks, or nested overflow containers.

## Compatibility Notes
- **Do not combine with GSAP `ScrollSmoother`** — both take over scroll interpolation and will fight each other.
- **Do not instantiate a second Lenis** when using `@14islands/r3f-scroll-rig`'s `<SmoothScrollbar>` (which already wraps Lenis internally).
