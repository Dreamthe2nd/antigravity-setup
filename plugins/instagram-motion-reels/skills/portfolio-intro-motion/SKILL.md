---
name: portfolio-intro-motion
description: "Build a choreographed React developer portfolio intro animation (preloader, masked typography reveal, curtain wipe, and overlapping hero handoff) inspired by @_code_and_chill_'s Instagram reel."
---

# Portfolio Intro Motion (React Choreography Patterns)

Inspired by [`@_code_and_chill_` — Developer portfolio intro animation](https://www.instagram.com/p/Deg70vPP7q9/?hl=en). Use this skill to design and implement a high-craft React / Next.js developer portfolio intro sequence.

## 4-Stage Choreography Blueprint (1.2 s – 1.8 s Total)

### Stage 1: Minimal Signature Preloader (`0 – 550 ms`)
- Full-viewport fixed overlay (`z-50`, dark editorial `#09090B` or monochrome surface) with a single focal anchor:
  - Either a rapid tabular-nums counter (`00 -> 100`, `font-variant-numeric: tabular-nums`) or a masked single-line name/greeting reveal.
- Keep it minimal—one typographic element, zero clutter, crisp contrast.

### Stage 2: Masked Typography Reveal (`150 – 750 ms`)
- Split the headline into lines or words, each wrapped in `overflow: hidden` (`display: inline-block`).
- Animate `translateY(115%) -> 0%` with subtle `rotate(2deg -> 0deg)` and `60 ms` stagger using a high-tension curve (`cubic-bezier(0.76, 0, 0.24, 1)`).

### Stage 3: Curtain Exit Wipe (`750 – 1250 ms`)
- Exit the preloader using either:
  - **Clip-path shutter**: `clip-path: inset(0 0 0% 0)` -> `inset(0 0 100% 0)`
  - **Split panel / vertical slide**: `translateY(0%) -> translateY(-100%)` with a subtle curved bottom edge or stepped multi-column bars (`40 ms` column stagger).

### Stage 4: Overlapping Hero Handoff (`950 – 1600 ms`)
- Start the hero entrance **`200–250 ms` before** the curtain finishes leaving so there is zero dead air:
  - Hero background media/portrait gently scales down (`scale: 1.08 -> 1.0`).
  - Hero display headline reveals via masked upward slide.
  - Top navigation bar and CTA pill fade/translate down (`-12px -> 0`) last as secondary follow-through.

## Production React Guardrails
- **Play once per session**: Persist `sessionStorage.setItem('intro-seen', '1')` so back-navigation doesn't trap returning visitors.
- **No SEO / SSR penalty**: Render the hero DOM immediately on the server; layer the intro overlay on top rather than conditionally hiding the hero until JS hydrates.
- **Scroll lock cleanup**: Disable scroll while the overlay is active and always restore `overflow` in `onAnimationComplete` and `useEffect` cleanup.
- **Reduced motion**: If `prefers-reduced-motion: reduce`, bypass the overlay entirely and show the hero immediately.
