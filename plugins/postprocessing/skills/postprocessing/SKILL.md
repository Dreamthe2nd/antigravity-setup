---
name: postprocessing
description: "Add high-performance bloom, chromatic aberration, DOF, vignette, and custom shader passes to Three.js and React Three Fiber using pmndrs/postprocessing and @react-three/postprocessing."
---

# Postprocessing (`pmndrs/postprocessing`)

Use this skill when adding GPU-efficient post-processing effects to **Three.js** or **React Three Fiber** (`https://github.com/pmndrs/postprocessing`).

## Installation
```bash
# Vanilla Three.js
npm install postprocessing three

# React Three Fiber
npm install @react-three/postprocessing postprocessing
```

## Key Performance Rules
- Unlike Three.js's built-in `EffectComposer` (which runs one fullscreen pass per effect), `pmndrs/postprocessing` **merges multiple `Effect`s into a single `EffectPass`**, dramatically reducing GPU bandwidth.
- Always configure renderer with `powerPreference: 'high-performance', antialias: false, stencil: false, depth: false` and let `EffectComposer multisampling={4}` (WebGL2) handle antialiasing.
- For selective Bloom, set `luminanceThreshold={1.0}`, `mipmapBlur`, and push emissive materials above `1.0` with `toneMapped={false}`.

## Compatibility Notes
- **Requires Three.js** (works with vanilla Three.js or `react-three-fiber`).
- **Incompatible with `ogl` and `curtainsjs`** (neither uses Three.js's renderer/scene graph).
- Do not mix `three/examples/jsm/postprocessing/EffectComposer` with `pmndrs/postprocessing` in the same pipeline.
