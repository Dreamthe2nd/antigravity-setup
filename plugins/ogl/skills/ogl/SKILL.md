---
name: ogl
description: "Build ultra-lightweight, high-performance WebGL scenes and fullscreen GLSL shaders with OGL (oframe/ogl)."
---

# OGL (Minimal WebGL Library)

Use this skill when you need a tiny, fast, low-abstraction WebGL library for fullscreen shaders or custom 3D graphics with **OGL** (`https://github.com/oframe/ogl`).

## Installation
```bash
npm install ogl
```

## Fullscreen Shader Pattern
```js
import { Renderer, Triangle, Program, Mesh } from 'ogl';

const renderer = new Renderer({ dpr: Math.min(window.devicePixelRatio, 2), alpha: true });
const gl = renderer.gl;
container.appendChild(gl.canvas);

const geometry = new Triangle(gl);
const program = new Program(gl, { vertex, fragment, uniforms: { uTime: { value: 0 } } });
const mesh = new Mesh(gl, { geometry, program });
```

## Best Practices & Compatibility
- Use `Triangle` instead of a 2-triangle quad for fullscreen post-processing or background shaders (avoids diagonal seam overdraw).
- Handle resize by updating `renderer.setSize(w, h)` and `uResolution` uniform; clean up `gl.getExtension('WEBGL_lose_context')?.loseContext()` on unmount.
- **Standalone alternative to Three.js / React Three Fiber**: OGL is NOT compatible with `pmndrs/postprocessing` (which requires Three.js) or `r3f-scroll-rig`. Use OGL's own `Post` class instead.
