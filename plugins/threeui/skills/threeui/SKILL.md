---
name: threeui
description: "Use and adapt interactive 3D/WebGL UI components from the open-source ThreeUI Community catalog (MengTo/threeui, threeui.com)."
---

# ThreeUI (Community)

Use this skill when working with components from **ThreeUI Community** (`https://threeui.com`, `https://github.com/MengTo/threeui`).

## Scope
- Covers the open-source, login-free **ThreeUI Community** catalog (Pro and Beta components are excluded from the public repo).
- Components provide interactive Three.js / WebGL visuals with configurable controls, theme variants, and responsive sizing.

## Best Practices
- Mount Three.js renderers cleanly and dispose of geometries, materials, textures, and `WebGLRenderer` on unmount.
- Clamp `renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2))` to avoid GPU overload on high-DPI displays.
- Pause `requestAnimationFrame` loops when the component is scrolled out of view.
