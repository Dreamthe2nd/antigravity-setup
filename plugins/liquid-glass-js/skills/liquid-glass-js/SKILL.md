---
name: liquid-glass-js
description: "Implement Apple-inspired Liquid Glass UI components with real-time WebGL refraction, chromatic dispersion, blur, and masking using dashersw/liquid-glass-js."
---

# Liquid Glass JS

Use this skill when implementing Apple-inspired Liquid Glass refraction and frosted glass effects with **Liquid Glass JS** (`https://github.com/dashersw/liquid-glass-js`).

## Key Concepts
- Uses WebGL fragment shaders to compute real-time optical refraction, edge highlights, and backdrop blur over underlying page content.
- Ideal for floating navbars, pill toolbars, cards, and interactive modal surfaces.

## Implementation Guidelines
- Check WebGL availability and provide a graceful CSS fallback (`backdrop-filter: blur(16px) saturate(180%)` + translucent border) for low-power devices or `prefers-reduced-transparency`.
- Throttle or pause shader updates when elements are off-screen (`IntersectionObserver`) to protect battery and frame rate.
- Keep text contrast WCAG AA compliant (>= 4.5:1) over dynamic refracted backgrounds by adding subtle scrims or adaptive text shadows.

## Compatibility Notes
- Spawns a WebGL context; avoid stacking alongside multiple other WebGL context managers (`curtainsjs`, `ogl`, multiple R3F canvases) on the same viewport.
