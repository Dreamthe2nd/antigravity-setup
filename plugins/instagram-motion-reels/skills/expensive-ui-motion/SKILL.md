---
name: expensive-ui-motion
description: "Apply all 19 UI animation rules that make apps feel expensive (from @samro_ai's reel): Doherty threshold, NNG timing, frequency rule, Disney principles adapted for UI, and UX psychology laws."
---

# Expensive UI Motion — The 19 UI Animation Rules

Distilled from [`@samro_ai` — 19 UI animation rules that make apps feel expensive](https://www.instagram.com/p/DgI3UF_k_-G/?hl=en). Use this skill when designing, auditing, or polishing UI micro-interactions, modals, buttons, lists, and state transitions so an app feels tactile, responsive, and high-craft.

## Timing & Ergonomics Foundation (Rules 1–3)

1. **Doherty Threshold (IBM, 1982)**: System responses must stay under **400 ms** to keep the user in a continuous flow state. Show immediate optimistic feedback (`0–100 ms`) even when network work takes longer.
2. **NNG Timing Window**: Keep UI transitions strictly between **100 ms and 500 ms**:
   - Micro-feedback (hover, press, toggle, checkbox): `100–180 ms`
   - Popovers, menus, tooltips, accordions: `180–260 ms`
   - Modals, drawers, layout shifts: `250–380 ms`
   - Full-view / page transitions: `350–500 ms`
3. **Frequency Rule (Emil Kowalski)**: If a user triggers an element **100+ times a day** (command palette, keyboard nav, tab switching, rapid checkbox clicks), **do not animate it**—or keep it near-instant (`<= 80 ms`). Reserve expressive motion for low-frequency, high-delight moments.

## Physicality & Disney's Principles for UI (Rules 4–15)

4. **Squash and Stretch**: Give tactile feedback on impact (e.g., a like/favorite icon or pill button subtly compresses `scale(0.92, 1.06)` on press and rebounds to `scale(1)`).
5. **Anticipation**: Add a brief `40–70 ms` micro-wind-up (e.g., slight scale-down or 2px pull-back) before launching a dramatic state change so the user's eye tracks the motion.
6. **Slow In / Slow Out (Easing)**: Never use `linear` for UI movement.
   - Entrances (fast start, soft landing): `cubic-bezier(0.16, 1, 0.3, 1)`
   - Exits (quick departure): `cubic-bezier(0.7, 0, 0.84, 0)`
   - On-screen repositioning: `cubic-bezier(0.45, 0, 0.55, 1)`
7. **Arcs**: Move floating elements (dragged cards, toast notifications, FAB-to-sheet morphs, flying cart badges) along subtle curved trajectories rather than robotic straight lines.
8. **Follow Through & Overlapping Action**: Let inner details (icon, caption, badge, shadow) settle `30–60 ms` *after* the parent container stops moving to convey weight and depth.
9. **Stagger**: Reveal list items, bento cards, or table rows sequentially (`30–50 ms` per item, **capped at `250–300 ms` total** so large lists never feel sluggish).
10. **Origin (`transform-origin`)**: Expand menus, popovers, tooltips, and cards directly from the trigger's coordinates (`scale(0.95) -> 1`, never from `scale(0)` at screen center).
11. **Exaggeration**: Amplify feedback selectively for critical states—such as a horizontal spring shake (`translateX(-6px, 6px, -4px, 4px, 0)`) on an invalid password or declined card.
12. **Rubber Band / Overshoot**: Allow subtle spring overshoot (damping ratio ~`0.7–0.85`) when pulling past scroll bounds, snapping drawers, or toggling switches.
13. **Interruptible Motion**: Always use physics springs or cancelable CSS/WAAPI transitions so reversing direction mid-flight smoothly redirects velocity without snapping or locking input.
14. **Secondary Action**: Pair the primary transition with a subtle supporting cue (e.g., radial glow pulse, checkmark stroke draw, or muted backdrop blur fade).
15. **Solid Drawing**: Give surfaces physical dimensionality through layered elevation shadows, subtle `1px` top-edge highlights, and scale-depth shifts when modals layer above content.

## UX Psychology Laws in Motion (Rules 16–19)

16. **Hick's Law**: Fewer visible choices accelerate decision time—use progressive disclosure animations to reveal secondary controls only when needed.
17. **Fitts's Law**: Keep primary interactive targets large, close to the pointer/thumb zone, and expand hit areas cleanly on hover/focus.
18. **Von Restorff Effect**: Make the single primary CTA visually and kinetically distinct (subtle shimmer, crisp contrast, or elevated hover lift) while keeping sibling actions restrained.
19. **Peak-End Rule**: Users judge the entire flow by its emotional peak and final state—invest in crisp, celebratory completion/success transitions and clean exits.

## Implementation Guardrails
- Animate **GPU-composited properties only** (`transform`, `opacity`, `clip-path`, `filter`).
- Always honor `@media (prefers-reduced-motion: reduce)` by replacing spatial travel/springs with fast `120 ms` opacity crossfades.
