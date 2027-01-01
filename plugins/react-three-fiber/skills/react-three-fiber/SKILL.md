---
name: react-three-fiber
description: "Build declarative 3D WebGL scenes in React and Next.js using React Three Fiber (@react-three/fiber), Three.js, and the Poimandres ecosystem (@react-three/drei)."
---

# React Three Fiber (R3F)

Use this skill when building 3D scenes in React or Next.js with **React Three Fiber** (`https://docs.pmnd.rs/react-three-fiber`, `https://github.com/pmndrs/react-three-fiber`).

## Installation
```bash
npm install three @react-three/fiber
npm install -D @types/three
# Optional helpers:
npm install @react-three/drei
```
Match `@react-three/fiber` major version to React (`v8` for React 18, `v9` for React 19).

## Core Architecture
- Wrap 3D content in `<Canvas dpr={[1, 2]} camera={{ position: [0, 0, 5], fov: 45 }}>`.
- **Never call React `setState` inside `useFrame`**. Mutate Three.js refs (`meshRef.current.rotation.y += delta`) directly inside `useFrame((state, delta) => ...)`.
- Reuse `THREE.Vector3`, `THREE.Color`, and geometries outside `useFrame` to avoid per-frame GC pauses.
- Use `<Suspense fallback={null}>` around `useLoader` / `useTexture` / `useGLTF` assets.
- In Next.js App Router, render `<Canvas>` inside a `"use client"` component (optionally dynamically imported with `ssr: false`).

## Ecosystem & Compatibility
- Pairs natively with `@react-three/drei`, `postprocessing` (`@react-three/postprocessing`), `r3f-scroll-rig`, `shadergradient`, and `lenis`.
- **Do not mix with `curtainsjs` or `ogl`** on the same canvas/page — each creates its own WebGL context, risking context loss (browsers cap active WebGL contexts at ~8–16).
