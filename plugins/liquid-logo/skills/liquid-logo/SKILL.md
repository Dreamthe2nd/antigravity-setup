---
name: liquid-logo
description: "Create animated liquid-metal / chrome logo shaders in the browser inspired by collidingScopes/liquid-logo."
---

# Liquid Logo

Use this skill when building animated liquid-metal / chrome logo effects based on **Liquid Logo** (`https://github.com/collidingScopes/liquid-logo`, `https://collidingscopes.github.io/liquid-logo/`).

## How It Works
- Rasterizes a clean high-contrast monochrome SVG or PNG logo into an edge/distance-field mask texture.
- Feeds the mask into a WebGL fragment shader that simulates metallic specular reflection, chromatic aberration, fluid surface ripples, and bevel depth.

## Implementation Guidelines
- Start from a bold, simple SVG silhouette (avoid hairline strokes under 2px).
- Expose shader uniforms for `patternScale`, `refraction`, `edge`, `patternBlur`, `liquid`, and `speed` so the effect can be tuned to brand identity.
- Always render an accessible `<img>` or `<svg role="img" aria-label="...">` fallback when WebGL is unavailable or `prefers-reduced-motion: reduce` is active.
