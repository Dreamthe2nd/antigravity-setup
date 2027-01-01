---
name: motionsites-ai
description: "Apply structured AI web-design prompt patterns from the MotionSites.ai Prompt Library (xiiiabu/motionsites.ai) to generate motion-rich landing pages, heroes, and SaaS interfaces."
---

# MotionSites.ai Prompt Library

Use this skill when designing or generating animated landing pages, hero sections, and SaaS interfaces inspired by **MotionSites.ai** (`https://github.com/xiiiabu/motionsites.ai`).

## Prompt & Architecture Structure
When translating a MotionSites.ai-style brief into code:
1. **Visual Direction**: Define palette (background, surface, accent, muted ink), display/body font pairing, and lighting/atmosphere (dark editorial, glassmorphic, brutalist, or high-contrast minimal).
2. **Hero Choreography**: Sequence above-the-fold elements (badge -> display headline split/blur reveal -> subcopy -> primary CTA -> interactive media/3D canvas) within 800ms total.
3. **Section Rhythm**: Alternate dense interactive showcases (bento grids, live product UI mockups, scroll-pinned demos) with breathable typographic proof sections.
4. **Tech Stack Defaults**: React / Next.js + Tailwind CSS + Motion (or GSAP) + optional WebGL accent, always respecting `prefers-reduced-motion`.
