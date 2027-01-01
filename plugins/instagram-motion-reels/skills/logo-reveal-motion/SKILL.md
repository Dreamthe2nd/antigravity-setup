---
name: logo-reveal-motion
description: "Translate motion-design logo reveal techniques (inspired by @francois_dvr's After Effects reel) into web-native SVG, CSS, GSAP, or Motion animations: stroke draw-on, geometric mask wipes, shape-to-mark morphs, and optical lockups."
---

# Logo Reveal Motion (Web Motion-Design Patterns)

Inspired by [`@francois_dvr` — Logo reveal animations](https://www.instagram.com/p/DgDL18pvzlF/?hl=en). Translates classic After Effects motion-design logo reveal craft into crisp, lightweight **web-native SVG + GSAP / Motion / CSS** implementations.

## Core Logo Reveal Design Patterns

### 1. Geometric Mask / Track-Matte Wipe
- Wrap each glyph or mark segment inside an SVG `<clipPath>` or `overflow: hidden` mask.
- Slide shapes out from an invisible baseline or diagonal edge (`translateY(110%) -> 0%`) with an aggressive ease-out (`cubic-bezier(0.76, 0, 0.24, 1)`).
- Overlap adjacent strokes by `40–70 ms` so the mark assembles in one fluid breath rather than piece-by-piece.

### 2. Precision Stroke Draw-On (Trim Paths Equivalent)
- Recreate After Effects **Trim Paths** on SVG `<path>` elements using `pathLength="1"` and animating `stroke-dashoffset: 1 -> 0` (or GSAP `DrawSVGPlugin`).
- Pair thin leading guide strokes (`opacity: 0.35`, fast duration) with the solid brand stroke (`300–550 ms`) and fill fade-in during the final `25%` of the draw.

### 3. Primitive-to-Mark Morph & Scale Lockup
- Start from a single geometric seed (dot, circle, or vertical bar) at the optical center.
- Expand/split the seed into the emblem, then push the wordmark out horizontally from behind the emblem (`clip-path: inset(0 100% 0 0)` -> `inset(0 0% 0 0)`).
- Add a micro-overshoot (`scale: 0.94 -> 1.02 -> 1.0`) on the emblem settle for physical weight.

### 4. Kinetic Kerning & Optical Settle
- Animate `letter-spacing` subtly (`0.18em -> 0.02em`) or individual glyph `translateX` offsets into the final optical lockup (prefer per-glyph `transform` over `letter-spacing` to avoid subpixel layout jitter).

## Timing & Polish Standards
- **Total duration**: `0.8 s – 1.4 s` for splash/preloader reveals; `0.35 s – 0.6 s` for navbar hover replays.
- **Framing & Contrast**: Center on a clean high-contrast solid canvas (matte charcoal `#0A0A0A` or pure off-white `#FAFAFA`) with generous negative space (`>= 35%` viewport breathing room).
- **Accessibility**: Keep `<svg role="img" aria-label="Brand Name">` semantic, and jump straight to the final locked-up state under `prefers-reduced-motion: reduce`.
