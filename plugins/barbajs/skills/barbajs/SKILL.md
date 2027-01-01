---
name: barbajs
description: "Implement fluid PJAX page transitions for multi-page HTML/static websites using Barba.js (barbajs/barba) with GSAP or Anime.js hooks."
---

# Barba.js

Use this skill when adding smooth PJAX page transitions to multi-page websites (MPA, Astro without View Transitions, Eleventy, WordPress, plain HTML) with **Barba.js** (`https://barba.js.org/`, `https://github.com/barbajs/barba`).

## Installation
```bash
npm install @barba/core
```

## Required Markup
```html
<body data-barba="wrapper">
  <header><!-- persistent nav --></header>
  <main data-barba="container" data-barba-namespace="home">
    <!-- swapped page content -->
  </main>
</body>
```

## Lifecycle & Cleanup
- Use `barba.init({ transitions: [{ leave(data) {}, enter(data) {} }] })` returning a Promise (or GSAP timeline).
- Destroy and re-initialize page-scoped listeners (`ScrollTrigger.getAll().forEach(t => t.kill())`, `lenis.resize()`, `curtains.dispose()`) in `beforeLeave` / `afterEnter` hooks to prevent memory leaks.

## Compatibility Notes
- **Incompatible with SPA client-side routers** such as **Next.js App Router / Pages Router**, React Router, or Vue Router — Barba.js intercepts `<a href>` clicks and swaps raw HTML DOM containers, which conflicts with React's virtual DOM and hydration.
