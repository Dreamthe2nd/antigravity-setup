---
name: curtainsjs
description: "Turn HTML DOM images and videos into interactive WebGL textured planes with custom GLSL shaders using curtains.js (martinlaxenaire/curtainsjs)."
---

# curtains.js

Use this skill when mapping HTML DOM elements (`<img>`, `<video>`, `<canvas>`) onto interactive WebGL planes in vanilla JS or lightweight frameworks using **curtains.js** (`https://www.curtainsjs.com/`, `https://github.com/martinlaxenaire/curtainsjs`).

## Installation
```bash
npm install curtainsjs
```

## Core Pattern
```js
import { Curtains, Plane } from 'curtainsjs';

const curtains = new Curtains({ container: 'canvas', watchScroll: false });
const plane = new Plane(curtains, document.querySelector('.plane'), {
  vertexShader,
  fragmentShader,
  uniforms: { time: { name: 'uTime', type: '1f', value: 0 } },
});
plane.onRender(() => { plane.uniforms.time.value++; });
```

## Best Practices & Compatibility
- When pairing with **Lenis**, set `watchScroll: false` on `Curtains` and call `curtains.updateScrollValues(0, lenis.scroll)` inside Lenis's scroll callback.
- Always call `curtains.dispose()` on route/component unmount (especially when used with `barbajs`).
- **Incompatible / redundant with `react-three-fiber` + `r3f-scroll-rig` or `ogl`** on the same page — choose one WebGL DOM-plane engine.
