---
name: skiper-ui
description: "Install and customize uncommon animated shadcn/ui components from Skiper UI (skiper-ui.com) using the @skiper-ui shadcn CLI registry, Tailwind CSS, and Motion."
---

# Skiper UI

Use this skill when adding uncommon animated components from **Skiper UI** (`https://skiper-ui.com`).

## Installation via shadcn CLI
Skiper UI publishes components via the `@skiper-ui` shadcn registry:

```bash
npx shadcn@latest add @skiper-ui/skiper2   # Example: Dynamic island (free)
npx shadcn@latest add @skiper-ui/skiper40  # Example component
```

Note: Some components on `skiper-ui.com` are free while others are Pro; verify availability before running the CLI.

## Stack & Dependencies
- Designed for **Next.js**, **Tailwind CSS**, **shadcn/ui**, and **Motion (`motion/react`)**.
- Ensure `"use client"` is present on interactive Motion components in Next.js App Router.
- Keep animation springs snappy and honor `useReducedMotion()`.

## Compatibility Notes
- Pairs cleanly with `shadcn-ui` and `kokonutui`.
- Watch for overlapping component filenames in `components/ui/` when installing from multiple shadcn registries (`react-bits`, `kokonutui`, `skiper-ui`, `vengeance-ui`).
