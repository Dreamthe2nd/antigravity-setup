---
name: react-bits
description: "Install, configure, and customize animated React & Next.js components from React Bits (reactbits.dev) via the @react-bits shadcn CLI registry, including SplitText and text/background/UI effects."
---

# React Bits

Use this skill when adding animated React or Next.js components from **React Bits** (`https://reactbits.dev`, `https://github.com/DavidHDev/react-bits`).

## Installation via shadcn CLI

React Bits ships as a shadcn-compatible registry (`@react-bits`). Variants follow `<ComponentName>-<JS|TS>-<CSS|TW>`:

```bash
# Example: SplitText (JavaScript + CSS)
npx shadcn@latest add @react-bits/SplitText-JS-CSS

# TypeScript + Tailwind variant
npx shadcn@latest add @react-bits/SplitText-TS-TW
```

Ensure `components.json` is initialized (`npx shadcn@latest init`) or configure the `@react-bits` registry namespace if using an older shadcn CLI.

## Choosing the Right Variant
- Match the project's language (`JS` vs `TS`) and styling (`CSS` vs `TW` for Tailwind CSS).
- Check peer dependencies installed by the registry item (commonly `gsap`, `motion` / `framer-motion`, `three`, or `ogl`).
- In Next.js App Router, ensure animated components include `"use client"` at the top of the file.

## SplitText Usage Pattern
- Wrap headlines in `<SplitText>` and configure `delay`, `duration`, `ease`, `splitType` (`"chars"`, `"words"`, `"lines"`), and `from`/`to` transform states.
- Respect accessibility: guard decorative letter-by-letter motion with `prefers-reduced-motion` and keep semantic heading tags (`<h1>`, `<h2>`) intact for screen readers and SEO.

## Compatibility Notes
- Works alongside `shadcn-ui`, `gsap`, `lenis`, and `motion`.
- Avoid mixing multiple heavy animation engines (e.g., GSAP + Anime.js + Motion) on the same DOM element.
