# Antigravity & AI Agent Setup — 1,043 Skills, 132 Plugins & 45 MCP Servers

A complete, sanitized, portable archive and reference catalog of my entire multi-agent ecosystem across **Antigravity**, **Android Studio**, **Cursor**, **OpenInterpreter / Codex**, and **VS Code**.

- **1,043 `SKILL.md` skills** — every single skill documented below with direct links and descriptions
- **132 plugins** (42 Antigravity community/custom + 28 Antigravity official/partner Marketplace + 62 OpenInterpreter/Codex plugins)
- **45 MCP server integrations** across global configs, Antigravity Marketplace, OpenInterpreter/Codex, and VS Code Agent Host
- **2 custom scheduled automations**, **1 custom UI theme**, **1 CLI status-line mascot**, and **sanitized config templates**

> **Privacy & Security:** All API keys, Google Workspace `auth.json` OAuth secrets, OAuth tokens, local usernames, absolute paths, hostnames, personal emails, machine UUIDs, compiled binaries, and personal vault caches have been stripped or replaced with placeholders (`*.example.json`).

---

## Table of Contents

1. [Inventory at a Glance](#inventory-at-a-glance)
2. [MCP Servers — Complete Directory (45)](#mcp-servers--complete-directory-45)
3. [Custom Themes, Hooks & Scheduled Automations](#custom-themes-hooks--scheduled-automations)
4. [Standalone Global & Awwwards Skills (`skills/` — 15)](#standalone-global--awwwards-skills-skills--15)
5. [Antigravity Community & Custom Plugins (`plugins/` — 42 plugins, 114 skills)](#antigravity-community--custom-plugins-plugins--42-plugins-114-skills)
6. [Antigravity Official & Partner Marketplace Plugins (`marketplace-plugins/` — 28 plugins, 294 skills)](#antigravity-official--partner-marketplace-plugins-marketplace-plugins--28-plugins-294-skills)
7. [Antigravity Built-in Skills (`builtin/` — 21 skills)](#antigravity-built-in-skills-builtin--21-skills)
8. [Android Studio Skills (`android-studio/skills/` — 44 skills)](#android-studio-skills-android-studioskills--44-skills)
9. [Cursor Skills (`cursor/skills/` — 13 skills)](#cursor-skills-cursorskills--13-skills)
10. [OpenInterpreter / Codex Skills & Plugins (`openinterpreter/` — 542 skills across 7 system skills + 62 plugins)](#openinterpreter--codex-skills--plugins-openinterpreter--542-skills-across-7-system-skills--62-plugins)
11. [Quick Restore & Setup](#quick-restore--setup)

---

## Inventory at a Glance

| Directory | Ecosystem / Contents | Skills | Files |
| --- | --- | ---: | ---: |
| [`skills/`](skills/) | Standalone skills (Awwwards suite, motion craft, web guidelines, `anatomy`, `find-skills`, `atom-skin-creator`) | 15 | 287 |
| [`plugins/`](plugins/) | 42 Antigravity community & custom plugins (GSAP, R3F, WebGL shaders, Design MD, Hallmark, Taste, Stitch, Jakub's Skills, Archify, Diagram Design, Frontend Slides, Scroll World, Cloner, Superpowers, Obsidian, etc.) | 114 | 4,272 |
| [`marketplace-plugins/`](marketplace-plugins/) | 28 official & partner Antigravity Marketplace plugins (Workspace, Firebase, Science, Robotics, Design, Hosting) | 294 | 1,888 |
| [`builtin/`](builtin/) | Antigravity built-in skills & `swarm` plugin | 21 | 56 |
| [`android-studio/skills/`](android-studio/skills/) | Android Studio skills (Jetpack Compose, Firebase, ML Kit GenAI, CameraX, Wear OS, Security, Navigation 3) | 44 | 493 |
| [`cursor/skills/`](cursor/skills/) | Cursor agent skills (`create-skill`, `create-hook`, `create-rule`, `split-to-prs`, `statusline`, etc.) | 13 | 24 |
| [`openinterpreter/`](openinterpreter/) | 7 Codex/OpenInterpreter system skills + 62 plugins (with 31 `.mcp.json` configs) | 542 | 5,439 |
| [`mcp/`](mcp/) | Sanitized global MCP template + aggregated MCP server indexes | — | 4 |
| [`config/`](config/) | Sanitized Antigravity desktop, CLI, Atom mascot, VS Code Agent Host configs & manifests | — | 7 |
| [`automations/`](automations/) | Generalized scheduled sidecars & local vault TF-IDF/vision linker | — | 3 |
| [`scripts/`](scripts/) | Windows PowerShell restore script ([`install.ps1`](scripts/install.ps1)) | — | 1 |
| **Total** | | **1,043** | **12,476** |

---

## MCP Servers — Complete Directory (45)

### Global Antigravity MCPs ([`mcp/mcp_config.example.json`](mcp/mcp_config.example.json))

| Server | Transport | Endpoint / Command | Purpose & Setup |
| --- | --- | --- | --- |
| **Stitch** | Remote HTTP | `https://stitch.googleapis.com/mcp` | Google Stitch UI design generation & design-system management. Set `X-Goog-Api-Key` to your API key. |
| **Awwwards** | Stdio (`npx`) | `npx -y awwwards-mcp` | Live site capture, motion DNA extraction, design token export, WebGL/3D pose capture, and build verification against Awwwards winners. |

### Antigravity Marketplace Plugin MCPs ([`mcp/marketplace-mcps.json`](mcp/marketplace-mcps.json) — 11 plugins)

| Server / Plugin | Transport | Endpoint / Sidecar | Purpose |
| --- | --- | --- | --- |
| **Canva** | Remote HTTP | `https://mcp.canva.com/mcp` | Create, edit, autofill, resize, comment on, and export Canva designs and brand templates. |
| **Figma** | Remote HTTP | `https://mcp.figma.com/mcp` | Design-to-code context, Code Connect, variables, screenshots, shaders, FigJam, Slides, and Weave AI workflows. |
| **Gemini API Docs** | Remote HTTP | `https://gemini-api-docs-mcp.dev` | Live Gemini API documentation search and retrieval. |
| **Granola** | Remote HTTP | `https://mcp.granola.ai/mcp` | Search and read Granola meeting summaries, transcripts, folders, and private notes. |
| **Mobbin** | Remote HTTP | `https://api.mobbin.com/mcp` | Search 600,000+ real mobile & web app screens, user flows, and UI sections. |
| **Netlify** | Remote HTTP | `https://mcp.netlify.com/mcp` | Manage Netlify sites, deploys, projects, observability, extensions, and remote agent runs. |
| **Scientific Literature** | Local Sidecar | `citations_viewer_mcp`, `dataset_viewer` | Interactive citation-audit viewer and curated scientific dataset table viewer. |
| **Spacefast** | Remote HTTP | `https://mcp.spacefast.com` | Publish and manage Spacefast web spaces, custom domains, and team design systems. |
| **Structural Biology** | Local Sidecar | `structure_viewer` | Interactive 3D biomolecular structure viewer with region highlights, annotations, and overlays. |
| **VirusTotal** | Remote HTTP | `https://ai.virustotal.com/mcp` | Threat-intelligence reports for file hashes, URLs, domains, and IP addresses. |
| **Wispr Flow** | Remote HTTP | `https://api.wisprflow.ai/connect/mcp` | Read-only search across Wispr Flow meeting notes, scratchpad notes, and calendar events. |

### OpenInterpreter / Codex Plugin MCPs ([`mcp/openinterpreter-mcps.json`](mcp/openinterpreter-mcps.json) — 31 plugins)

<details>
<summary><strong>Click to expand all 31 OpenInterpreter / Codex MCP server endpoints</strong></summary>

| Plugin | Server Name(s) | Transport / Endpoint |
| --- | --- | --- |
| [`airtable`](openinterpreter/plugins/airtable/.mcp.json) | `airtable` | `https://mcp.airtable.com/mcp` |
| [`atlassian-rovo`](openinterpreter/plugins/atlassian-rovo/.mcp.json) | `atlassian-rovo` | `https://mcp.atlassian.com/v1/mcp/authv2` |
| [`build-ios-apps`](openinterpreter/plugins/build-ios-apps/.mcp.json) | `xcodebuildmcp` | stdio (`npx -y xcodebuildmcp@latest mcp`) |
| [`canva`](openinterpreter/plugins/canva/.mcp.json) | `canva` | `https://mcp.canva.com/mcp` |
| [`clickup`](openinterpreter/plugins/clickup/.mcp.json) | `clickup` | `https://mcp.clickup.com/mcp` |
| [`cloudflare`](openinterpreter/plugins/cloudflare/.mcp.json) | `cloudflare-api` | `https://mcp.cloudflare.com/mcp` |
| [`codex-security`](openinterpreter/plugins/codex-security/.mcp.json) | `codex-security` | stdio (`./scripts/launch_codex_security_mcp --stdio`) |
| [`consensus`](openinterpreter/plugins/consensus/.mcp.json) | `consensus` | `https://mcp.consensus.app/mcp` |
| [`creative-production`](openinterpreter/plugins/creative-production/.mcp.json) | `creative_production_mcp` | stdio (`node ./mcp/server.bundle.mjs`) |
| [`data-analytics`](openinterpreter/plugins/data-analytics/.mcp.json) | `dataAnalyticsWidgets` | stdio (`node ./mcp/server.cjs --stdio`) |
| [`datadog`](openinterpreter/plugins/datadog/.mcp.json) | `datadog` | `https://mcp.datadoghq.com/v1/mcp` |
| [`dropbox`](openinterpreter/plugins/dropbox/.mcp.json) | `dropbox` | `https://mcp.dropbox.com/mcp` |
| [`figma`](openinterpreter/plugins/figma/.mcp.json) | `figma` | `https://mcp.figma.com/mcp` |
| [`github`](openinterpreter/plugins/github/.mcp.json) | `github` | `https://api.githubcopilot.com/mcp/` |
| [`gmail`](openinterpreter/plugins/gmail/.mcp.json) | `gmail` | `https://gmailmcp.googleapis.com/mcp/v1` |
| [`google-calendar`](openinterpreter/plugins/google-calendar/.mcp.json) | `google-calendar` | `https://calendarmcp.googleapis.com/mcp/v1` |
| [`google-drive`](openinterpreter/plugins/google-drive/.mcp.json) | `google-drive` | `https://drivemcp.googleapis.com/mcp/v1` |
| [`granola`](openinterpreter/plugins/granola/.mcp.json) | `granola` | `https://mcp.granola.ai/mcp` |
| [`higgsfield`](openinterpreter/plugins/higgsfield/.mcp.json) | `higgsfield` | `https://mcp.higgsfield.ai/mcp` |
| [`linear`](openinterpreter/plugins/linear/.mcp.json) | `linear` | `https://mcp.linear.app/mcp` |
| [`monday-com`](openinterpreter/plugins/monday-com/.mcp.json) | `monday-com` | `https://mcp.monday.com/mcp` |
| [`notion`](openinterpreter/plugins/notion/.mcp.json) | `notion` | `https://mcp.notion.com/mcp` |
| [`openai-developers`](openinterpreter/plugins/openai-developers/.mcp.json) | `openai-api-key-local-confirmation` | stdio (`node ./mcp/server.mjs`) |
| [`posthog`](openinterpreter/plugins/posthog/.mcp.json) | `posthog` | `https://mcp.posthog.com/mcp` |
| [`sentry`](openinterpreter/plugins/sentry/.mcp.json) | `sentry` | `https://mcp.sentry.dev/mcp` |
| [`shopify`](openinterpreter/plugins/shopify/.mcp.json) | `shopify` | `https://setup.shopify.com/mcp` |
| [`slack`](openinterpreter/plugins/slack/.mcp.json) | `slack` | `https://mcp.slack.com/mcp` |
| [`stripe`](openinterpreter/plugins/stripe/.mcp.json) | `stripe` | `https://mcp.stripe.com` |
| [`supabase`](openinterpreter/plugins/supabase/.mcp.json) | `supabase` | `https://mcp.supabase.com/mcp` |
| [`vercel`](openinterpreter/plugins/vercel/.mcp.json) | `vercel` | `https://mcp.vercel.com` |
| [`zoom`](openinterpreter/plugins/zoom/.mcp.json) | `zoom` | `https://mcp.zoom.us/mcp/meeting/streamable` |

</details>

### VS Code Agent Host MCP ([`mcp/vscode-agent-host-mcp.json`](mcp/vscode-agent-host-mcp.json))
- **Computer Use** (`computer-use` stdio MCP reference; compiled binary omitted).

---

## Custom Themes, Hooks & Scheduled Automations

| Item | Location | Description |
| --- | --- | --- |
| **Golden Horizon Theme** (`atelier-observatory`) | [`plugins/atelier-observatory/`](plugins/atelier-observatory/) | Custom dark UI theme built around warm golden-hour umber (`#110e0d`), amber gold (`#f0b94b`), misty cyan (`#66d9e8`), and a subtle sunset wallpaper overlay. |
| **Atom CLI Mascot** (`atom`) | [`plugins/atom/`](plugins/atom/) & [`config/atom-prefs.example.json`](config/atom-prefs.example.json) | Pixel mascot for the Antigravity CLI status line powered by plugin lifecycle hooks (`SessionStart`, `PreInvocation`, `PreToolUse`, `PostToolUse`, `Stop`). |
| **Summarize & Document** | [`automations/summarize-and-document/`](automations/summarize-and-document/sidecar.example.json) | Weekly scheduled sidecar that audits unlinked Antigravity conversations, builds project/conversation hubs, and saves structured documentation into an Obsidian vault. |
| **Weekly Vault Sync & Conceptual Linker** | [`automations/weekly-vault-sync/`](automations/weekly-vault-sync/vault_universal_linker.py) | Weekly dual-vault sync + local multimodal indexer (`pymupdf` for PDFs, `zipfile` XML for `.pptx`/`.docx`/`.xlsx`, Ollama `moondream` vision model with 30-day cache for images, TF-IDF similarity linking, and ultra-compact `vault_digest.txt` export). |

---

## Standalone Global & Awwwards Skills (`skills/` — 15)

| Skill | Description |
| --- | --- |
| [`anatomy`](skills/anatomy/SKILL.md) | Build crafted, highly detailed, interactive isometric SVG figures that explain a technical idea as a real physical object (a test rig, a dial gauge, a cabinet of drawers, a plotter, a lock), with many small precise solid parts, four-tone... |
| [`atom-skin-creator`](skills/atom-skin-creator/SKILL.md) | Interactive end-to-end workflow to design, animate, preview, validate, and prepare a custom Atom mascot skin for contribution. Use when the user gives a skin idea or asks to design or update Atom animations across states. |
| [`awwwards-atlas`](skills/awwwards-atlas/SKILL.md) | Use when working with the experimental Atlas section/component evidence layer in awwwards-mcp 1.19+ - enabling AWWWARDS_MCP_ATLAS, importing or capturing Atlas evidence, searching sections/components, reading regions or status, exporting local... |
| [`awwwards-design-md`](skills/awwwards-design-md/SKILL.md) | Create an evidence-backed DESIGN.md for any public website URL. Use when asked to extract a site's design system, colors, typography, spacing, radii, shadows, components, or to generate a design.md compatible with Google's design.md format. |
| [`awwwards-doctor`](skills/awwwards-doctor/SKILL.md) | Use when awwwards-mcp scraping or tools stop working — BlockedError, "layout may have changed" parser errors, empty results, failed captures, stale searches — or when the user reports the MCP behaving oddly. |
| [`awwwards-inspiration`](skills/awwwards-inspiration/SKILL.md) | Use when building a site that needs design references (e.g. "make it feel premium", "dark 3D portfolio vibes"), when the user asks for standalone inspiration research ("show me award-winning e-commerce sites", "what's trending in brutalism")... |
| [`awwwards-motion-study`](skills/awwwards-motion-study/SKILL.md) | Use when building a site whose reference has animation — before writing any motion code, and again when verifying a build. |
| [`awwwards-section-loop`](skills/awwwards-section-loop/SKILL.md) | Use when recreating or rebuilding a multi-section page from a reference site — build section by section instead of all at once. |
| [`awwwards-setup`](skills/awwwards-setup/SKILL.md) | Use when the awwwards MCP server or its skills are invoked for the first time in a session or on a new machine — when no awwwards preferences exist yet, or the user asks to set up, configure, or change awwwards-mcp settings (result density... |
| [`build-awwwards-quality-sites`](skills/build-awwwards-quality-sites/SKILL.md) | Art-direct and implement distinctive, motion-rich marketing, editorial, portfolio, and landing websites with original reference-inspired imagery, standout heroes, GSAP choreography, one smooth-scroll engine, optional Three.js shaders, honest... |
| [`find-skills`](skills/find-skills/SKILL.md) | Helps users discover and install agent skills. Use when the user asks to find or install a skill, or asks whether one exists for a task. Skip ordinary how-to questions that need no new capability. |
| [`motion-authoring`](skills/motion-authoring/SKILL.md) | Use when a converted project (build_project --authored) needs its motion authored — turning motion.manifest.json + inert skeletons into real per-section/page motion with parity proof. |
| [`recreate`](skills/recreate/SKILL.md) | Recreate a website from a link — evidence-driven reconstruction with the awwwards MCP. Use when the user says "recreate this site", "clone this page", "rebuild <url>", or gives a URL and asks to build it. |
| [`vercel-react-best-practices`](skills/vercel-react-best-practices/SKILL.md) | React and Next.js performance optimization guidelines from Vercel Engineering. This skill should be used when writing, reviewing, or refactoring React/Next.js code to ensure optimal performance patterns. |
| [`web-design-guidelines`](skills/web-design-guidelines/SKILL.md) | Review UI code for Web Interface Guidelines compliance. Use when asked to "review my UI", "check accessibility", "audit design", "review UX", or "check my site against best practices". |

---

## Antigravity Community & Custom Plugins (`plugins/` — 42 plugins, 114 skills)

All 42 community/custom plugins are included in full under [`plugins/`](plugins/).

| Plugin | Skills | Summary |
| --- | ---: | --- |
| [`ai-website-cloner`](plugins/ai-website-cloner/) | 1 | Recreates a live website layout, styling, and animations from a URL into clean code (JCodesMore/ai-website-cloner-template). |
| [`animejs`](plugins/animejs/) | 1 | Lightweight JavaScript animation engine for CSS properties, SVG paths, DOM attributes, and JavaScript objects. |
| [`archify`](plugins/archify/) | 2 | Turns complex ideas, PRs, and entire codebases into interactive visual architecture diagrams (tt-a1i/archify). |
| [`atelier-observatory`](plugins/atelier-observatory/) | 0 | Warm golden-hour umber, amber gold, and misty cyan dark theme built from your golden horizon image. |
| [`atom`](plugins/atom/) | 0 | A pixel mascot for Antigravity CLI's status line (powered by plugin lifecycle hooks) that reacts to your agent's work, moods, and per-model quota limits. |
| [`awesome-design-md`](plugins/awesome-design-md/) | 1 | Collection of 134 curated DESIGN.md design systems inspired by top brands (Apple, Stripe, Linear, Anthropic, Airbnb, Vercel, etc.) from VoltAgent/awesome-design-md. |
| [`barbajs`](plugins/barbajs/) | 1 | Create fluid, smooth PJAX page transitions between multi-page website routes without full browser reloads. |
| [`cloudflare-security-audit`](plugins/cloudflare-security-audit/) | 1 | Multi-phase security audit skill by Cloudflare with independently verified, machine-readable vulnerability findings. |
| [`curtainsjs`](plugins/curtainsjs/) | 1 | Lightweight vanilla WebGL library that turns HTML DOM elements (images, videos, canvases) into interactive textured WebGL planes. |
| [`diagram-design`](plugins/diagram-design/) | 1 | Creates publication-grade diagrams, charts, and flowcharts across 54 visual formats (cathrynlavery/diagram-design). |
| [`frontend-slides`](plugins/frontend-slides/) | 1 | Turns ideas into visually crafted HTML presentations with smooth animations and style presets (zarazhangrui/frontend-slides). |
| [`gsap`](plugins/gsap/) | 8 | Official GreenSock Animation Platform (GSAP) skills covering core tweens, timelines, ScrollTrigger, React (useGSAP), frameworks, plugins, utils, and performance. |
| [`hallmark`](plugins/hallmark/) | 1 | Anti-AI-slop design skill for crafting distinctive, editorial-quality web interfaces with intentional typography and layout. |
| [`impeccable`](plugins/impeccable/) | 1 | The design vocabulary for your coding agent: steer with polish and bolder, review with critique and audit, and catch AI slop before it ships. |
| [`instagram-motion-reels`](plugins/instagram-motion-reels/) | 3 | Actionable UI animation rules, web logo-reveal choreography, and React developer portfolio intro patterns distilled from curated Instagram motion design reels. |
| [`jakubkrehel-skills`](plugins/jakubkrehel-skills/) | 17 | 17 UI craft & interface engineering skills covering spacing, shadows, typography, colors, motion, accessibility, layout, state machines, and interface audits (jakubkrehel/skills). |
| [`kokonutui`](plugins/kokonutui/) | 1 | 100+ open-source React components for AI chat and agents built with Tailwind CSS, Motion, and shadcn/ui. |
| [`lenis`](plugins/lenis/) | 1 | Smooth scrolling library by Darkroom Engineering that preserves native scrollbars, accessibility, and syncs cleanly with GSAP ScrollTrigger and WebGL. |
| [`liquid-glass-js`](plugins/liquid-glass-js/) | 1 | Apple-inspired WebGL Liquid Glass UI effects library with real-time refraction, blur, and masking. |
| [`liquid-logo`](plugins/liquid-logo/) | 1 | Real-time browser WebGL shader tool and component pattern for creating animated liquid-metal logos from SVGs or images. |
| [`motionsites-ai`](plugins/motionsites-ai/) | 1 | Curated prompt patterns from the MotionSites.ai Prompt Library for generating high-craft animated landing pages, hero sections, and SaaS interfaces. |
| [`nateherk-design`](plugins/nateherk-design/) | 1 | Design and build skills from Nate Herk. Ships scroll-craft: premium scroll-driven interactive landing pages, built on a full design floor (typography, spacing, colour, depth, motion, accessibility)... |
| [`obsidian`](plugins/obsidian/) | 7 | Work with local Obsidian vaults using the Obsidian CLI and skills for Markdown, Bases, Canvas, Sync and Publish, web extraction, and templates. |
| [`ogl`](plugins/ogl/) | 1 | Minimal, low-abstraction WebGL library for high-performance custom shaders and lightweight 3D graphics. |
| [`ponytail`](plugins/ponytail/) | 6 | Makes your AI agent think like the laziest senior dev in the room: cut unnecessary abstractions, audit code debt, and ship simpler code. |
| [`postprocessing`](plugins/postprocessing/) | 1 | High-performance Three.js post-processing library with automatic effect merging (Bloom, Depth of Field, Chromatic Aberration, Tone Mapping). |
| [`r3f-scroll-rig`](plugins/r3f-scroll-rig/) | 1 | React Three Fiber scroll-rig for syncing 3D WebGL meshes with HTML DOM elements and smooth scrolling. |
| [`react-bits`](plugins/react-bits/) | 1 | Animated, interactive React & Next.js components installed via the @react-bits shadcn registry (SplitText, text animations, backgrounds, and micro-interactions). |
| [`react-three-fiber`](plugins/react-three-fiber/) | 1 | React renderer for Three.js for building declarative, interactive 3D WebGL/WebGPU scenes in React and Next.js. |
| [`reanimate`](plugins/reanimate/) | 1 | Reverse-engineer any reference UI animation frame by frame and verify that the recreated motion matches. |
| [`scroll-world`](plugins/scroll-world/) | 1 | Turns ordinary landing pages into cinematic 3D scroll-driven worlds (oso95/scroll-world). |
| [`shadcn-ui`](plugins/shadcn-ui/) | 2 | Official shadcn/ui skills for managing composable, accessible React components, registries, and migrating Radix primitives to Base UI. |
| [`shadergradient`](plugins/shadergradient/) | 1 | Create animated, interactive 3D WebGL shader gradients in React, Next.js, Framer, and Figma. |
| [`skiper-ui`](plugins/skiper-ui/) | 1 | Uncommon animated UI components for shadcn/ui built with Next.js, Tailwind CSS, and Motion via the @skiper-ui registry. |
| [`stitch-skills`](plugins/stitch-skills/) | 16 | Official Google Labs Stitch skills for designing interfaces, managing DESIGN.md systems, and converting Stitch designs into React, React Native, shadcn/ui, and Remotion code (google-labs-code/stitc... |
| [`superpowers`](plugins/superpowers/) | 15 | Core skills library for Claude Code: TDD, debugging, collaboration patterns, and proven techniques |
| [`taste-skill`](plugins/taste-skill/) | 1 | Agent skills that give coding agents visual taste: art direction, reference images, and browser verification instead of generic AI pages. |
| [`threeui`](plugins/threeui/) | 1 | Open-source ThreeUI Community catalog of interactive Three.js / WebGL UI components with live controls and variants. |
| [`ui-sdk`](plugins/ui-sdk/) | 1 | Headless UI behaviors (@ui-sdk/core) for keyboard navigation, focus, selection, popups, drag-and-drop, and ARIA across React, Vue, Svelte, Solid, and Web Components. |
| [`ui-ux-pro-max`](plugins/ui-ux-pro-max/) | 7 | Design intelligence skill suite for building professional UI/UX, design systems, branding, banners, and slides across platforms. |
| [`vengeance-ui`](plugins/vengeance-ui/) | 1 | Copy-and-paste animated React and Tailwind CSS landing page components from VengeanceUI. |
| [`watermelon-ui`](plugins/watermelon-ui/) | 2 | Official Watermelon UI skills for building animated UI components, blocks, dashboards, and higher-craft interfaces. |

### Every Community Plugin Skill Explained

| Plugin | Skill | Description |
| --- | --- | --- |
| `ai-website-cloner` | [`clone-website`](plugins/ai-website-cloner/skills/clone-website/SKILL.md) | Rebuild existing web pages as working local code, matching their real content, assets, responsive layout, and interactions. Use for website cloning, replication, or reverse engineering, including Framer sites and animated pages. |
| `animejs` | [`animejs`](plugins/animejs/skills/animejs/SKILL.md) | Build lightweight web animations, timelines, staggers, spring physics, and SVG morph/line-draw effects with Anime.js (juliangarnier/anime). |
| `archify` | [`archify-pr`](plugins/archify/skills/archify-pr/SKILL.md) | Explain git branch changes, diffs, GitHub pull requests and GitLab merge requests with architecture, workflow, sequence, ERD or lifecycle diagrams. Offer optional diagrams for material architecture, flow, schema or async-state changes. |
| `archify` | [`archify`](plugins/archify/skills/archify/SKILL.md) | Use when visualizing requirements, Mermaid or code as architecture, workflow, sequence, data-flow, lifecycle/state, ERD, class, tree, timeline or waterfall diagrams. |
| `awesome-design-md` | [`awesome-design-md`](plugins/awesome-design-md/skills/awesome-design-md/SKILL.md) | Apply authentic DESIGN.md design systems inspired by 134 top real-world brands (Apple, Stripe, Linear, Anthropic, Vercel, Airbnb, Figma, Notion, and more) when building websites, UI components, or styling tokens. |
| `barbajs` | [`barbajs`](plugins/barbajs/skills/barbajs/SKILL.md) | Implement fluid PJAX page transitions for multi-page HTML/static websites using Barba.js (barbajs/barba) with GSAP or Anime.js hooks. |
| `cloudflare-security-audit` | [`security-audit`](plugins/cloudflare-security-audit/skills/cloudflare-security-audit/SKILL.md) | Security guidance and vulnerability review for codebases, APIs, services, CLI tools, libraries, and daemons. Use for security questions, focused reviews, vulnerability research, security audits, or pen tests. |
| `curtainsjs` | [`curtainsjs`](plugins/curtainsjs/skills/curtainsjs/SKILL.md) | Turn HTML DOM images and videos into interactive WebGL textured planes with custom GLSL shaders using curtains.js (martinlaxenaire/curtainsjs). |
| `diagram-design` | [`diagram-design`](plugins/diagram-design/skills/diagram-design/SKILL.md) | Create branded architecture, architecture delta, IT current-state, flowchart, sequence, state machine, ER/data model, steps, timeline, git graph, swimlane, quadrant, radar/spider, polar chart (radial lollipop), loop/flywheel, nested, tree, org... |
| `frontend-slides` | [`frontend-slides`](plugins/frontend-slides/skills/frontend-slides/SKILL.md) | Create stunning, animation-rich HTML presentations from scratch or by converting PowerPoint files. Use when the user wants to build a presentation, convert a PPT/PPTX to web, or create slides for a talk/pitch. |
| `gsap` | [`gsap-core`](plugins/gsap/skills/gsap-core/SKILL.md) | Official GSAP skill for the core API — gsap.to(), from(), fromTo(), easing, duration, stagger, defaults, gsap.matchMedia() (responsive, prefers-reduced-motion). |
| `gsap` | [`gsap-frameworks`](plugins/gsap/skills/gsap-frameworks/SKILL.md) | Official GSAP skill for Vue, Svelte, and other non-React frameworks — lifecycle, scoping selectors, cleanup on unmount. |
| `gsap` | [`gsap-performance`](plugins/gsap/skills/gsap-performance/SKILL.md) | Official GSAP skill for performance — prefer transforms, avoid layout thrashing, will-change, batching. Use when optimizing GSAP animations, reducing jank, or when the user asks about animation performance, FPS, or smooth 60fps. |
| `gsap` | [`gsap-plugins`](plugins/gsap/skills/gsap-plugins/SKILL.md) | Official GSAP skill for GSAP plugins — registration, ScrollToPlugin, ScrollSmoother, Flip, Draggable, Inertia, Observer, SplitText, ScrambleText, SVG and physics plugins, CustomEase, EasePack, CustomWiggle, CustomBounce, GSDevTools. |
| `gsap` | [`gsap-react`](plugins/gsap/skills/gsap-react/SKILL.md) | Official GSAP skill for React — useGSAP hook, refs, gsap.context(), cleanup. Use when the user wants animation in React or Next.js, or asks about GSAP with React, useGSAP, or cleanup on unmount. |
| `gsap` | [`gsap-scrolltrigger`](plugins/gsap/skills/gsap-scrolltrigger/SKILL.md) | Official GSAP skill for ScrollTrigger — scroll-linked animations, pinning, scrub, triggers. Use when building or recommending scroll-based animation, parallax, pinned sections, or when the user asks about ScrollTrigger, scroll animations, or... |
| `gsap` | [`gsap-timeline`](plugins/gsap/skills/gsap-timeline/SKILL.md) | Official GSAP skill for timelines — gsap.timeline(), position parameter, nesting, playback. Use when sequencing animations, choreographing keyframes, or when the user asks about animation sequencing, timelines, or animation order (in GSAP or... |
| `gsap` | [`gsap-utils`](plugins/gsap/skills/gsap-utils/SKILL.md) | Official GSAP skill for gsap.utils — clamp, mapRange, normalize, interpolate, random, snap, toArray, wrap, pipe. Use when the user asks about gsap.utils, clamp, mapRange, random, snap, toArray, wrap, or helper utilities in GSAP. |
| `hallmark` | [`hallmark`](plugins/hallmark/skills/hallmark/SKILL.md) | Design skill for websites and new pages that look designed, not generated. Use when the user asks to build or design something new, or names Hallmark. Never use it on an existing design unless the user names Hallmark, as in `/hallmark redesign `. |
| `impeccable` | [`impeccable`](plugins/impeccable/skills/impeccable/SKILL.md) | Use when the user wants to design, redesign, shape, critique, audit, polish, simplify, harden, animate, or otherwise improve a frontend interface: websites, landing pages, dashboards, product UI, components, forms, settings, onboarding, empty... |
| `instagram-motion-reels` | [`expensive-ui-motion`](plugins/instagram-motion-reels/skills/expensive-ui-motion/SKILL.md) | Apply all 19 UI animation rules that make apps feel expensive (from @samro_ai's reel): Doherty threshold, NNG timing, frequency rule, Disney principles adapted for UI, and UX psychology laws. |
| `instagram-motion-reels` | [`logo-reveal-motion`](plugins/instagram-motion-reels/skills/logo-reveal-motion/SKILL.md) | Translate motion-design logo reveal techniques (inspired by @francois_dvr's After Effects reel) into web-native SVG, CSS, GSAP, or Motion animations: stroke draw-on, geometric mask wipes, shape-to-mark morphs, and optical lockups. |
| `instagram-motion-reels` | [`portfolio-intro-motion`](plugins/instagram-motion-reels/skills/portfolio-intro-motion/SKILL.md) | Build a choreographed React developer portfolio intro animation (preloader, masked typography reveal, curtain wipe, and overlapping hero handoff) inspired by @_code_and_chill_'s Instagram reel. |
| `jakubkrehel-skills` | [`afk`](plugins/jakubkrehel-skills/skills/afk/SKILL.md) | Works through a project while you're away, finding improvements and new ideas, building the best of them on a local branch and leaving a report for when you're back. |
| `jakubkrehel-skills` | [`better-accessibility`](plugins/jakubkrehel-skills/skills/better-accessibility/SKILL.md) | Reviews and fixes keyboard and focus behavior, ARIA, accessible names, forms, screen-reader announcements, motion and zoom against WCAG 2.2. |
| `jakubkrehel-skills` | [`better-colors`](plugins/jakubkrehel-skills/skills/better-colors/SKILL.md) | Builds and checks color systems by generating palettes, naming semantic tokens, converting between formats and measuring contrast. |
| `jakubkrehel-skills` | [`better-interface`](plugins/jakubkrehel-skills/skills/better-interface/SKILL.md) | Reviews a screen, flow or whole interface across accessibility, layout, writing, typography, color, UI polish and motion, and returns one ranked report. |
| `jakubkrehel-skills` | [`better-layout`](plugins/jakubkrehel-skills/skills/better-layout/SKILL.md) | Sets grouping, alignment, reading order, responsive structure and room for translated text, so a layout holds up when it is resized, translated or mirrored. |
| `jakubkrehel-skills` | [`better-motion`](plugins/jakubkrehel-skills/skills/better-motion/SKILL.md) | Decides what should animate and builds it, with exact values for duration, easing, scale and distance and recipes for enters, exits, icon swaps, shared layout animation and drag. |
| `jakubkrehel-skills` | [`better-typography`](plugins/jakubkrehel-skills/skills/better-typography/SKILL.md) | Sets and reviews how text renders, from the type scale and spacing to font features, wrapping, truncation and punctuation. |
| `jakubkrehel-skills` | [`better-ui`](plugins/jakubkrehel-skills/skills/better-ui/SKILL.md) | Polishes surfaces and icons with exact values for border radius, optical alignment, shadows and icon states. |
| `jakubkrehel-skills` | [`better-writing`](plugins/jakubkrehel-skills/skills/better-writing/SKILL.md) | Writes and reviews interface copy, from labels and errors to empty states and confirmations, so it matches the product's voice and tells people what to do next. |
| `jakubkrehel-skills` | [`break`](plugins/jakubkrehel-skills/skills/break/SKILL.md) | Renders a component you choose under every scenario that can reach it on a temporary page and stress tests it. |
| `jakubkrehel-skills` | [`build-design`](plugins/jakubkrehel-skills/skills/build-design/SKILL.md) | Builds UI from a Figma file or a design image so it matches the design, using the project's existing tokens and components. |
| `jakubkrehel-skills` | [`explain-interface`](plugins/jakubkrehel-skills/skills/explain-interface/SKILL.md) | Explains how a website, a visual effect or an animation was built, from a live URL or a screenshot. |
| `jakubkrehel-skills` | [`interface-review`](plugins/jakubkrehel-skills/skills/interface-review/SKILL.md) | Reviews a branch, pull request or uncommitted change for the interface problems it introduced or regressed, across accessibility, layout, writing, typography, color, UI and motion. |
| `jakubkrehel-skills` | [`state-machine`](plugins/jakubkrehel-skills/skills/state-machine/SKILL.md) | Renders every state of a component you choose on a throwaway page, with mock data and a switcher, so you can work on each state. |
| `jakubkrehel-skills` | [`upskill`](plugins/jakubkrehel-skills/skills/upskill/SKILL.md) | Studies a project and your past agent sessions on it, proposes the skills, hooks and automations that would have saved you the most time, then builds the ones you pick. |
| `jakubkrehel-skills` | [`variant`](plugins/jakubkrehel-skills/skills/variant/SKILL.md) | Builds variants of a component for you to compare and refine. Once you choose one, it removes the picker and the other variants. |
| `jakubkrehel-skills` | [`viewport-audit`](plugins/jakubkrehel-skills/skills/viewport-audit/SKILL.md) | Audits your app at every width from phone to desktop, fixes what breaks or looks awkward and saves annotated before and after screenshots to your desktop. |
| `kokonutui` | [`install-kokonutui-component`](plugins/kokonutui/skills/kokonutui-install-component/SKILL.md) | Find and install a KokonutUI React component into a project using the shadcn CLI, and read its source and documentation. |
| `lenis` | [`lenis`](plugins/lenis/skills/lenis/SKILL.md) | Implement accessible, native-scrollbar smooth scrolling and sync it with GSAP ScrollTrigger, React, or WebGL using Lenis (darkroomengineering/lenis). |
| `liquid-glass-js` | [`liquid-glass-js`](plugins/liquid-glass-js/skills/liquid-glass-js/SKILL.md) | Implement Apple-inspired Liquid Glass UI components with real-time WebGL refraction, chromatic dispersion, blur, and masking using dashersw/liquid-glass-js. |
| `liquid-logo` | [`liquid-logo`](plugins/liquid-logo/skills/liquid-logo/SKILL.md) | Create animated liquid-metal / chrome logo shaders in the browser inspired by collidingScopes/liquid-logo. |
| `motionsites-ai` | [`motionsites-ai`](plugins/motionsites-ai/skills/motionsites-ai/SKILL.md) | Apply structured AI web-design prompt patterns from the MotionSites.ai Prompt Library (xiiiabu/motionsites.ai) to generate motion-rich landing pages, heroes, and SaaS interfaces. |
| `nateherk-design` | [`scroll-craft`](plugins/nateherk-design/skills/scroll-craft/SKILL.md) | Build premium scroll-driven landing pages for service, product, food, and drink brands. Plan the visitor journey, page grammar, emotional peak, and bespoke signature move. |
| `obsidian` | [`defuddle`](plugins/obsidian/skills/defuddle/SKILL.md) | Extract clean Markdown from HTML pages with Defuddle CLI. |
| `obsidian` | [`json-canvas`](plugins/obsidian/skills/json-canvas/SKILL.md) | Create and edit JSON Canvas files (.canvas) with nodes, edges, groups, and connections. Use when working with .canvas files, creating visual canvases, mind maps, flowcharts, or when the user mentions Canvas files in Obsidian. |
| `obsidian` | [`knap`](plugins/obsidian/skills/knap/SKILL.md) | Render Markdown from templates and structured data using Knap CLI. Use when the user asks to apply a Knap template, turn JSON or CSV data into notes, batch-generate Markdown files, or format Defuddle output into a note. |
| `obsidian` | [`obsidian-bases`](plugins/obsidian/skills/obsidian-bases/SKILL.md) | Create and edit Obsidian Bases (.base files) with views, filters, formulas, and summaries. Use when working with .base files, creating database-like views of notes, or when the user mentions Bases, table views, card views, kanban boards... |
| `obsidian` | [`obsidian-cli`](plugins/obsidian/skills/obsidian-cli/SKILL.md) | Interact with Obsidian vaults using the Obsidian CLI to read, create, search, and manage notes, tasks, properties, and more. |
| `obsidian` | [`obsidian-headless`](plugins/obsidian/skills/obsidian-headless/SKILL.md) | Sync and publish Obsidian vaults from the command line with Obsidian Headless (`ob`), without the desktop app. Use when the user wants to set up or run Obsidian Sync or Obsidian Publish on a server, in CI, or from a terminal, or change a... |
| `obsidian` | [`obsidian-markdown`](plugins/obsidian/skills/obsidian-markdown/SKILL.md) | Create and edit Obsidian Flavored Markdown with wikilinks, embeds, callouts, properties, and other Obsidian-specific syntax. |
| `ogl` | [`ogl`](plugins/ogl/skills/ogl/SKILL.md) | Build ultra-lightweight, high-performance WebGL scenes and fullscreen GLSL shaders with OGL (oframe/ogl). |
| `ponytail` | [`ponytail-audit`](plugins/ponytail/skills/ponytail-audit/SKILL.md) | Quality audit of a whole repo: bugs, security holes, what breaks under real load, risky code without tests, slow paths, and what to delete, merge or split. Ranked, each finding explained in plain English. One-shot report, changes nothing. |
| `ponytail` | [`ponytail-debt`](plugins/ponytail/skills/ponytail-debt/SKILL.md) | List every `shortcut:` comment (and older `ponytail:` ones) as a debt ledger. One-shot report, changes nothing. Use for "ponytail debt", "what did ponytail defer", "list the shortcuts", /ponytail-debt. |
| `ponytail` | [`ponytail-gain`](plugins/ponytail/skills/ponytail-gain/SKILL.md) | Show ponytail's measured savings (code, cost, speed) from the benchmark. One-shot display. Use for /ponytail-gain, "what does ponytail save", "ponytail impact". |
| `ponytail` | [`ponytail-help`](plugins/ponytail/skills/ponytail-help/SKILL.md) | Quick reference for ponytail levels, skills and commands. One-shot display. Use for /ponytail-help, "ponytail help", "how do I use ponytail". |
| `ponytail` | [`ponytail-review`](plugins/ponytail/skills/ponytail-review/SKILL.md) | Quality review of a change: is the logic right, is it safe, does it hold under real load, is risky code tested, is it fast enough, and is every line needed. Reads the connected code, not only the diff. |
| `ponytail` | [`ponytail`](plugins/ponytail/skills/ponytail/SKILL.md) | Lazy senior dev mode: the smallest change that fully solves the task, and a reply a busy human understands in one read. |
| `postprocessing` | [`postprocessing`](plugins/postprocessing/skills/postprocessing/SKILL.md) | Add high-performance bloom, chromatic aberration, DOF, vignette, and custom shader passes to Three.js and React Three Fiber using pmndrs/postprocessing and @react-three/postprocessing. |
| `r3f-scroll-rig` | [`r3f-scroll-rig`](plugins/r3f-scroll-rig/skills/r3f-scroll-rig/SKILL.md) | Synchronize 3D React Three Fiber meshes with HTML DOM elements on scroll using @14islands/r3f-scroll-rig. |
| `react-bits` | [`react-bits`](plugins/react-bits/skills/react-bits/SKILL.md) | Install, configure, and customize animated React & Next.js components from React Bits (reactbits.dev) via the @react-bits shadcn CLI registry, including SplitText and text/background/UI effects. |
| `react-three-fiber` | [`react-three-fiber`](plugins/react-three-fiber/skills/react-three-fiber/SKILL.md) | Build declarative 3D WebGL scenes in React and Next.js using React Three Fiber (@react-three/fiber), Three.js, and the Poimandres ecosystem (@react-three/drei). |
| `reanimate` | [`reanimate`](plugins/reanimate/skills/reanimate/SKILL.md) | Clone a section, widget, page or animation from any reference (a live website URL, a screen recording, an mp4/mov/webm, a gif, a Lottie file, a prototype export) frame by frame into the user's own codebase, then record the clone and verify it... |
| `scroll-world` | [`scroll-world`](plugins/scroll-world/skills/scroll-world/SKILL.md) | Build an immersive scroll-scrubbed "fly through the world" landing page for any industry or brand using Higgsfield. |
| `shadcn-ui` | [`migrate-radix-to-base`](plugins/shadcn-ui/skills/migrate-radix-to-base/SKILL.md) | Migrates React projects and components from Radix UI to Base UI. Use when asked to migrate from radix, move to base-ui, convert radix primitives, or switch a shadcn project's base library. |
| `shadcn-ui` | [`shadcn`](plugins/shadcn-ui/skills/shadcn/SKILL.md) | Manages shadcn components and projects — adding, searching, fixing, debugging, styling, and composing UI, including chat interfaces. Provides project context, component docs, and usage examples. |
| `shadergradient` | [`shadergradient`](plugins/shadergradient/skills/shadergradient/SKILL.md) | Add and customize animated 3D WebGL shader gradients in React and Next.js using ShaderGradient (ruucm/shadergradient). |
| `skiper-ui` | [`skiper-ui`](plugins/skiper-ui/skills/skiper-ui/SKILL.md) | Install and customize uncommon animated shadcn/ui components from Skiper UI (skiper-ui.com) using the @skiper-ui shadcn CLI registry, Tailwind CSS, and Motion. |
| `stitch-skills` | [`stitch::code-to-design`](plugins/stitch-skills/skills/code-to-design/SKILL.md) | Convert frontend code (Vite, React, Angular, Vue, etc.) to a Stitch Design by chaining static HTML extraction, design system extraction, and file upload. |
| `stitch-skills` | [`design-md`](plugins/stitch-skills/skills/design-md/SKILL.md) | Analyze Stitch projects and synthesize a semantic design system into DESIGN.md files |
| `stitch-skills` | [`enhance-prompt`](plugins/stitch-skills/skills/enhance-prompt/SKILL.md) | Transforms vague UI ideas into polished, Stitch-optimized prompts. Enhances specificity, adds UI/UX keywords, injects design system context, and structures output for better generation results. |
| `stitch-skills` | [`stitch::extract-design-md`](plugins/stitch-skills/skills/extract-design-md/SKILL.md) | Extract a comprehensive design system (DESIGN.md) directly from frontend source code — React, Vue, Svelte, Angular, plain HTML/CSS, or any web framework. |
| `stitch-skills` | [`stitch::extract-static-html`](plugins/stitch-skills/skills/extract-static-html/SKILL.md) | Extract self-contained static HTML from a built web application or React components by inlining CSS and images. |
| `stitch-skills` | [`stitch::generate-design`](plugins/stitch-skills/skills/generate-design/SKILL.md) | Generate new screens from text prompts or images, edit existing screens with prompts and design system tokens, and generate design variants using Stitch MCP. |
| `stitch-skills` | [`stitch::manage-design-system`](plugins/stitch-skills/skills/manage-design-system/SKILL.md) | Manage design systems in Stitch using MCP tools. Includes retrieval of assets, creating/updating design systems in Stitch, and applying them to screens. |
| `stitch-skills` | [`stitch::react-components`](plugins/stitch-skills/skills/react-components/SKILL.md) | Converts Stitch designs into modular Vite and React components, or syncs/updates existing React components to align with the latest Stitch designs, using system-level networking and AST-based validation. |
| `stitch-skills` | [`stitch::react-native`](plugins/stitch-skills/skills/react-native/SKILL.md) | Convert Stitch HTML designs to React Native components, or syncs/updates existing native components to align with the latest Stitch designs, using StyleSheet. |
| `stitch-skills` | [`react-vite-dashboard`](plugins/stitch-skills/skills/react-vite-dashboard/SKILL.md) | Convert Stitch designs into production React + Vite dashboards with TanStack Query, accessible tokens from DESIGN.md, and Web3-ready patterns (ethers/viem). |
| `stitch-skills` | [`remotion`](plugins/stitch-skills/skills/remotion/SKILL.md) | Generate walkthrough videos from Stitch projects using Remotion with smooth transitions, zooming, and text overlays |
| `stitch-skills` | [`shadcn-ui`](plugins/stitch-skills/skills/shadcn-ui/SKILL.md) | Expert guidance for integrating and building applications with shadcn/ui components, including component discovery, installation, customization, and best practices. |
| `stitch-skills` | [`site-md`](plugins/stitch-skills/skills/site-md/SKILL.md) | Analyze a project description or site requirements and synthesize a project constitution into SITE.md for the Stitch Build Loop |
| `stitch-skills` | [`stitch-loop`](plugins/stitch-skills/skills/stitch-loop/SKILL.md) | Teaches agents to iteratively build websites using Stitch with an autonomous baton-passing loop pattern |
| `stitch-skills` | [`taste-design`](plugins/stitch-skills/skills/taste-design/SKILL.md) | Semantic Design System Skill for Google Stitch. Generates agent-friendly DESIGN.md files that enforce premium, anti-generic UI standards — strict typography, calibrated color, asymmetric layouts, perpetual micro-motion, and hardware-accelerated... |
| `stitch-skills` | [`stitch::upload-to-stitch`](plugins/stitch-skills/skills/upload-to-stitch/SKILL.md) | Upload local assets (images, mockups, extracted HTML, design markdown) to a Stitch project. ALWAYS use this skill when you need to upload visual assets, HTML pages, or design docs to Stitch, particularly when direct MCP tool calls fail or... |
| `superpowers` | [`brainstorming`](plugins/superpowers/skills/brainstorming/SKILL.md) | You MUST use this before any creative work - creating features, building components, adding functionality, modifying behavior, or planning anything new, in software or out of it (a talk, a business, a renovation). |
| `superpowers` | [`diagnosing-superpowers`](plugins/superpowers/skills/diagnosing-superpowers/SKILL.md) | Use when a superpowers session went wrong and your human partner wants to know why — repeated work, ignored plans, stumbles, poor results, a skill that didn't fire, "it took too long", "why is it so expensive", "what is it doing" — or wants to... |
| `superpowers` | [`dispatching-parallel-agents`](plugins/superpowers/skills/dispatching-parallel-agents/SKILL.md) | Use when facing 2+ independent tasks that can be worked on without shared state or sequential dependencies |
| `superpowers` | [`executing-plans`](plugins/superpowers/skills/executing-plans/SKILL.md) | Use when executing an implementation plan in the current session as the implementer yourself — your human partner chose inline execution, or no subagent tool is available |
| `superpowers` | [`finishing-a-development-branch`](plugins/superpowers/skills/finishing-a-development-branch/SKILL.md) | Use when implementation is complete, all tests pass, and you need to decide how to integrate the work |
| `superpowers` | [`receiving-code-review`](plugins/superpowers/skills/receiving-code-review/SKILL.md) | Use when receiving code review feedback, before implementing suggestions, especially if feedback seems unclear or technically questionable - requires technical rigor and verification, not performative agreement or blind implementation |
| `superpowers` | [`requesting-code-review`](plugins/superpowers/skills/requesting-code-review/SKILL.md) | Use when completing tasks, implementing major features, or before merging to verify work meets requirements |
| `superpowers` | [`subagent-driven-development`](plugins/superpowers/skills/subagent-driven-development/SKILL.md) | Use when executing implementation plans with independent tasks in the current session |
| `superpowers` | [`systematic-debugging`](plugins/superpowers/skills/systematic-debugging/SKILL.md) | Use when encountering any bug, test failure, or unexpected behavior, before proposing fixes |
| `superpowers` | [`test-driven-development`](plugins/superpowers/skills/test-driven-development/SKILL.md) | Use when implementing any feature or bugfix, before writing implementation code |
| `superpowers` | [`using-git-worktrees`](plugins/superpowers/skills/using-git-worktrees/SKILL.md) | Use when starting feature work that needs isolation from current workspace or before executing implementation plans - ensures an isolated workspace exists via native tools or git worktree fallback |
| `superpowers` | [`using-superpowers`](plugins/superpowers/skills/using-superpowers/SKILL.md) | Use when starting any conversation - establishes how to find and use skills, requiring skill invocation before ANY response including clarifying questions |
| `superpowers` | [`verification-before-completion`](plugins/superpowers/skills/verification-before-completion/SKILL.md) | Use when about to claim work is complete, fixed, or passing, before committing or creating PRs - requires running verification commands and confirming output before making any success claims; evidence before assertions always |
| `superpowers` | [`writing-plans`](plugins/superpowers/skills/writing-plans/SKILL.md) | Use when you have a spec or requirements for a multi-step task, before touching code |
| `superpowers` | [`writing-skills`](plugins/superpowers/skills/writing-skills/SKILL.md) | Use when creating new skills, editing existing skills, or verifying skills work before deployment |
| `taste-skill` | [`design-taste-frontend`](plugins/taste-skill/skills/taste-skill/SKILL.md) | tasteskill 2.5.1, the anti-slop frontend skill. Builds professional company websites at the level of figma.com and x.ai: plain copy in a voice of its own, one system, one section per screen, equal edges, real photographs and real product UI... |
| `threeui` | [`threeui`](plugins/threeui/skills/threeui/SKILL.md) | Use and adapt interactive 3D/WebGL UI components from the open-source ThreeUI Community catalog (MengTo/threeui, threeui.com). |
| `ui-sdk` | [`ui-sdk`](plugins/ui-sdk/skills/ui-sdk/SKILL.md) | Builds interfaces with ui-sdk in React, Vue, Svelte, Solid or web components. Covers choosing and composing its components, building a component or behavior it doesn't ship from @ui-sdk/core (like a stepper, splitter, transfer list or emoji... |
| `ui-ux-pro-max` | [`banner-design`](plugins/ui-ux-pro-max/skills/banner-design/SKILL.md) | Design banners for social media, ads, website heroes, creative assets, and print. Multiple art direction options with optional generated or supplied visuals. Actions: design, create, generate banner. |
| `ui-ux-pro-max` | [`brand`](plugins/ui-ux-pro-max/skills/brand/SKILL.md) | Brand voice, visual identity, messaging frameworks, asset management, brand consistency. Activate for branded content, tone of voice, marketing assets, brand compliance, style guides. |
| `ui-ux-pro-max` | [`design-system`](plugins/ui-ux-pro-max/skills/design-system/SKILL.md) | Token architecture, component specifications, and slide generation. Three-layer tokens (primitive→semantic→component), CSS variables, spacing/typography scales, component specs, strategic slide creation. |
| `ui-ux-pro-max` | [`design`](plugins/ui-ux-pro-max/skills/design/SKILL.md) | Comprehensive design skill: brand identity, design tokens, UI styling, logo generation (55 styles, Gemini, Atlas Cloud, MuAPI, or UberLLM AI), corporate identity program (50 deliverables, CIP mockups), HTML presentations (Chart.js), banner... |
| `ui-ux-pro-max` | [`slides`](plugins/ui-ux-pro-max/skills/slides/SKILL.md) | Create strategic HTML presentations with Chart.js, design tokens, responsive layouts, copywriting formulas, and contextual slide strategies. |
| `ui-ux-pro-max` | [`ui-styling`](plugins/ui-ux-pro-max/skills/ui-styling/SKILL.md) | Create beautiful, accessible user interfaces with shadcn/ui components (built on Radix UI + Tailwind), Tailwind CSS utility-first styling, and canvas-based visual designs. |
| `ui-ux-pro-max` | [`ui-ux-pro-max`](plugins/ui-ux-pro-max/skills/ui-ux-pro-max/SKILL.md) | UI/UX design intelligence for web, mobile, and desktop. This skill should be used when designing, building, reviewing, or fixing interfaces, including pages, components, design systems, accessibility, interaction, responsive layout, typography... |
| `vengeance-ui` | [`vengeance-ui`](plugins/vengeance-ui/skills/vengeance-ui/SKILL.md) | Build animated landing pages using copy-paste React, TypeScript, Tailwind CSS, and Motion components from VengeanceUI (Ashutoshx7/VengeanceUI). |
| `watermelon-ui` | [`make-interfaces-feel-better`](plugins/watermelon-ui/skills/make-interfaces-feel-better/SKILL.md) | Design engineering principles for making interfaces feel polished. Use when building UI components, reviewing frontend code, implementing animations, hover states, shadows, borders, typography, micro-interactions, enter/exit animations, or any... |
| `watermelon-ui` | [`watermelon-ui`](plugins/watermelon-ui/skills/watermelon-ui/SKILL.md) | Discover and install free, source-backed React UI from Watermelon. Use when a user needs a component, block, dashboard, template, design inspiration, or a composed page built from compatible sections. |

---

## Antigravity Official & Partner Marketplace Plugins (`marketplace-plugins/` — 28 plugins, 294 skills)

Full source is stored under [`marketplace-plugins/`](marketplace-plugins/) and cataloged with official Marketplace IDs in [`config/marketplace-plugins.json`](config/marketplace-plugins.json). Click any plugin below to inspect every skill inside it.

<details>
<summary><strong><code>android-cli-plugin</code></strong> — 3 skills · Core tools and knowledge required to develop for Android.</summary>

- **Marketplace ID:** `antigravity-plugins-official/plugin/android-cli-plugin` (`v1.0.16625370`)

| Skill | Description |
| --- | --- |
| [`compose-preview`](marketplace-plugins/android-cli-plugin/skills/compose-preview/SKILL.md) | Instructions for the Android Compose Preview sidecar, which renders Jetpack Compose @Preview functions with `android preview render` and shows them in the Android Compose Preview pane. |
| [`android-device-hub`](marketplace-plugins/android-cli-plugin/skills/device-hub/SKILL.md) | Instructions for working with the Android Device Hub sidecar, which lists, starts, stops, creates and removes Android Virtual Devices (AVDs), lists physical devices connected to adb, and lets the user mirror and control any of them (video... |
| [`android-cli`](marketplace-plugins/android-cli-plugin/skills/SKILL.md) | Provides instructions for installing and using the `android` CLI. The `android` command-line tool is a critical tool for Android development and helps you create new Android projects, run Android apps on devices, manage and interact with... |

</details>

<details>
<summary><strong><code>canva</code></strong> — 15 skills · MCP · Create, edit, review, resize, and brand-check Canva designs with the Canva MCP server.</summary>

- **Marketplace ID:** `antigravity-plugins-partners/plugin/canva` (`v1.2.0-agy.6746c964`)

| Skill | Description |
| --- | --- |
| [`canva-agent-guide`](marketplace-plugins/canva/skills/canva-agent-guide/SKILL.md) | Start here for any Canva task. Explains how to discover the Canva MCP tools and skills available in the current session, which tool to use for which design job, the shape every multi-step Canva workflow follows, and how to write a new Canva... |
| [`canva-autofill`](marketplace-plugins/canva/skills/canva-autofill/SKILL.md) | Populate Canva Brand Templates (or existing Canva designs) with structured data through the Canva MCP autofill flow - find a template with data fields, read its field schema, map the user's content to those fields, upload any media, call... |
| [`canva-brand-check`](marketplace-plugins/canva/skills/canva-brand-check/SKILL.md) | Check a Canva design against a brand kit and report where it diverges — off-palette colors, non-brand fonts, logo misuse, and off-tone copy. Read-only; makes no changes. |
| [`canva-bulk-create`](marketplace-plugins/canva/skills/canva-bulk-create/SKILL.md) | Bulk-create Canva designs from tabular data using a brand template with autofill fields, producing one design per row. |
| [`canva-cli`](marketplace-plugins/canva/skills/canva-cli/SKILL.md) | Use the Canva CLI (`canva api`) for Canva REST API workflows with local files, scripts, and coding agents. Use when the request needs direct, programmatic work with Canva designs, folders, assets, exports, or other REST API resources. |
| [`canva-create-flyer`](marketplace-plugins/canva/skills/canva-create-flyer/SKILL.md) | Create a new single-page flyer in Canva from a brief. Collects the facts the flyer must carry, settles paper size and brand starting point, generates an editable design, checks every date, price and contact detail against the source, repairs... |
| [`canva-design-feedback`](marketplace-plugins/canva/skills/canva-design-feedback/SKILL.md) | Read a Canva design and return structured, actionable design feedback — visual hierarchy, copy/messaging, layout & spacing, consistency, readability, and accessibility. Read-only; makes no changes to the design. |
| [`canva-edit-design`](marketplace-plugins/canva/skills/canva-edit-design/SKILL.md) | Make edits to an existing Canva design — change or fix text, replace/insert/delete images and videos, reformat text (size, weight, style, color, alignment, lists, line height), reposition or resize elements, and update the title. |
| [`canva-implement-feedback`](marketplace-plugins/canva/skills/canva-implement-feedback/SKILL.md) | Implement reviewer feedback on a Canva design. Reads all comment threads, synthesises what reviewers want, makes the clear-cut changes directly, and flags anything that needs a human decision. |
| [`canva-instagram-post`](marketplace-plugins/canva/skills/canva-instagram-post/SKILL.md) | Create one editable Instagram feed post, Story, or multi-page carousel in Canva from a brief or brand reference. |
| [`canva-product-ad`](marketplace-plugins/canva/skills/canva-product-ad/SKILL.md) | Create an editable ecommerce product ad in Canva from the user's own product image. Takes product details from a message, a CSV or spreadsheet, a product page URL, or a connected store such as Shopify; uploads the product photo; generates the... |
| [`canva-resize-for-social-media`](marketplace-plugins/canva/skills/canva-resize-for-social-media/SKILL.md) | Resize existing Canva artwork for TikTok, Instagram, LinkedIn, Facebook, YouTube, Pinterest, X or custom dimensions. |
| [`canva-social-media-campaign`](marketplace-plugins/canva/skills/canva-social-media-campaign/SKILL.md) | Create a coordinated, editable social campaign in Canva from a brief, website, product image, document or existing design. Use for a campaign or a set of assets whose copy, crop and layout need adapting across formats or placements. |
| [`canva-template-autofill-setup`](marketplace-plugins/canva/skills/canva-template-autofill-setup/SKILL.md) | Turn a Canva design into a reusable, fillable template. Use when someone wants to reuse, repurpose, scale or bulk-generate from a template, fill a design from emails, CRM, sheets or other data, or prep a design for autofill (e.g. |
| [`canva-thumbnail-maker`](marketplace-plugins/canva/skills/canva-thumbnail-maker/SKILL.md) | Create editable Canva YouTube thumbnails from a user's video or stills. When browser tools are available, research top thumbnails from the last 30 days in the video's category and use their design patterns to build a thumbnail with the user's... |

</details>

<details>
<summary><strong><code>chemistry</code></strong> — 14 skills · Tools to work with molecules, their properties, and the data associated with them.</summary>

- **Marketplace ID:** `antigravity-plugins-official/plugin/chemistry` (`v1.1.0`)

| Skill | Description |
| --- | --- |
| [`chembl-database`](marketplace-plugins/chemistry/skills/chembl_database/SKILL.md) | Query the ChEMBL database for bioactive molecules, drug targets, bioactivity data, approved drugs, mechanisms, indications, and chemical structures. |
| [`cheminformatics-cofolding`](marketplace-plugins/chemistry/skills/cheminformatics_cofolding/SKILL.md) | Co-folds protein-ligand, protein-DNA/RNA, and covalent inhibitor complexes: prepares AlphaFold 3 JSON, Boltz-2 YAML, and Boltz API (boltz-2.1) inputs, extracts bound ligand poses from mmCIF/PDB, and computes 3D protein-ligand interaction... |
| [`cheminformatics-core`](marketplace-plugins/chemistry/skills/cheminformatics_core/SKILL.md) | Computes RDKit physicochemical descriptors (MW, cLogP, TPSA, CNS MPO, SA score), PAINS/Brenk structural alerts, pH 7.4 ionization, congeneric series curation, activity cliffs, combinatorial library enumeration, vendor pricing, and... |
| [`cheminformatics-doc2mol`](marketplace-plugins/chemistry/skills/cheminformatics_doc2mol/SKILL.md) | Extracts and curates validated chemical structures from patents, literature, synthesis procedures, and Markush core/R-group tables: resolves IUPAC names via OPSIN and PubChem, retrieves Google Patents full text and assay tables, and exports... |
| [`cheminformatics-ml`](marketplace-plugins/chemistry/skills/cheminformatics_ml/SKILL.md) | Trains, benchmarks, and evaluates predictive SAR and QSAR/ADMET regression and binary classification models: pluggable user-specified ML architectures (tabular, custom-featurizer, and SMILES-native/GNN models), predictive uncertainty... |
| [`cheminformatics-physics`](marketplace-plugins/chemistry/skills/cheminformatics_physics/SKILL.md) | Simulates 3D molecular physics, conformer ensembles, and CADD workflows: pH-dependent ligand and receptor protonation, ETKDGv3 3D conformer generation, dihedral/relaxed PES torsion scans, AutoDock Vina/smina docking, conformational ligand... |
| [`cheminformatics-reactions`](marketplace-plugins/chemistry/skills/cheminformatics_reactions/SKILL.md) | Proposes and models organic reactions, retrosynthesis, multi-step synthesis routes, intramolecular cyclizations, and reaction SMARTS: checks experimental precedents first, validates atom conservation, prochirality (pro-R/pro-S, Re/Si)... |
| [`credentials`](marketplace-plugins/chemistry/skills/credentials/SKILL.md) | Instructions for handling API keys and credentials safely, verifying their presence, and prompting the user to add them if missing using a safe protocol. |
| [`literature-search-openalex`](marketplace-plugins/chemistry/skills/literature_search_openalex/SKILL.md) | Query the OpenAlex scholarly database for research papers, authors, institutions, topics, sources, publishers, funders, geo-locations, and keywords. |
| [`pubchem-database`](marketplace-plugins/chemistry/skills/pubchem_database/SKILL.md) | Query PubChem, search by name/CID/SMILES, retrieve properties, similarity/substructure searches, bioactivity, for cheminformatics. Use when a user asks about a specific chemical, drug, or molecule. |
| [`pubmed-database`](marketplace-plugins/chemistry/skills/pubmed_database/SKILL.md) | Search PubMed for scientific literature, including published clinical trials. Fetch abstracts and full text. Link published research to biological databases (gene, protein, nucleotide, PubChem) to discover associations between papers and... |
| [`rdkit-general`](marketplace-plugins/chemistry/skills/rdkit_general/SKILL.md) | Generates 2D chemical structure depictions (PNG/SVG), interactive HTML compound grids, standalone chemical applications/visualizers, and ChemDraw (.cdxml/.cdx) documents using ACS 1996 publication styling; validates IUPAC/stereochemical... |
| [`uv`](marketplace-plugins/chemistry/skills/uv/SKILL.md) | Checks whether the uv Python package manager is installed and installs it if missing. Ensures uv is on PATH. Use when another skill requires uv as a prerequisite. |
| [`workflow-skill-creator`](marketplace-plugins/chemistry/skills/workflow_skill_creator/SKILL.md) | Distills a completed user workflow or interaction into a reusable agent skill. Use when the user asks to turn their workflow, interaction, or multi-step process into a skill, or when they say "make this a skill", "create a skill from what we... |

</details>

<details>
<summary><strong><code>figma</code></strong> — 38 skills · MCP · Turn Figma designs into production code, map components with Code Connect, and create or edit Figma files in Antigravity.</summary>

- **Marketplace ID:** `antigravity-plugins-partners/plugin/figma` (`v2.2.239-agy.82ddeba0`)

| Skill | Description |
| --- | --- |
| [`figma-3d-transforms`](marketplace-plugins/figma/skills-figquery/figma-3d-transforms/SKILL.md) | Add or edit 3D transforms — depth, perspective, z-axis rotation, tilt, isometric, and parallax looks that flat 2D rotation cannot express. |
| [`figma-code-connect`](marketplace-plugins/figma/skills-figquery/figma-code-connect/SKILL.md) | Creates and maintains Figma Code Connect template files that map Figma components to code snippets. Use when the user mentions Code Connect, Figma component mapping, design-to-code translation, or asks to create/update .figma.ts or .figma.js files. |
| [`figma-code-workflows`](marketplace-plugins/figma/skills-figquery/figma-code-workflows/SKILL.md) | Use this skill to bring an existing local project, HTML file, or GitHub repo into Figma as code, or to pull GitHub updates into linked Figma code. |
| [`figma-create-new-file`](marketplace-plugins/figma/skills-figquery/figma-create-new-file/SKILL.md) | Always use this skill when the user wants to create a new Figma Design, FigJam, or Slides file. You MUST invoke this skill BEFORE every `create_new_file` tool call. |
| [`figma-design-to-code`](marketplace-plugins/figma/skills-figquery/figma-design-to-code/SKILL.md) | **MANDATORY prerequisite** — you MUST invoke this skill BEFORE calling the `get_design_context` Figma MCP tool. You MUST trigger this skill whenever the user wants to implement, build, port, or code up a Figma design as code. |
| [`figma-generate-design`](marketplace-plugins/figma/skills-figquery/figma-generate-design/SKILL.md) | Use this skill alongside figma-use when the task involves translating an application page, view, or multi-section layout into Figma. |
| [`figma-generate-diagram`](marketplace-plugins/figma/skills-figquery/figma-generate-diagram/SKILL.md) | MANDATORY prerequisite — load this skill BEFORE every `generate_diagram` tool call. NEVER call `generate_diagram` directly without loading this skill first. |
| [`figma-generate-library`](marketplace-plugins/figma/skills-figquery/figma-generate-library/SKILL.md) | Build or update a professional-grade design system in Figma from a codebase. Use when the user wants to create variables/tokens, build component libraries, create individual components with proper variant sets and variable bindings, set up... |
| [`figma-generative-plugins`](marketplace-plugins/figma/skills-figquery/figma-generative-plugins/SKILL.md) | **MANDATORY prerequisite** — load this skill before calling `create_generative_plugin` or `update_generative_plugin`. Use when the user asks to create, author, change, fix, or extend a reusable generative Figma plugin. |
| [`figma-implement-motion`](marketplace-plugins/figma/skills-figquery/figma-implement-motion/SKILL.md) | Translates Figma motion and animations into production-ready application code. Use when implementing animation/motion from a Figma design — user mentions "implement this motion", "add animation from Figma", "animate this component", provides a... |
| [`figma-shaders`](marketplace-plugins/figma/skills-figquery/figma-shaders/SKILL.md) | **MANDATORY prerequisite** — load this skill before calling `create_shader` or `update_shader`. Use when the user asks to create, author, change, fix, or iterate on a shader effect, shader fill, custom effect, custom fill, or procedural shader... |
| [`figma-spec`](marketplace-plugins/figma/skills-figquery/figma-spec/SKILL.md) | This skill is required to create, read, edit, review, or comment on Figma specs. You must read it when working on a PRD, brief, RFC or any kind of document in either a standalone Figma spec or a Figma spec embedded in a Figma Design or Figjam file. |
| [`figma-swiftui`](marketplace-plugins/figma/skills-figquery/figma-swiftui/SKILL.md) | SwiftUI ↔ Figma translation. Use whenever the user mentions Swift, SwiftUI, iOS, iPhone, or iPad — in EITHER direction — translating a Figma design into SwiftUI (design → code), or pushing SwiftUI views / screens / tokens back into a Figma file... |
| [`figma-use-figjam`](marketplace-plugins/figma/skills-figquery/figma-use-figjam/SKILL.md) | This skill helps agents use Figma's use_figma MCP tool in the FigJam context. Can be used alongside figma-use which has foundational context for using the use_figma tool. |
| [`figma-use-motion`](marketplace-plugins/figma/skills-figquery/figma-use-motion/SKILL.md) | Motion / animation context for the `use_figma` MCP tool — animating Figma nodes via manual keyframes, animation styles, easing, and timeline duration. |
| [`figma-use-slides`](marketplace-plugins/figma/skills-figquery/figma-use-slides/SKILL.md) | This skill helps agents use Figma's use_figma MCP tool in the Slides context. Can be used alongside figma-use which has foundational context for using the use_figma tool. |
| [`figma-use`](marketplace-plugins/figma/skills-figquery/figma-use/SKILL.md) | **MANDATORY prerequisite** — you MUST invoke this skill BEFORE every `use_figma` tool call. NEVER call `use_figma` directly without loading this skill first. Skipping it causes common, hard-to-debug failures. |
| [`figma-weave-workflows`](marketplace-plugins/figma/skills-figquery/figma-weave-workflows/SKILL.md) | Use BEFORE building, editing or wiring up a Figma Weave workflow graph or AI pipeline with the weave_* MCP tools. Carries the DAG, handle-typing, node-choice and wiring rules those tools assume. |
| [`figma-3d-transforms`](marketplace-plugins/figma/skills/figma-3d-transforms/SKILL.md) | Add or edit 3D transforms — depth, perspective, z-axis rotation, tilt, isometric, and parallax looks that flat 2D rotation cannot express. |
| [`figma-code-connect`](marketplace-plugins/figma/skills/figma-code-connect/SKILL.md) | Creates and maintains Figma Code Connect template files that map Figma components to code snippets. Use when the user mentions Code Connect, Figma component mapping, design-to-code translation, or asks to create/update .figma.ts or .figma.js files. |
| [`figma-code-workflows`](marketplace-plugins/figma/skills/figma-code-workflows/SKILL.md) | Use this skill to bring an existing local project, HTML file, or GitHub repo into Figma as code, or to pull GitHub updates into linked Figma code. |
| [`figma-create-new-file`](marketplace-plugins/figma/skills/figma-create-new-file/SKILL.md) | Always use this skill when the user wants to create a new Figma Design, FigJam, or Slides file. You MUST invoke this skill BEFORE every `create_new_file` tool call. |
| [`figma-design-to-code`](marketplace-plugins/figma/skills/figma-design-to-code/SKILL.md) | **MANDATORY prerequisite** — you MUST invoke this skill BEFORE calling the `get_design_context` Figma MCP tool. You MUST trigger this skill whenever the user wants to implement, build, port, or code up a Figma design as code. |
| [`figma-generate-design`](marketplace-plugins/figma/skills/figma-generate-design/SKILL.md) | Use this skill alongside figma-use when the task involves translating an application page, view, or multi-section layout into Figma. |
| [`figma-generate-diagram`](marketplace-plugins/figma/skills/figma-generate-diagram/SKILL.md) | MANDATORY prerequisite — load this skill BEFORE every `generate_diagram` tool call. NEVER call `generate_diagram` directly without loading this skill first. |
| [`figma-generate-library`](marketplace-plugins/figma/skills/figma-generate-library/SKILL.md) | Build or update a professional-grade design system in Figma from a codebase. Use when the user wants to create variables/tokens, build component libraries, create individual components with proper variant sets and variable bindings, set up... |
| [`figma-generative-plugins`](marketplace-plugins/figma/skills/figma-generative-plugins/SKILL.md) | **MANDATORY prerequisite** — load this skill before calling `create_generative_plugin` or `update_generative_plugin`. Use when the user asks to create, author, change, fix, or extend a reusable generative Figma plugin. |
| [`figma-implement-motion`](marketplace-plugins/figma/skills/figma-implement-motion/SKILL.md) | Translates Figma motion and animations into production-ready application code. Use when implementing animation/motion from a Figma design — user mentions "implement this motion", "add animation from Figma", "animate this component", provides a... |
| [`figma-shaders`](marketplace-plugins/figma/skills/figma-shaders/SKILL.md) | **MANDATORY prerequisite** — load this skill before calling `create_shader` or `update_shader`. Use when the user asks to create, author, change, fix, or iterate on a shader effect, shader fill, custom effect, custom fill, or procedural shader... |
| [`figma-spec`](marketplace-plugins/figma/skills/figma-spec/SKILL.md) | This skill is required to create, read, edit, review, or comment on Figma specs. You must read it when working on a PRD, brief, RFC or any kind of document in either a standalone Figma spec or a Figma spec embedded in a Figma Design or Figjam file. |
| [`figma-swiftui`](marketplace-plugins/figma/skills/figma-swiftui/SKILL.md) | SwiftUI ↔ Figma translation. Use whenever the user mentions Swift, SwiftUI, iOS, iPhone, or iPad — in EITHER direction — translating a Figma design into SwiftUI (design → code), or pushing SwiftUI views / screens / tokens back into a Figma file... |
| [`figma-use-figjam`](marketplace-plugins/figma/skills/figma-use-figjam/SKILL.md) | This skill helps agents use Figma's use_figma MCP tool in the FigJam context. Can be used alongside figma-use which has foundational context for using the use_figma tool. |
| [`figma-use-motion`](marketplace-plugins/figma/skills/figma-use-motion/SKILL.md) | Motion / animation context for the `use_figma` MCP tool — animating Figma nodes via manual keyframes, animation styles, easing, and timeline duration. |
| [`figma-use-slides`](marketplace-plugins/figma/skills/figma-use-slides/SKILL.md) | This skill helps agents use Figma's use_figma MCP tool in the Slides context. Can be used alongside figma-use which has foundational context for using the use_figma tool. |
| [`figma-use`](marketplace-plugins/figma/skills/figma-use/SKILL.md) | **MANDATORY prerequisite** — you MUST invoke this skill BEFORE every `use_figma` tool call. NEVER call `use_figma` directly without loading this skill first. Skipping it causes common, hard-to-debug failures. |
| [`figma-weave-workflows`](marketplace-plugins/figma/skills/figma-weave-workflows/SKILL.md) | Use BEFORE building, editing or wiring up a Figma Weave workflow graph or AI pipeline with the weave_* MCP tools. Carries the DAG, handle-typing, node-choice and wiring rules those tools assume. |
| [`generate-project-plan`](marketplace-plugins/figma/workflow-skills/generate-project-plan/SKILL.md) | Generate a FigJam project plan board from a PRD plus codebase context. Interactive flow: research → propose sections → per-section deep research → per-section content + block-shape proposal → create FigJam → skeleton → fill → diagrams → wrap. |
| [`video-interaction-mapper`](marketplace-plugins/figma/workflow-skills/video-interaction-mapper/SKILL.md) | This skill should be used when the user asks to analyze a UI screen recording and map interaction states into Figma. |

</details>

<details>
<summary><strong><code>firebase</code></strong> — 13 skills · Prototype, build & run modern apps that users love with Firebase's backend, AI, and operational infrastructure.</summary>

- **Marketplace ID:** `antigravity-plugins-official/plugin/firebase` (`v1.0.3-agy.d2375b50`)

| Skill | Description |
| --- | --- |
| [`extension-to-functions-codebase`](marketplace-plugins/firebase/skills/extension_to_functions_codebase/SKILL.md) | Skill for converting an installed Firebase Extension (or extension source) into a standalone Cloud Functions for Firebase codebase or publishable npm package, including V1 to V2 trigger upgrades, lifecycle hooks, and declarative security |
| [`firebase-ai-logic-basics`](marketplace-plugins/firebase/skills/firebase_ai_logic_basics/SKILL.md) | Official skill for integrating Firebase AI Logic (Gemini API) into web applications. Covers setup, multimodal inference, structured output, and security. |
| [`firebase-app-hosting-basics`](marketplace-plugins/firebase/skills/firebase_app_hosting_basics/SKILL.md) | Deploys and manages full-stack web applications (Next.js, Angular) with Server-Side Rendering (SSR) using Firebase App Hosting. |
| [`firebase-auth-basics`](marketplace-plugins/firebase/skills/firebase_auth_basics/SKILL.md) | Guide for setting up and using Firebase Authentication. Use this skill when the user's app requires user sign-in, user management, or secure data access using auth rules. |
| [`firebase-basics`](marketplace-plugins/firebase/skills/firebase_basics/SKILL.md) | Provides foundational Firebase CLI setup, CLI installation, version checks (`firebase-tools@latest --version`), CLI login (including --no-localhost), project creation, project selection (`firebase use`), and app config file downloads... |
| [`firebase-crashlytics`](marketplace-plugins/firebase/skills/firebase_crashlytics/SKILL.md) | Comprehensive guide for Firebase Crashlytics, including provisioning and SDK usage. Use this skill when the user needs help setting up Crashlytics, adding crash reporting, or using the Crashlytics SDK in their application. |
| [`firebase-data-connect`](marketplace-plugins/firebase/skills/firebase_data_connect_basics/SKILL.md) | Builds and deploys Firebase SQL Connect (aka Firebase Data Connect) backends with PostgreSQL securely. Use when designing schemas with tables and relations, writing authorized queries and mutations, configuring real-time data updates, or... |
| [`firebase-firestore`](marketplace-plugins/firebase/skills/firebase_firestore/SKILL.md) | Sets up, manages, queries, and configures Cloud Firestore databases (Standard/Enterprise edition), including data modeling, security rules, indexes, and SDK integrations (Web, Python, iOS, Android, Flutter). |
| [`firebase-hosting-basics`](marketplace-plugins/firebase/skills/firebase_hosting_basics/SKILL.md) | Deploys and configures classic Firebase Hosting for static websites, single-page apps (SPAs), and microservices. |
| [`firebase-remote-config-basics`](marketplace-plugins/firebase/skills/firebase_remote_config_basics/SKILL.md) | Manages Firebase Remote Config templates, feature flags, loading strategies, and SDKs (Android, iOS). Use when downloading/deploying remoteconfig JSON templates, managing version history/feature flags, setting in-app defaults... |
| [`firebase-security-rules-auditor`](marketplace-plugins/firebase/skills/firebase_security_rules_auditor/SKILL.md) | Audits Firebase (Firestore, Cloud Storage) security rules for vulnerabilities, privilege escalation, role bypasses, create vs update inconsistencies, resource exhaustion, type safety, size limits, and hasOnly ownership checks. |
| [`firestore-rules-creation`](marketplace-plugins/firebase/skills/firestore_rules_creation/SKILL.md) | Designs, authors, refactors, and hardens production-grade Cloud Firestore Security Rules (firestore.rules). IMPORTANT: If subagent delegation AND the firestore-rules-author subagent are available in your environment, delegate authoring... |
| [`xcode-project-setup`](marketplace-plugins/firebase/skills/xcode_project_setup/SKILL.md) | Safely modifies Xcode projects (.pbxproj) to add Swift Packages and link files. Use this skill whenever an iOS project needs dependencies installed (e.g. Firebase, Alamofire). |

</details>

<details>
<summary><strong><code>gcalendar</code></strong> — 1 skill · Check availability, schedule events, and RSVP.</summary>

- **Marketplace ID:** `antigravity-plugins-official/plugin/gcalendar` (`v0.0.11`)

| Skill | Description |
| --- | --- |
| [`gcalendar`](marketplace-plugins/gcalendar/skills/gcalendar/SKILL.md) | Read, create, and manage Google Calendar events. Use when the user shares a calendar.google.com URL, asks what is on their schedule, wants an event found, created, updated, deleted, or moved, wants to RSVP, wants free/busy or scheduling... |

</details>

<details>
<summary><strong><code>gdocs</code></strong> — 1 skill · Read, draft, and edit docs.</summary>

- **Marketplace ID:** `antigravity-plugins-official/plugin/gdocs` (`v0.0.12`)

| Skill | Description |
| --- | --- |
| [`gdocs`](marketplace-plugins/gdocs/skills/gdocs/SKILL.md) | Read, create, edit, and manage Google Docs. Use when the user shares a docs.google.com URL, asks to summarize or extract content from a doc, wants a doc drafted, edited, formatted, or commented on, wants tables, images, or smart chips inserted... |

</details>

<details>
<summary><strong><code>gdrive</code></strong> — 1 skill · Search, upload, download, and share files.</summary>

- **Marketplace ID:** `antigravity-plugins-official/plugin/gdrive` (`v0.0.13`)

| Skill | Description |
| --- | --- |
| [`gdrive`](marketplace-plugins/gdrive/skills/gdrive/SKILL.md) | Browse, search, and manage Google Drive files and folders. Use when the user shares a drive.google.com URL, asks what is in a folder, wants a file found, downloaded, uploaded, updated in place, moved, copied, or renamed, wants a Google file... |

</details>

<details>
<summary><strong><code>gemini-api</code></strong> — 6 skills · MCP · Build applications and shell workflows with the Gemini Interactions API, Decisions API, Live API, Embeddings and File Search RAG, Genie 4 interactive worlds, and Gemini API CLI, including text, image, video, speech, and music generation, managed agents, and real-time multimodal streaming.</summary>

- **Marketplace ID:** `antigravity-plugins-official/plugin/gemini-api` (`v2.16.0`)

| Skill | Description |
| --- | --- |
| [`gemini-api-cli`](marketplace-plugins/gemini-api/skills/gemini-api-cli/SKILL.md) | Call the Gemini API from the shell with gemini-api. Use for media generation (images, TTS, music, video), file and YouTube analysis, audio/video transcription, Deep Research, and sandboxed agents. |
| [`gemini-api-dev`](marketplace-plugins/gemini-api/skills/gemini-api-dev/SKILL.md) | Use this skill when writing code that calls the Gemini API for text generation, multi-turn chat, multimodal understanding, image generation, video generation, interactive world simulation (Genie 4), audio transcription (speech-to-text), speech... |
| [`gemini-embeddings-rag`](marketplace-plugins/gemini-api/skills/gemini-embeddings-rag/SKILL.md) | Use this skill when building retrieval-augmented generation (RAG) with the Gemini API: generating and searching embeddings, choosing a vector database, or using the managed File Search tool. |
| [`gemini-live-api-dev`](marketplace-plugins/gemini-api/skills/gemini-live-api-dev/SKILL.md) | Use this skill when building real-time, bidirectional audio/video streaming applications with Gemini Live 1 (gemini-live-1), Gemini Live Duplex 1 (gemini-live-duplex-1), and the Live Interactions API (WebRTC and WebSocket on v1beta), or... |
| [`gemini-omni-flash-api`](marketplace-plugins/gemini-api/skills/gemini-omni-flash-api/SKILL.md) | Use this skill for generative video editing, text-to-video, image- and video-referenced video generation, first-frame-to-video, first-and-last-frame transitions, and video extensions using Gemini Omni 1.2 Flash (gemini-omni-1.2-flash) via the... |
| [`genie-4-live-world`](marketplace-plugins/gemini-api/skills/genie-4-live-world/SKILL.md) | Use this skill when building real-time interactive world generation and simulation apps with Genie 4 (models/genie-4) over the Live Interactions API (interactions.connect via WebRTC or WebSocket), or migrating early-access raw WebRTC/WebSocket... |

</details>

<details>
<summary><strong><code>genomics</code></strong> — 18 skills · AlphaGenome and major genetics databases to analyze DNA variants, gene regulation, and links between genes and disease.</summary>

- **Marketplace ID:** `antigravity-plugins-official/plugin/genomics` (`v1.1.0`)

| Skill | Description |
| --- | --- |
| [`alphagenome-atlas-website-links`](marketplace-plugins/genomics/skills/alphagenome_atlas_website_links/SKILL.md) | Constructs deep-links and URLs for the AlphaGenome Atlas website. Supports generating single-variant exploration links (1-based VCF-style coordinates), genomic locus views (1-based closed chr:start-end), candidate summary tables, and... |
| [`alphagenome-model`](marketplace-plugins/genomics/skills/alphagenome_model/SKILL.md) | Use when running live DNA sequence predictions, variant or interval scoring, track plotting, in silico mutagenesis (ISM), single-cell expression conditioning, input-gradient attribution, or GENCODE/condition lookups in human (GRCh38) or mouse... |
| [`alphagenome-variant-impact-score`](marketplace-plugins/genomics/skills/alphagenome_variant_impact_score/SKILL.md) | Score, annotate, and analyze the functional impact of genetic variants using AlphaGenome Variant Impact (AVI) scores. |
| [`clinvar-database`](marketplace-plugins/genomics/skills/clinvar_database/SKILL.md) | Use when needing clinical significance, pathogenicity classifications (e.g., Pathogenic, Benign, VUS), clinical evidence rationales, or finding "hard positive" benchmark controls for human genomic variants. |
| [`credentials`](marketplace-plugins/genomics/skills/credentials/SKILL.md) | Instructions for handling API keys and credentials safely, verifying their presence, and prompting the user to add them if missing using a safe protocol. |
| [`dbsnp-database`](marketplace-plugins/genomics/skills/dbsnp_database/SKILL.md) | Use when you want to look up, map, and search for short genetic variants (SNPs, indels) in NCBI's dbSNP database. Resolves between rsIDs, genomic coordinates in VCF format, and HGVS strings. |
| [`embl-ebi-ols`](marketplace-plugins/genomics/skills/embl_ebi_ols/SKILL.md) | Query and search the EMBL-EBI Ontology Lookup Service (OLS) for biomedical ontology terms, definitions, and hierarchies across 250+ ontologies (e.g., GO, DOID, HP). |
| [`encode-ccres-database`](marketplace-plugins/genomics/skills/encode_ccres_database/SKILL.md) | Query the ENCODE Registry of cis-Regulatory Elements (cCREs) via the SCREEN GraphQL API, or make custom queries to the ENCODE Portal REST API for experiments and files (ChIP-seq peaks, etc.). |
| [`ensembl-database`](marketplace-plugins/genomics/skills/ensembl_database/SKILL.md) | Query the Ensembl database to resolve gene, transcript, and protein IDs, fetch genomic or protein sequences, retrieve gene structures (exons), and get variant consequence and effect predictions (VEP). |
| [`gnomad-database`](marketplace-plugins/genomics/skills/gnomad_database/SKILL.md) | Query the Genome Aggregation Database (gnomAD). Use when determining the rarity or allele frequency of specific genetic variants, retrieving gene constraint metrics (pLI, LOEUF) to assess loss-of-function intolerance, finding variants in a... |
| [`gtex-database`](marketplace-plugins/genomics/skills/gtex_database/SKILL.md) | Use when you want to retrieve quantitative RNA expression data and variant eQTL information from the GTEx (Genotype-Tissue Expression) Project across 54 non-diseased tissue sites. |
| [`jaspar-database`](marketplace-plugins/genomics/skills/jaspar_database/SKILL.md) | Query the JASPAR database for Transcription Factor (TF) binding profiles. Use when retrieving Position Frequency Matrices (PFMs) or Position Weight Matrices (PWMs) for specific TFs, resolving gene symbols to JASPAR Matrix IDs, or getting TF... |
| [`opentargets-database`](marketplace-plugins/genomics/skills/opentargets_database/SKILL.md) | Query Open Targets Platform for target-disease associations, drug target discovery, tractability/safety data, genetics/omics evidence, known drugs, for therapeutic target identification. |
| [`quickgo-database`](marketplace-plugins/genomics/skills/quickgo_database/SKILL.md) | Query the QuickGO and Evidence & Conclusion Ontology (ECO) REST API. Use this when you need to map genes to biological processes, molecular functions, or cellular components, find genes associated with a specific pathway/GO term, or explore the... |
| [`ucsc-conservation-and-tfbs`](marketplace-plugins/genomics/skills/ucsc_conservation_and_tfbs/SKILL.md) | Fetch Evolutionary Conservation scores (phyloP, phastCons) and Transcription Factor Binding Sites (TFBS) from the UCSC Genome Browser. |
| [`unibind-database`](marketplace-plugins/genomics/skills/unibind_database/SKILL.md) | Queries the UniBind database for experimentally validated transcription factor (TF) binding sites. Use when retrieving direct TF-DNA interaction datasets, downloading binding site coordinates (BED/FASTA) for local analysis, or listing available... |
| [`uv`](marketplace-plugins/genomics/skills/uv/SKILL.md) | Checks whether the uv Python package manager is installed and installs it if missing. Ensures uv is on PATH. Use when another skill requires uv as a prerequisite. |
| [`workflow-skill-creator`](marketplace-plugins/genomics/skills/workflow_skill_creator/SKILL.md) | Distills a completed user workflow or interaction into a reusable agent skill. Use when the user asks to turn their workflow, interaction, or multi-step process into a skill, or when they say "make this a skill", "create a skill from what we... |

</details>

<details>
<summary><strong><code>gmail</code></strong> — 1 skill · Search, read, draft, and send emails in Gmail.</summary>

- **Marketplace ID:** `antigravity-plugins-official/plugin/gmail` (`v0.0.10`)

| Skill | Description |
| --- | --- |
| [`gmail`](marketplace-plugins/gmail/skills/gmail/SKILL.md) | Read, search, send, and manage Gmail messages, drafts, labels, and emoji reactions using a Go CLI. Use when reading emails, searching inbox, sending messages, reacting to messages with emoji, managing drafts, forwarding, checking vacation... |

</details>

<details>
<summary><strong><code>granola</code></strong> — 0 skills · MCP · The AI notepad for meetings. Connect to your meeting history and use your conversation context to get things done.</summary>

- **Marketplace ID:** `antigravity-plugins-partners/plugin/granola` (`v1.0.0`)

| Skill | Description |
| --- | --- |

</details>

<details>
<summary><strong><code>gsheets</code></strong> — 1 skill · Read, write, and format spreadsheets.</summary>

- **Marketplace ID:** `antigravity-plugins-official/plugin/gsheets` (`v0.0.10`)

| Skill | Description |
| --- | --- |
| [`gsheets`](marketplace-plugins/gsheets/skills/gsheets/SKILL.md) | Read, write, format, and manage Google Sheets. Use when the user shares a sheets.google.com or docs.google.com/spreadsheets URL, asks to read or summarize spreadsheet data, wants cells written, formatted, sorted, merged, or validated, wants... |

</details>

<details>
<summary><strong><code>gslides</code></strong> — 1 skill · Read, edit, and export presentations.</summary>

- **Marketplace ID:** `antigravity-plugins-official/plugin/gslides` (`v0.0.11`)

| Skill | Description |
| --- | --- |
| [`gslides`](marketplace-plugins/gslides/skills/gslides/SKILL.md) | Read, create, and edit Google Slides presentations. Use when creating presentations, when the user shares a slides.google.com URL, asks to summarize or extract content from a deck, wants slides drafted or updated, or wants a presentation... |

</details>

<details>
<summary><strong><code>human-robot-interaction</code></strong> — 1 skill · Human-robot interaction (HRI) skills for expressive robot gestures, video-guided gesture imitation in MuJoCo, and social robotics workflows.</summary>

- **Marketplace ID:** `antigravity-plugins-official/plugin/human-robot-interaction` (`v0.2.0`)

| Skill | Description |
| --- | --- |
| [`gesture-refinement`](marketplace-plugins/human-robot-interaction/skills/gesture-refinement/SKILL.md) | Makes a MuJoCo robot imitate a person's gesture video, scored by a Gemini critic. Use only when given a human gesture video to imitate. Don't use for bring-up wave tests, manipulation, locomotion, RL or non-robot video. |

</details>

<details>
<summary><strong><code>mobbin</code></strong> — 4 skills · MCP · Give your AI agent 600,000+ real app screens, and the skills to use them. Includes the Mobbin MCP and a skill that redesigns your screen from patterns real apps ship, in your own design system, with the references behind every change.</summary>

- **Marketplace ID:** `antigravity-plugins-partners/plugin/mobbin` (`v1.5.0`)

| Skill | Description |
| --- | --- |
| [`best-practices`](marketplace-plugins/mobbin/skills/best-practices/SKILL.md) | Tells your agent what Mobbin can and can't do and how the Mobbin skills work together, so it picks the right one or says when Mobbin isn't the right tool. |
| [`plain-writing`](marketplace-plugins/mobbin/skills/plain-writing/SKILL.md) | Makes every report a Mobbin skill writes read like a person wrote it, in plain interface terms. Use only when a Mobbin skill writes prose for the user or asks for this skill by name; not for writing outside Mobbin skills. |
| [`redesign-screen`](marketplace-plugins/mobbin/skills/redesign-screen/SKILL.md) | Redesign any screen from patterns real apps ship. Share a screenshot, your code or a design file, and the skill finds how apps on Mobbin handle the same screen. |
| [`search`](marketplace-plugins/mobbin/skills/search/SKILL.md) | Gets better results from every Mobbin search, so the references match what you're working on. Use before every call to search_screens, search_flows or search_sections. |

</details>

<details>
<summary><strong><code>modern-web-guidance-plugin</code></strong> — 2 skills · Keep your coding agent up to date with the latest web best practices.</summary>

- **Marketplace ID:** `antigravity-plugins-official/plugin/modern-web-guidance-plugin` (`v1.0.5`)

| Skill | Description |
| --- | --- |
| [`chrome-extensions`](marketplace-plugins/modern-web-guidance-plugin/skills/chrome-extensions/SKILL.md) | Build and publish Chrome Extensions using Manifest V3 best practices. Use this skill whenever the user asks to create, modify, debug, or understand Chrome browser extensions, add-ons, or anything involving the Chrome Extensions API. |
| [`modern-web-guidance`](marketplace-plugins/modern-web-guidance-plugin/skills/modern-web-guidance/SKILL.md) | Search tool for modern web development best practices. MANDATORY: Execute FIRST for all HTML/CSS and clientside JS tasks. Do NOT skip — web APIs evolve rapidly and training weights contain obsolete patterns. |

</details>

<details>
<summary><strong><code>netlify</code></strong> — 48 skills · MCP · Build and deploy on Netlify: functions, edge functions, blobs, database, identity, forms, image CDN, caching, and AI Gateway, plus the Netlify MCP server.</summary>

- **Marketplace ID:** `antigravity-plugins-partners/plugin/netlify` (`v1.9.1`)

| Skill | Description |
| --- | --- |
| [`netlify-access-control`](marketplace-plugins/netlify/agent-plugin/skills/netlify-access-control/SKILL.md) | Picks the right Netlify site-protection layer and disambiguates the three unrelated "auth" concepts users conflate — app-user login (Netlify Identity), site-load gating (Password Protection / project visibility), and dashboard SAML SSO. |
| [`netlify-agent-runner`](marketplace-plugins/netlify/agent-plugin/skills/netlify-agent-runner/SKILL.md) | Run AI agent tasks remotely on Netlify using Claude, Codex, or Gemini. Use when the user wants to run an AI agent on their site, get a second opinion from another model, or delegate development tasks to run remotely against their repo. |
| [`netlify-ai-gateway`](marketplace-plugins/netlify/agent-plugin/skills/netlify-ai-gateway/SKILL.md) | Use Netlify AI Gateway to call OpenAI, Anthropic Claude, Google Gemini, Meta, TypeSafe (Jev), or OpenRouter-hosted models (xAI/DeepSeek/Mistral/Qwen) from Netlify Functions or Edge Functions without managing provider accounts or API keys. |
| [`netlify-blobs`](marketplace-plugins/netlify/agent-plugin/skills/netlify-blobs/SKILL.md) | Store and retrieve unstructured objects, files, and cache-like state on Netlify with the @netlify/blobs module. |
| [`netlify-caching`](marketplace-plugins/netlify/agent-plugin/skills/netlify-caching/SKILL.md) | Cache dynamic and static responses on Netlify's CDN from Functions, Edge Functions, Netlify Server, and proxies. |
| [`netlify-config`](marketplace-plugins/netlify/agent-plugin/skills/netlify-config/SKILL.md) | Configure Netlify builds and routing via netlify.toml, _redirects, and _headers. Use when setting a build command or publish directory, validating netlify.toml against its JSON schema, adding redirects/rewrites/proxies or an SPA fallback... |
| [`netlify-database`](marketplace-plugins/netlify/agent-plugin/skills/netlify-database/SKILL.md) | Use this skill whenever a Netlify project needs a Postgres database. It covers Netlify Database setup, queries from Functions or Edge Functions, schema changes through migrations in netlify/database/migrations, Drizzle ORM wiring, local dev... |
| [`netlify-deploy`](marketplace-plugins/netlify/agent-plugin/skills/netlify-deploy/SKILL.md) | Create, configure, and manage Netlify deploys from code — reach for this when setting up Git continuous deployment, running netlify deploy or netlify deploy --prod from the CLI, writing netlify.toml deploy contexts, adding a Deploy to Netlify... |
| [`netlify-edge-functions`](marketplace-plugins/netlify/agent-plugin/skills/netlify-edge-functions/SKILL.md) | Write, route, cache, and debug Netlify Edge Functions, the Deno-based TypeScript or JavaScript handlers in netlify/edge-functions that run at the network edge in front of static files and serverless functions. |
| [`netlify-forms`](marketplace-plugins/netlify/agent-plugin/skills/netlify-forms/SKILL.md) | Use this skill whenever a developer wants to add a contact form, signup form, file upload form, or any HTML form to a Netlify site without a backend, or asks why form submissions are missing, going to spam, or returning 404. |
| [`netlify-frameworks`](marketplace-plugins/netlify/agent-plugin/skills/netlify-frameworks/SKILL.md) | Deploy and configure web frameworks on Netlify — build settings and SSR/edge adapters plus local platform emulation and env vars. |
| [`netlify-functions`](marketplace-plugins/netlify/agent-plugin/skills/netlify-functions/SKILL.md) | Write, configure, and deploy Netlify serverless functions in TypeScript, JavaScript, or Go. Use this when adding an API endpoint or backend route, adding a contact form handler, wiring auth or Identity signup/login hooks, identifying which... |
| [`netlify-identity`](marketplace-plugins/netlify/agent-plugin/skills/netlify-identity/SKILL.md) | Add user authentication to a Netlify site with @netlify/identity, covering signup/login/logout, Google/GitHub/GitLab/Bitbucket OAuth, server-side getUser() checks, role-based access control, and Identity event functions. |
| [`netlify-image-cdn`](marketplace-plugins/netlify/agent-plugin/skills/netlify-image-cdn/SKILL.md) | Transform, resize, crop, and convert images on demand through Netlify Image CDN at the /.netlify/images endpoint. |
| [`netlify-mcp-servers`](marketplace-plugins/netlify/agent-plugin/skills/netlify-mcp-servers/SKILL.md) | Build, deploy, and secure Model Context Protocol (MCP) servers on Netlify. Use whenever the task involves creating an MCP server, exposing an app or API to AI agents as MCP tools, letting Claude / Cursor / Claude Code call a custom remote... |
| [`netlify-server`](marketplace-plugins/netlify/agent-plugin/skills/netlify-server/SKILL.md) | Build and deploy a long-lived Node.js backend on Netlify Server (Early Access) from netlify/server/index.ts. Use this skill whenever someone wants to run an Express, Fastify, Hono or Koa app on Netlify as it is, add a backend or REST/GraphQL... |
| [`netlify-access-control`](marketplace-plugins/netlify/codex/skills/netlify-access-control/SKILL.md) | Picks the right Netlify site-protection layer and disambiguates the three unrelated "auth" concepts users conflate — app-user login (Netlify Identity), site-load gating (Password Protection / project visibility), and dashboard SAML SSO. |
| [`netlify-agent-runner`](marketplace-plugins/netlify/codex/skills/netlify-agent-runner/SKILL.md) | Run AI agent tasks remotely on Netlify using Claude, Codex, or Gemini. Use when the user wants to run an AI agent on their site, get a second opinion from another model, or delegate development tasks to run remotely against their repo. |
| [`netlify-ai-gateway`](marketplace-plugins/netlify/codex/skills/netlify-ai-gateway/SKILL.md) | Use Netlify AI Gateway to call OpenAI, Anthropic Claude, Google Gemini, Meta, TypeSafe (Jev), or OpenRouter-hosted models (xAI/DeepSeek/Mistral/Qwen) from Netlify Functions or Edge Functions without managing provider accounts or API keys. |
| [`netlify-blobs`](marketplace-plugins/netlify/codex/skills/netlify-blobs/SKILL.md) | Store and retrieve unstructured objects, files, and cache-like state on Netlify with the @netlify/blobs module. |
| [`netlify-caching`](marketplace-plugins/netlify/codex/skills/netlify-caching/SKILL.md) | Cache dynamic and static responses on Netlify's CDN from Functions, Edge Functions, Netlify Server, and proxies. |
| [`netlify-config`](marketplace-plugins/netlify/codex/skills/netlify-config/SKILL.md) | Configure Netlify builds and routing via netlify.toml, _redirects, and _headers. Use when setting a build command or publish directory, validating netlify.toml against its JSON schema, adding redirects/rewrites/proxies or an SPA fallback... |
| [`netlify-database`](marketplace-plugins/netlify/codex/skills/netlify-database/SKILL.md) | Use this skill whenever a Netlify project needs a Postgres database. It covers Netlify Database setup, queries from Functions or Edge Functions, schema changes through migrations in netlify/database/migrations, Drizzle ORM wiring, local dev... |
| [`netlify-deploy`](marketplace-plugins/netlify/codex/skills/netlify-deploy/SKILL.md) | Create, configure, and manage Netlify deploys from code — reach for this when setting up Git continuous deployment, running netlify deploy or netlify deploy --prod from the CLI, writing netlify.toml deploy contexts, adding a Deploy to Netlify... |
| [`netlify-edge-functions`](marketplace-plugins/netlify/codex/skills/netlify-edge-functions/SKILL.md) | Write, route, cache, and debug Netlify Edge Functions, the Deno-based TypeScript or JavaScript handlers in netlify/edge-functions that run at the network edge in front of static files and serverless functions. |
| [`netlify-forms`](marketplace-plugins/netlify/codex/skills/netlify-forms/SKILL.md) | Use this skill whenever a developer wants to add a contact form, signup form, file upload form, or any HTML form to a Netlify site without a backend, or asks why form submissions are missing, going to spam, or returning 404. |
| [`netlify-frameworks`](marketplace-plugins/netlify/codex/skills/netlify-frameworks/SKILL.md) | Deploy and configure web frameworks on Netlify — build settings and SSR/edge adapters plus local platform emulation and env vars. |
| [`netlify-functions`](marketplace-plugins/netlify/codex/skills/netlify-functions/SKILL.md) | Write, configure, and deploy Netlify serverless functions in TypeScript, JavaScript, or Go. Use this when adding an API endpoint or backend route, adding a contact form handler, wiring auth or Identity signup/login hooks, identifying which... |
| [`netlify-identity`](marketplace-plugins/netlify/codex/skills/netlify-identity/SKILL.md) | Add user authentication to a Netlify site with @netlify/identity, covering signup/login/logout, Google/GitHub/GitLab/Bitbucket OAuth, server-side getUser() checks, role-based access control, and Identity event functions. |
| [`netlify-image-cdn`](marketplace-plugins/netlify/codex/skills/netlify-image-cdn/SKILL.md) | Transform, resize, crop, and convert images on demand through Netlify Image CDN at the /.netlify/images endpoint. |
| [`netlify-mcp-servers`](marketplace-plugins/netlify/codex/skills/netlify-mcp-servers/SKILL.md) | Build, deploy, and secure Model Context Protocol (MCP) servers on Netlify. Use whenever the task involves creating an MCP server, exposing an app or API to AI agents as MCP tools, letting Claude / Cursor / Claude Code call a custom remote... |
| [`netlify-server`](marketplace-plugins/netlify/codex/skills/netlify-server/SKILL.md) | Build and deploy a long-lived Node.js backend on Netlify Server (Early Access) from netlify/server/index.ts. Use this skill whenever someone wants to run an Express, Fastify, Hono or Koa app on Netlify as it is, add a backend or REST/GraphQL... |
| [`netlify-access-control`](marketplace-plugins/netlify/skills/netlify-access-control/SKILL.md) | Picks the right Netlify site-protection layer and disambiguates the three unrelated "auth" concepts users conflate — app-user login (Netlify Identity), site-load gating (Password Protection / project visibility), and dashboard SAML SSO. |
| [`netlify-agent-runner`](marketplace-plugins/netlify/skills/netlify-agent-runner/SKILL.md) | Run AI agent tasks remotely on Netlify using Claude, Codex, or Gemini. Use when the user wants to run an AI agent on their site, get a second opinion from another model, or delegate development tasks to run remotely against their repo. |
| [`netlify-ai-gateway`](marketplace-plugins/netlify/skills/netlify-ai-gateway/SKILL.md) | Use Netlify AI Gateway to call OpenAI, Anthropic Claude, Google Gemini, Meta, TypeSafe (Jev), or OpenRouter-hosted models (xAI/DeepSeek/Mistral/Qwen) from Netlify Functions or Edge Functions without managing provider accounts or API keys. |
| [`netlify-blobs`](marketplace-plugins/netlify/skills/netlify-blobs/SKILL.md) | Store and retrieve unstructured objects, files, and cache-like state on Netlify with the @netlify/blobs module. |
| [`netlify-caching`](marketplace-plugins/netlify/skills/netlify-caching/SKILL.md) | Cache dynamic and static responses on Netlify's CDN from Functions, Edge Functions, Netlify Server, and proxies. |
| [`netlify-config`](marketplace-plugins/netlify/skills/netlify-config/SKILL.md) | Configure Netlify builds and routing via netlify.toml, _redirects, and _headers. Use when setting a build command or publish directory, validating netlify.toml against its JSON schema, adding redirects/rewrites/proxies or an SPA fallback... |
| [`netlify-database`](marketplace-plugins/netlify/skills/netlify-database/SKILL.md) | Use this skill whenever a Netlify project needs a Postgres database. It covers Netlify Database setup, queries from Functions or Edge Functions, schema changes through migrations in netlify/database/migrations, Drizzle ORM wiring, local dev... |
| [`netlify-deploy`](marketplace-plugins/netlify/skills/netlify-deploy/SKILL.md) | Create, configure, and manage Netlify deploys from code — reach for this when setting up Git continuous deployment, running netlify deploy or netlify deploy --prod from the CLI, writing netlify.toml deploy contexts, adding a Deploy to Netlify... |
| [`netlify-edge-functions`](marketplace-plugins/netlify/skills/netlify-edge-functions/SKILL.md) | Write, route, cache, and debug Netlify Edge Functions, the Deno-based TypeScript or JavaScript handlers in netlify/edge-functions that run at the network edge in front of static files and serverless functions. |
| [`netlify-forms`](marketplace-plugins/netlify/skills/netlify-forms/SKILL.md) | Use this skill whenever a developer wants to add a contact form, signup form, file upload form, or any HTML form to a Netlify site without a backend, or asks why form submissions are missing, going to spam, or returning 404. |
| [`netlify-frameworks`](marketplace-plugins/netlify/skills/netlify-frameworks/SKILL.md) | Deploy and configure web frameworks on Netlify — build settings and SSR/edge adapters plus local platform emulation and env vars. |
| [`netlify-functions`](marketplace-plugins/netlify/skills/netlify-functions/SKILL.md) | Write, configure, and deploy Netlify serverless functions in TypeScript, JavaScript, or Go. Use this when adding an API endpoint or backend route, adding a contact form handler, wiring auth or Identity signup/login hooks, identifying which... |
| [`netlify-identity`](marketplace-plugins/netlify/skills/netlify-identity/SKILL.md) | Add user authentication to a Netlify site with @netlify/identity, covering signup/login/logout, Google/GitHub/GitLab/Bitbucket OAuth, server-side getUser() checks, role-based access control, and Identity event functions. |
| [`netlify-image-cdn`](marketplace-plugins/netlify/skills/netlify-image-cdn/SKILL.md) | Transform, resize, crop, and convert images on demand through Netlify Image CDN at the /.netlify/images endpoint. |
| [`netlify-mcp-servers`](marketplace-plugins/netlify/skills/netlify-mcp-servers/SKILL.md) | Build, deploy, and secure Model Context Protocol (MCP) servers on Netlify. Use whenever the task involves creating an MCP server, exposing an app or API to AI agents as MCP tools, letting Claude / Cursor / Claude Code call a custom remote... |
| [`netlify-server`](marketplace-plugins/netlify/skills/netlify-server/SKILL.md) | Build and deploy a long-lived Node.js backend on Netlify Server (Early Access) from netlify/server/index.ts. Use this skill whenever someone wants to run an Express, Fastify, Hono or Koa app on Netlify as it is, add a backend or REST/GraphQL... |

</details>

<details>
<summary><strong><code>robotics-hardware-design</code></strong> — 2 skills · Design, verify, and build 3D-printable robot tools, fixtures, scenes, and articulated desktop robots in MuJoCo with fail-early checks and hobbyist build packs.</summary>

- **Marketplace ID:** `antigravity-plugins-official/plugin/robotics-hardware-design` (`v0.2.0`)

| Skill | Description |
| --- | --- |
| [`hardware-skill-codesign`](marketplace-plugins/robotics-hardware-design/skills/hardware-skill-codesign/SKILL.md) | Co-designs 3D-printable robot tools, jigs, fixtures, and articulated desktop robots with manipulation skills, dual-source electrical/BOM checks, modular swappable parts, fail-early photo/coupon/multimeter gates, and IKEA-simple hobbyist build... |
| [`printable-cad-to-mujoco`](marketplace-plugins/robotics-hardware-design/skills/printable-cad-to-mujoco/SKILL.md) | Bridges 3D-printable CAD parts (build123d or binary STL) to physics-ready MuJoCo MJCF assets and ManipulationAssetBundle manifests with FDM printability checks, concave convex-hull decomposition, and cavity clearance probes... |

</details>

<details>
<summary><strong><code>robotics-overview</code></strong> — 2 skills · Overview and routing guide for the Antigravity Robotics plugin suite and companion CAD and Simulation plugin, plus a skill for packaging and sharing robotics demos.</summary>

- **Marketplace ID:** `antigravity-plugins-official/plugin/robotics-overview` (`v0.2.0`)

| Skill | Description |
| --- | --- |
| [`robotics-overview`](marketplace-plugins/robotics-overview/skills/robotics-overview/SKILL.md) | Overview and routing guide for the Antigravity Robotics plugin suite and CAD and Simulation plugin. Use when the user asks what robotics plugins exist, which robotics plugin to install for a task, or runs /robotics-overview. |
| [`share-example`](marketplace-plugins/robotics-overview/skills/share-example/SKILL.md) | Packages a real-robot or simulation demo (compact transcript.jsonl, final files, videos under 10 MB) into a scrubbed bundle with a pre-filled Show and tell GitHub Discussions URL. Use only when sharing a robotics example to GitHub Discussions. |

</details>

<details>
<summary><strong><code>robotics-planning-and-control</code></strong> — 13 skills · Bring up, calibrate, perceive, plan, and control real and simulated robots: 3D localization, IK, collision-free motion planning, visual servoing, pick-and-place, live REPL, and safety rules.</summary>

- **Marketplace ID:** `antigravity-plugins-official/plugin/robotics-planning-and-control` (`v0.2.0`)

| Skill | Description |
| --- | --- |
| [`charuco-calibration`](marketplace-plugins/robotics-planning-and-control/skills/charuco-calibration/SKILL.md) | Calibrates robot workcells (intrinsics, eye-in-hand and world extrinsics, table plane, latency, and joint offsets) from one printed ChArUco sheet. Use only when the user asks for ChArUco or printed-board robot/camera calibration. |
| [`fr3-duo-control`](marketplace-plugins/robotics-planning-and-control/skills/fr3-duo-control/SKILL.md) | Franka Duo robot only (Franka Research 3 / FR3 Duo dual-arm cell with Robotiq 2F-85 grippers, ZED Mini and RealSense D405 cameras). Brings up, calibrates, homes, and controls it via pylibfranka on hardware or in MuJoCo sim. |
| [`i2rt-yam-bringup`](marketplace-plugins/robotics-planning-and-control/skills/i2rt-yam-bringup/SKILL.md) | Checks and installs the I2RT YAM SDK (i2rt), configures Linux socketcan or macOS/Windows gs_usb CAN bringup for I2RT YAM robot arms, and provides a wave smoke test (wave.py). |
| [`i2rt-yam-ik`](marketplace-plugins/robotics-planning-and-control/skills/i2rt-yam-ik/SKILL.md) | Solves 6-DOF inverse kinematics for the I2RT YAM and YAM Pro robot arm using Mink + DAQP on combined YAM + gripper MJCF. Use only when computing joint targets or local Cartesian moves on an I2RT YAM or YAM Pro robot arm. |
| [`iteration`](marketplace-plugins/robotics-planning-and-control/skills/iteration/SKILL.md) | Staged execution and video-based debugging workflow for physical or MuJoCo simulated robots: splitting a robot manipulation task into stages, testing each stage with one script, reviewing rollout videos, and verifying physical completion after... |
| [`motion-planning`](marketplace-plugins/robotics-planning-and-control/skills/motion-planning/SKILL.md) | Plans collision-free 6-DoF grasped-object paths, coupled robot arm+object joint trajectories, and Cartesian contact strokes for manipulation arms (SO-101, I2RT YAM, ALOHA, or MuJoCo robots) with stereo triangulation, clearance diagnostics, and... |
| [`pick-and-place`](marketplace-plugins/robotics-planning-and-control/skills/pick-and-place/SKILL.md) | Cross-embodiment robotic pick-and-place guide and gripper/wrist helpers for grasping, moving, rotating, stacking, binning, or placing objects in simulation or on hardware. Use when authoring or debugging robotic manipulation tasks. |
| [`rgb-object-localization`](marketplace-plugins/robotics-planning-and-control/skills/rgb-object-localization/SKILL.md) | Localizes metric 3D object coordinates and principal orientation axes of manipulation targets for robot arms (SO-101, I2RT YAM, ALOHA, or MuJoCo tabletop scenes) from RGB-only workspace cameras using gemini-4-hydrogen (or VLM + segmentation... |
| [`robot-repl`](marketplace-plugins/robotics-planning-and-control/skills/robot-repl/SKILL.md) | Persistent live Python REPL daemon for perceive-nudge robot control, live camera snaps, and safe park-before-close teardown. Use by default when driving physical or simulated robots (interactive or pre-script probing). |
| [`so101-bringup`](marketplace-plugins/robotics-planning-and-control/skills/so101-bringup/SKILL.md) | Guides physical SO-101 6-DOF robot arm bring-up (LeRobot and MuJoCo Playground compatible) from environment setup through Hello World wave: environment check with lightweight Feetech SDK fallback (Stage 0), arm discovery and STS3215 joint... |
| [`visual-servoing`](marketplace-plugins/robotics-planning-and-control/skills/visual-servoing/SKILL.md) | Aligns an eye-in-hand physical or simulated robot arm end-effector (SO-101, I2RT YAM, or MuJoCo robot grippers) and grasp orientation to sub-millimeter precision using robot IBVS (analytical hover-plane ray alignment or CPU OpenCV... |
| [`workspace-calibration`](marketplace-plugins/robotics-planning-and-control/skills/workspace-calibration/SKILL.md) | Lazy cross-session robot workspace calibration (.robot_calibration.json) and tested helpers for surface-height probing, wrist hand-eye checks or local Jacobians, camera staleness, and on-demand interactive 3D fixed-camera PnP. |
| [`xlerobot-bringup`](marketplace-plugins/robotics-planning-and-control/skills/xlerobot-bringup/SKILL.md) | Guides physical XLeRobot (dual SO-101 arms, optional 2-DOF pan/tilt head, and optional mobile wheel base) bring-up: Feetech SDK check, dual-bus Left/Right and module discovery, 3-step calibration, optional camera discovery and wrist-camera... |

</details>

<details>
<summary><strong><code>robotics-simulation</code></strong> — 17 skills · Build and inspect live MuJoCo Studio simulations, author and audit 3D assets in Blender, run system identification, train GPU RL policies, and stress-test sim-to-real controllers.</summary>

- **Marketplace ID:** `antigravity-plugins-official/plugin/robotics-simulation` (`v0.2.0`)

| Skill | Description |
| --- | --- |
| [`mujoco-accelerated`](marketplace-plugins/robotics-simulation/skills/accelerated/SKILL.md) | MuJoCo GPU and TPU batch simulation with MJX (mujoco.mjx in JAX) and MJWarp (mujoco_warp in CUDA): parallel rollouts (jax.vmap), trajectory scan (jax.lax.scan), differentiability, device memory (put_model, put_data), static contact sizing... |
| [`blender-creation`](marketplace-plugins/robotics-simulation/skills/blender-creation/SKILL.md) | Creates physically calibrated, articulated, PBR-textured 3D MuJoCo assets (MJCF model.xml, .mjz, mjSpec) from scratch using headless Blender (bpy, bmesh, blender_mesh_utils, asset_build_utils), convex collision synthesis, 10-scenario auditing... |
| [`mujoco-gui`](marketplace-plugins/robotics-simulation/skills/gui/SKILL.md) | Dear ImGui and ImPlot user interface design for MuJoCo Studio and MuJoCo viewer plugins (C++ ux/ components and Python ViewerPlugin build_gui panels): immediate-mode layout, Tables API alignment, tooltip formatting, usability and interaction... |
| [`mujoco-audit`](marketplace-plugins/robotics-simulation/skills/mujoco-audit/SKILL.md) | Audits, validates, and remediates MuJoCo 3D assets (MJCF model.xml, .mjz archives, or mjSpec models) using the 7-point static/PBR/mesh hygiene checker (--static_only), the 10-scenario physical test suite (audit_scenarios.py with --scenarios and... |
| [`mujoco-playground-rl`](marketplace-plugins/robotics-simulation/skills/mujoco-playground-rl/SKILL.md) | Authors, inspects in Studio, audits, trains, monitors in TensorBoard, and deploys GPU-accelerated locomotion, dexterous, and vision RL tasks on MuJoCo Playground and Menagerie robots with PyTorch/Warp reaf-sim flat_scene and RSL-RL. |
| [`mujoco-playground`](marketplace-plugins/robotics-simulation/skills/mujoco-playground/SKILL.md) | Runs and zero-shot transfers robot controllers across MuJoCo Playground sim and physical SO-101 or I2RT YAM DeviceLayers (plus sim G1 and Trossen WXAI) via PlaygroundSim2Real and setup_scene(spec), composing Studio, perception, IK... |
| [`mujoco-showcase-shot`](marketplace-plugins/robotics-simulation/skills/mujoco-showcase-shot/SKILL.md) | Renders a studio-lit 360-degree turntable showcase video (.mp4) and keyframe sheet for a MuJoCo asset (MJCF model.xml, .mjz, or mjSpec/MjModel) using MuJoCo's Filament PBR renderer (mjrf), sweeping articulated joints, pulsing collision geoms... |
| [`mujoco-studio-sidecar`](marketplace-plugins/robotics-simulation/skills/mujoco-studio-sidecar/SKILL.md) | Runs the MuJoCo Studio Web sidecar (studiod daemon) to stream a live, hot-reloading MuJoCo simulation into the Antigravity aux pane. |
| [`mujoco-parity`](marketplace-plugins/robotics-simulation/skills/parity/SKILL.md) | Cross-engine physics parity comparison between MuJoCo (CPU, float64) and accelerated backends (MJWarp CUDA, MJX JAX, float32): stage-by-stage mj_forward vs mjw.forward isolation, normalized tolerances, stiff affine actuator and ill-conditioned... |
| [`mujoco-python`](marketplace-plugins/robotics-simulation/skills/python/SKILL.md) | MuJoCo Python (`import mujoco`) simulation lifecycle (MjSpec, MjModel, MjData), stepping (mj_step, mj_step1, mj_step2, mj_forward), named access (data.body, model.geom), bind(), multi-threaded CPU batch simulation (mujoco.batch.Batch... |
| [`mujoco-rendering`](marketplace-plugins/robotics-simulation/skills/rendering/SKILL.md) | MuJoCo offscreen image rendering using mujoco.Renderer in Python and the MuJoCo C/C++ rendering pipeline (mjrContext, mjvScene, mjr_render, mjr_readPixels): RGB, metric depth maps, segmentation masks (mjtObj), MJCF offwidth/offheight... |
| [`sim2real-gauntlet`](marketplace-plugins/robotics-simulation/skills/sim2real-gauntlet/SKILL.md) | Verifies a robot manipulation controller in MuJoCo simulation (robosim_gauntlet) across perturbation tiers T0-T4 with .mcap logging, physical safety grading, and paired Common Random Numbers before real-robot deployment. |
| [`sim2real-iteration`](marketplace-plugins/robotics-simulation/skills/sim2real-iteration/SKILL.md) | Guides disciplined MuJoCo robotics sim-to-real controller iteration using robosim_gauntlet verification, preflight scene/goal audits, deterministic episode forking, paired Common Random Numbers, and adversarial robotics critic reviews. |
| [`mujoco-spec-editing`](marketplace-plugins/robotics-simulation/skills/spec_editing/SKILL.md) | MuJoCo procedural model authoring, editing, and tuning with MjSpec (`mujoco.MjSpec` in Python and `mjSpec` in C++): bodies, geoms, joints, sites, cameras, sub-model attachment with prefix namespaces, actuators (position servos, motors, velocity... |
| [`mujoco-studio`](marketplace-plugins/robotics-simulation/skills/studio/SKILL.md) | Builds and launches interactive MuJoCo Studio viewers and plugins in Python and C++, covering decoupled sim/viewer threads, Snapshot and Event messaging, lifecycle events, WebViewer browser streaming, and Python hot reload. |
| [`sysid-excitation`](marketplace-plugins/robotics-simulation/skills/sysid-excitation/SKILL.md) | Generates safe rest-to-rest SysID excitation, records telemetry, and fits MuJoCo dynamics with mujoco.sysid (FR3 Duo, Trossen WXAI, YAM / YAM Pro, or custom arms). |
| [`task-studio`](marketplace-plugins/robotics-simulation/skills/task-studio/SKILL.md) | Author, verify, and inspect declarative MuJoCo tasks in MuJoCo Studio using composable plugins (TaskStudioSimPlugin, TaskStudioViewerPlugin) and verify_task.py: live 0-100% predicate progress, 3D tolerance boxes and accepted-pose ghosts... |

</details>

<details>
<summary><strong><code>science-overview</code></strong> — 1 skill · Antigravity for science highlights, and an overview of the main science plugins.</summary>

- **Marketplace ID:** `antigravity-plugins-official/plugin/science-overview` (`v1.0.2`)

| Skill | Description |
| --- | --- |
| [`science-overview`](marketplace-plugins/science-overview/skills/science_overview/SKILL.md) | Antigravity for science highlights and an overview of the main science plugins. Use when the user asks what's new in Antigravity for science, about science launches, announcements or highlights, or runs /science-overview (which gives an... |

</details>

<details>
<summary><strong><code>scientific-literature</code></strong> — 19 skills · MCP · Search, synthesize, and review scientific literature, clinical trials, and preprints.</summary>

- **Marketplace ID:** `antigravity-plugins-official/plugin/scientific-literature` (`v1.1.0`)

| Skill | Description |
| --- | --- |
| [`citation-check-viewer`](marketplace-plugins/scientific-literature/skills/citation_check_viewer/SKILL.md) | Interactive scientific citations diagnostics and reference auditing viewer. Renders bibliography metadata verification, claim-level fact-checking results, and manuscript PDF evidence highlights from citation audit outputs. |
| [`citation-checker`](marketplace-plugins/scientific-literature/skills/citation_checker/SKILL.md) | Audits scientific bibliographies and fact-checks attributed claims against cited papers. Extracts references and attributed claims from manuscripts or standalone reference lists, verifies reference metadata via CrossRef/OpenAlex and web search... |
| [`clinical-trials-database`](marketplace-plugins/scientific-literature/skills/clinical_trials_database/SKILL.md) | Query ClinicalTrials.gov via APIv2. Use when you want to search for trials by condition, drug, location, status, or phase; retrieve trial details by NCT ID; check eligibility/inclusion criteria; count trials across conditions or time periods... |
| [`credentials`](marketplace-plugins/scientific-literature/skills/credentials/SKILL.md) | Instructions for handling API keys and credentials safely, verifying their presence, and prompting the user to add them if missing using a safe protocol. |
| [`curated-dataset-viewer`](marketplace-plugins/scientific-literature/skills/curated_dataset_viewer/SKILL.md) | Displays curated scientific datasets as an interactive table with source evidence quotes, pipeline progress, and source paper links. Supports filtering, sorting, and CSV or Excel (.xlsx) export. |
| [`dataset-curator`](marketplace-plugins/scientific-literature/skills/dataset_curator/SKILL.md) | Extracts structured data points, measurements, and annotations from scientific literature into strict JSON schemas, with scalable delegation patterns for multi-paper collections. |
| [`literature-search-arxiv`](marketplace-plugins/scientific-literature/skills/literature_search_arxiv/SKILL.md) | Search for scientific papers, preprints, and publications on arXiv. Extract metadata, abstracts, and download full-text PDFs or HTML versions of papers. Use when the user asks to find research papers, literature, or specific arXiv IDs. |
| [`literature-search-biorxiv`](marketplace-plugins/scientific-literature/skills/literature_search_biorxiv/SKILL.md) | Browse and filter life sciences, biology, and medical preprints from bioRxiv and medRxiv. Supports fetching paper metadata by DOI, and browsing by date range with category and keyword filters. |
| [`literature-search-europepmc`](marketplace-plugins/scientific-literature/skills/literature_search_europepmc/SKILL.md) | Search Europe PMC for scientific literature and download open-access full texts and PDFs. Retrieve full-text XML/plain text by PMCID, get citation lists and bibliography. |
| [`literature-search-openalex`](marketplace-plugins/scientific-literature/skills/literature_search_openalex/SKILL.md) | Query the OpenAlex scholarly database for research papers, authors, institutions, topics, sources, publishers, funders, geo-locations, and keywords. |
| [`map-ncbi-taxonomy`](marketplace-plugins/scientific-literature/skills/map_ncbi_taxonomy/SKILL.md) | Use when you need to map a free text species name to a clear scientific term (NCBI taxonomy id). |
| [`map-uberon`](marketplace-plugins/scientific-literature/skills/map_uberon/SKILL.md) | Use when you need to map a free text anatomical location or cell type to a clear scientific term. |
| [`openfda-database`](marketplace-plugins/scientific-literature/skills/openfda_database/SKILL.md) | Query, search, and download data from the openFDA API for drugs, devices, foods, tobacco, cosmetics, animal and veterinary products, substances, and transparency data. |
| [`paper-finder`](marketplace-plugins/scientific-literature/skills/paper_finder/SKILL.md) | Use when downloading academic papers / literature (as pdfs, xmls, tex, txt, figures, or supplements). Do NOT use for paper search or querying paper metadata without downloading. |
| [`paper-processing`](marketplace-plugins/scientific-literature/skills/paper_processing/SKILL.md) | Use when decomposing downloaded academic paper directories, PDFs, or supplementary files (.xlsx, .xls, .csv, .tsv, .docx, .doc, .zip) into structured text segments, high-resolution figure images, tabular schemas, and bounding-box coordinates... |
| [`predictingthepast`](marketplace-plugins/scientific-literature/skills/predictingthepast/SKILL.md) | Ancient text restoration, attribution, dating, contextualization, and embedding via Aeneas (Latin) / Ithaca (Ancient Greek). |
| [`pubmed-database`](marketplace-plugins/scientific-literature/skills/pubmed_database/SKILL.md) | Search PubMed for scientific literature, including published clinical trials. Fetch abstracts and full text. Link published research to biological databases (gene, protein, nucleotide, PubChem) to discover associations between papers and... |
| [`uv`](marketplace-plugins/scientific-literature/skills/uv/SKILL.md) | Checks whether the uv Python package manager is installed and installs it if missing. Ensures uv is on PATH. Use when another skill requires uv as a prerequisite. |
| [`workflow-skill-creator`](marketplace-plugins/scientific-literature/skills/workflow_skill_creator/SKILL.md) | Distills a completed user workflow or interaction into a reusable agent skill. Use when the user asks to turn their workflow, interaction, or multi-step process into a skill, or when they say "make this a skill", "create a skill from what we... |

</details>

<details>
<summary><strong><code>spacefast</code></strong> — 53 skills · MCP · Turn an idea into a website, dashboard, report, or small web tool you can share. Build it in chat or bring your own work, and publish it with Spacefast.</summary>

- **Marketplace ID:** `antigravity-plugins-partners/plugin/spacefast` (`v0.10.0`)

| Skill | Description |
| --- | --- |
| [`apply-design-system`](marketplace-plugins/spacefast/claude-code/skills/apply-design-system/SKILL.md) | Apply a Spacefast team's saved design system to a new build or an explicitly requested source edit. Use its standards and brand assets in the real project, then verify the result. |
| [`build-website`](marketplace-plugins/spacefast/claude-code/skills/build-website/SKILL.md) | Create and publish a new Spacefast website from a brief, such as a landing page, portfolio, report, or dashboard. Use when the user wants a new site. For an existing Space, use edit-space. |
| [`custom-domain`](marketplace-plugins/spacefast/claude-code/skills/custom-domain/SKILL.md) | Find, check, and register domains through Spacefast forms. Connect a domain the user owns to a Space, check DNS and HTTPS, or move its website to Spacefast. Preserve the existing site until the new destination works. |
| [`edit-space`](marketplace-plugins/spacefast/claude-code/skills/edit-space/SKILL.md) | Change the content, design, or source files of an existing Spacefast Space and apply visual review notes. Use for page text, styles, layout, or file edits. Do not use for unrelated local editing. |
| [`fix-deployment`](marketplace-plugins/spacefast/claude-code/skills/fix-deployment/SKILL.md) | Diagnose a failed Spacefast build, publish, or live page. Apply a fix supported by logs, or restore a known-good version when requested. Use when a deployment fails, stalls, or breaks existing behavior. |
| [`import-design-system`](marketplace-plugins/spacefast/claude-code/skills/import-design-system/SKILL.md) | Save branding, design tokens, component standards, writing guidelines, and asset references from user-provided material into a Spacefast team's design system. |
| [`moderate-show-and-tell`](marketplace-plugins/spacefast/claude-code/skills/moderate-show-and-tell/SKILL.md) | Review Show & Tell submissions as an authorized moderator. Edit, approve, decline, or unlist entries. |
| [`setup`](marketplace-plugins/spacefast/claude-code/skills/setup/SKILL.md) | Check the Spacefast connection and continue the user's task. Ask one short question when they have not said what they want to do. |
| [`share-space`](marketplace-plugins/spacefast/claude-code/skills/share-space/SKILL.md) | Change who can access a Spacefast Space or path. Use to make it public, keep it private, invite specific people, or create or revoke a share link. Publishing content is a separate task. |
| [`show-and-tell`](marketplace-plugins/spacefast/claude-code/skills/show-and-tell/SKILL.md) | Submit a public Space to Show & Tell, read feedback, withdraw an entry, or browse approved work. |
| [`spacefast`](marketplace-plugins/spacefast/claude-code/skills/spacefast/SKILL.md) | Publish an existing website, app, report, or other artifact to Spacefast and verify its live link. Also use to read or manage team Memories and inspect team Skills. For changes to an existing Space's content or design, use edit-space. |
| [`update-design`](marketplace-plugins/spacefast/claude-code/skills/update-design/SKILL.md) | Bring a named existing Spacefast Space or linked project into alignment with the team's current saved design system. Update affected source and assets, verify the result, and follow the request's deployment intent. |
| [`verify-design-system`](marketplace-plugins/spacefast/claude-code/skills/verify-design-system/SKILL.md) | Check a Spacefast source build or preview against its saved team design system, including visual and editorial results. Report deviations and fix them when the task includes corrections. |
| [`apply-design-system`](marketplace-plugins/spacefast/codex/skills/apply-design-system/SKILL.md) | Apply a Spacefast team's saved design system to a new build or an explicitly requested source edit. Use its standards and brand assets in the real project, then verify the result. |
| [`build-website`](marketplace-plugins/spacefast/codex/skills/build-website/SKILL.md) | Create and publish a new Spacefast website from a brief, such as a landing page, portfolio, report, or dashboard. Use when the user wants a new site. For an existing Space, use edit-space. |
| [`custom-domain`](marketplace-plugins/spacefast/codex/skills/custom-domain/SKILL.md) | Find, check, and register domains through Spacefast forms. Connect a domain the user owns to a Space, check DNS and HTTPS, or move its website to Spacefast. Preserve the existing site until the new destination works. |
| [`edit-space`](marketplace-plugins/spacefast/codex/skills/edit-space/SKILL.md) | Change the content, design, or source files of an existing Spacefast Space and apply visual review notes. Use for page text, styles, layout, or file edits. Do not use for unrelated local editing. |
| [`fix-deployment`](marketplace-plugins/spacefast/codex/skills/fix-deployment/SKILL.md) | Diagnose a failed Spacefast build, publish, or live page. Apply a fix supported by logs, or restore a known-good version when requested. Use when a deployment fails, stalls, or breaks existing behavior. |
| [`import-design-system`](marketplace-plugins/spacefast/codex/skills/import-design-system/SKILL.md) | Save branding, design tokens, component standards, writing guidelines, and asset references from user-provided material into a Spacefast team's design system. |
| [`moderate-show-and-tell`](marketplace-plugins/spacefast/codex/skills/moderate-show-and-tell/SKILL.md) | Review Show & Tell submissions as an authorized moderator. Edit, approve, decline, or unlist entries. |
| [`setup`](marketplace-plugins/spacefast/codex/skills/setup/SKILL.md) | Check the Spacefast connection and continue the user's task. Ask one short question when they have not said what they want to do. |
| [`share-space`](marketplace-plugins/spacefast/codex/skills/share-space/SKILL.md) | Change who can access a Spacefast Space or path. Use to make it public, keep it private, invite specific people, or create or revoke a share link. Publishing content is a separate task. |
| [`show-and-tell`](marketplace-plugins/spacefast/codex/skills/show-and-tell/SKILL.md) | Submit a public Space to Show & Tell, read feedback, withdraw an entry, or browse approved work. |
| [`spacefast`](marketplace-plugins/spacefast/codex/skills/spacefast/SKILL.md) | Publish an existing website, app, report, or other artifact to Spacefast and verify its live link. Also use to read or manage team Memories and inspect team Skills. For changes to an existing Space's content or design, use edit-space. |
| [`update-design`](marketplace-plugins/spacefast/codex/skills/update-design/SKILL.md) | Bring a named existing Spacefast Space or linked project into alignment with the team's current saved design system. Update affected source and assets, verify the result, and follow the request's deployment intent. |
| [`verify-design-system`](marketplace-plugins/spacefast/codex/skills/verify-design-system/SKILL.md) | Check a Spacefast source build or preview against its saved team design system, including visual and editorial results. Report deviations and fix them when the task includes corrections. |
| [`apply-design-system`](marketplace-plugins/spacefast/cursor/skills/apply-design-system/SKILL.md) | Apply a Spacefast team's saved design system to a new build or an explicitly requested source edit. Use its standards and brand assets in the real project, then verify the result. |
| [`build-website`](marketplace-plugins/spacefast/cursor/skills/build-website/SKILL.md) | Create and publish a new Spacefast website from a brief, such as a landing page, portfolio, report, or dashboard. Use when the user wants a new site. For an existing Space, use edit-space. |
| [`custom-domain`](marketplace-plugins/spacefast/cursor/skills/custom-domain/SKILL.md) | Find, check, and register domains through Spacefast forms. Connect a domain the user owns to a Space, check DNS and HTTPS, or move its website to Spacefast. Preserve the existing site until the new destination works. |
| [`edit-space`](marketplace-plugins/spacefast/cursor/skills/edit-space/SKILL.md) | Change the content, design, or source files of an existing Spacefast Space and apply visual review notes. Use for page text, styles, layout, or file edits. Do not use for unrelated local editing. |
| [`fix-deployment`](marketplace-plugins/spacefast/cursor/skills/fix-deployment/SKILL.md) | Diagnose a failed Spacefast build, publish, or live page. Apply a fix supported by logs, or restore a known-good version when requested. Use when a deployment fails, stalls, or breaks existing behavior. |
| [`import-design-system`](marketplace-plugins/spacefast/cursor/skills/import-design-system/SKILL.md) | Save branding, design tokens, component standards, writing guidelines, and asset references from user-provided material into a Spacefast team's design system. |
| [`moderate-show-and-tell`](marketplace-plugins/spacefast/cursor/skills/moderate-show-and-tell/SKILL.md) | Review Show & Tell submissions as an authorized moderator. Edit, approve, decline, or unlist entries. |
| [`setup`](marketplace-plugins/spacefast/cursor/skills/setup/SKILL.md) | Check the Spacefast connection and continue the user's task. Ask one short question when they have not said what they want to do. |
| [`share-space`](marketplace-plugins/spacefast/cursor/skills/share-space/SKILL.md) | Change who can access a Spacefast Space or path. Use to make it public, keep it private, invite specific people, or create or revoke a share link. Publishing content is a separate task. |
| [`show-and-tell`](marketplace-plugins/spacefast/cursor/skills/show-and-tell/SKILL.md) | Submit a public Space to Show & Tell, read feedback, withdraw an entry, or browse approved work. |
| [`spacefast`](marketplace-plugins/spacefast/cursor/skills/spacefast/SKILL.md) | Publish an existing website, app, report, or other artifact to Spacefast and verify its live link. Also use to read or manage team Memories and inspect team Skills. For changes to an existing Space's content or design, use edit-space. |
| [`update-design`](marketplace-plugins/spacefast/cursor/skills/update-design/SKILL.md) | Bring a named existing Spacefast Space or linked project into alignment with the team's current saved design system. Update affected source and assets, verify the result, and follow the request's deployment intent. |
| [`verify-design-system`](marketplace-plugins/spacefast/cursor/skills/verify-design-system/SKILL.md) | Check a Spacefast source build or preview against its saved team design system, including visual and editorial results. Report deviations and fix them when the task includes corrections. |
| [`spacefast`](marketplace-plugins/spacefast/marketplace/submissions/kilo/skills/spacefast/SKILL.md) | Publish an existing website, app, report, or other artifact to Spacefast and verify its live link. Also use to read or manage team Memories and inspect team Skills. For changes to an existing Space's content or design, use edit-space. |
| [`apply-design-system`](marketplace-plugins/spacefast/skills/apply-design-system/SKILL.md) | Apply a Spacefast team's saved design system to a new build or an explicitly requested source edit. Use its standards and brand assets in the real project, then verify the result. |
| [`build-website`](marketplace-plugins/spacefast/skills/build-website/SKILL.md) | Create and publish a new Spacefast website from a brief, such as a landing page, portfolio, report, or dashboard. Use when the user wants a new site. For an existing Space, use edit-space. |
| [`custom-domain`](marketplace-plugins/spacefast/skills/custom-domain/SKILL.md) | Find, check, and register domains through Spacefast forms. Connect a domain the user owns to a Space, check DNS and HTTPS, or move its website to Spacefast. Preserve the existing site until the new destination works. |
| [`edit-space`](marketplace-plugins/spacefast/skills/edit-space/SKILL.md) | Change the content, design, or source files of an existing Spacefast Space and apply visual review notes. Use for page text, styles, layout, or file edits. Do not use for unrelated local editing. |
| [`fix-deployment`](marketplace-plugins/spacefast/skills/fix-deployment/SKILL.md) | Diagnose a failed Spacefast build, publish, or live page. Apply a fix supported by logs, or restore a known-good version when requested. Use when a deployment fails, stalls, or breaks existing behavior. |
| [`import-design-system`](marketplace-plugins/spacefast/skills/import-design-system/SKILL.md) | Save branding, design tokens, component standards, writing guidelines, and asset references from user-provided material into a Spacefast team's design system. |
| [`moderate-show-and-tell`](marketplace-plugins/spacefast/skills/moderate-show-and-tell/SKILL.md) | Review Show & Tell submissions as an authorized moderator. Edit, approve, decline, or unlist entries. |
| [`setup`](marketplace-plugins/spacefast/skills/setup/SKILL.md) | Check the Spacefast connection and continue the user's task. Ask one short question when they have not said what they want to do. |
| [`share-space`](marketplace-plugins/spacefast/skills/share-space/SKILL.md) | Change who can access a Spacefast Space or path. Use to make it public, keep it private, invite specific people, or create or revoke a share link. Publishing content is a separate task. |
| [`show-and-tell`](marketplace-plugins/spacefast/skills/show-and-tell/SKILL.md) | Submit a public Space to Show & Tell, read feedback, withdraw an entry, or browse approved work. |
| [`spacefast`](marketplace-plugins/spacefast/skills/spacefast/SKILL.md) | Publish an existing website, app, report, or other artifact to Spacefast and verify its live link. Also use to read or manage team Memories and inspect team Skills. For changes to an existing Space's content or design, use edit-space. |
| [`update-design`](marketplace-plugins/spacefast/skills/update-design/SKILL.md) | Bring a named existing Spacefast Space or linked project into alignment with the team's current saved design system. Update affected source and assets, verify the result, and follow the request's deployment intent. |
| [`verify-design-system`](marketplace-plugins/spacefast/skills/verify-design-system/SKILL.md) | Check a Spacefast source build or preview against its saved team design system, including visual and editorial results. Report deviations and fix them when the task includes corrections. |

</details>

<details>
<summary><strong><code>structural-biology</code></strong> — 18 skills · MCP · Tools to analyze protein sequence, structure, function, interactions, and pathways.</summary>

- **Marketplace ID:** `antigravity-plugins-official/plugin/structural-biology` (`v1.3.0`)

| Skill | Description |
| --- | --- |
| [`alphafold3`](marketplace-plugins/structural-biology/skills/alphafold3/SKILL.md) | Folds protein monomers, multimers, nucleic acids, and ligand complexes with AlphaFold 3 on Google Cloud by running full sharded genetic, RNA, and PDB template searches on Cloud Batch followed by open-weights GPU structure prediction on Cloud... |
| [`alphafold-database-fetch-and-analyze`](marketplace-plugins/structural-biology/skills/alphafold_database_fetch_and_analyze/SKILL.md) | Retrieve and analyze AlphaFold predicted structures for a protein. Use when the user provides a specific UniProt Accession ID and wants structural confidence metrics (pLDDT), domain boundary analysis, or disorder assessment. |
| [`alphafold-kinome`](marketplace-plugins/structural-biology/skills/alphafold_kinome/SKILL.md) | Use when finding upstream Ser/Thr kinases for a phosphosite, profiling predicted pSer/pThr sites across a protein, or finding downstream substrates for a Ser/Thr kinase across human, model organisms (mouse, fruit fly, worm, budding yeast... |
| [`biomolecular-structure-viewer`](marketplace-plugins/structural-biology/skills/biomolecular_structure_viewer/SKILL.md) | Interactive 3D biomolecular structure viewer via Mol*. Renders 3D molecular structures from local workspace files (.cif, .mmcif, .pdb) or conversation artifacts, and manages user 3D annotations and highlighted residues. |
| [`credentials`](marketplace-plugins/structural-biology/skills/credentials/SKILL.md) | Instructions for handling API keys and credentials safely, verifying their presence, and prompting the user to add them if missing using a safe protocol. |
| [`foldseek-structural-search`](marketplace-plugins/structural-biology/skills/foldseek_structural_search/SKILL.md) | Performs 3D structural searches of proteins against various databases (PDB, AlphaFold, CATH, MGnify, etc.) using the Foldseek API. |
| [`human-protein-atlas-database`](marketplace-plugins/structural-biology/skills/human_protein_atlas_database/SKILL.md) | Use when you want to retrieve semi-quantitative protein expression and spatial localisation data from the Human Protein Atlas (HPA). |
| [`interpro-database`](marketplace-plugins/structural-biology/skills/interpro_database/SKILL.md) | Identify domains, families, and sites in proteins; find all proteins in a family or sharing a domain; explore species distribution for a domain; annotate genomes with protein families and GO terms. |
| [`ncbi-sequence-fetch`](marketplace-plugins/structural-biology/skills/ncbi_sequence_fetch/SKILL.md) | Retrieve protein and nucleotide sequences from NCBI databases using E-utilities. Supports direct accession lookup, CDS translation, gene+organism search, locus lookup, PubMed-linked sequences, patent protein extraction, and organism+length... |
| [`pdb-database`](marketplace-plugins/structural-biology/skills/pdb_database/SKILL.md) | Use when you want to search for or download experimentally-determined 3D structures for biomolecules (proteins, nucleic acids, bound ligands). Supports searching by sequence similarity, structure similarity, chemical and other attributes. |
| [`protein-sequence-msa`](marketplace-plugins/structural-biology/skills/protein_sequence_msa/SKILL.md) | Performs multiple sequence alignment of proteins with EBI Clustal Omega. Use when you need to align multiple sequences to assess similarity, domain conservation, or key residue conservation. |
| [`protein-sequence-similarity-search`](marketplace-plugins/structural-biology/skills/protein_sequence_similarity_search/SKILL.md) | Searches for homologous protein sequences using MMseqs2 (fast, default) or BLAST (comprehensive, fallback). Trigger this whenever the user provides a protein sequence or FASTA file and asks to find homologues, sequence matches, or wants to... |
| [`pymol`](marketplace-plugins/structural-biology/skills/pymol/SKILL.md) | Visualize, analyze, and render protein and molecular structures using PyMOL. Use when the user wants to create images of protein structures, perform structural alignments or superposition, measure distances or contacts, highlight binding sites... |
| [`reactome-database`](marketplace-plugins/structural-biology/skills/reactome_database/SKILL.md) | Query the Reactome database (Analysis and Content Services). Use when the user asks about pathway analysis, gene list enrichment, retrieving results by token, finding unmapped or not-found identifiers, mapping identifiers, reaction participants... |
| [`string-database`](marketplace-plugins/structural-biology/skills/string_database/SKILL.md) | Query the STRING database for protein-protein interactions (PPIs), functional enrichment, and homology. Use when the user asks about interactions between specific proteins, interaction evidence, confidence scores, protein interaction partners... |
| [`uniprot-database`](marketplace-plugins/structural-biology/skills/uniprot_database/SKILL.md) | Access protein metadata, function, taxonomy, and sequences across UniProtKB, UniParc, and UniRef. Use when searching for proteins, mapping identifiers, or retrieving functional annotations and publications. |
| [`uv`](marketplace-plugins/structural-biology/skills/uv/SKILL.md) | Checks whether the uv Python package manager is installed and installs it if missing. Ensures uv is on PATH. Use when another skill requires uv as a prerequisite. |
| [`workflow-skill-creator`](marketplace-plugins/structural-biology/skills/workflow_skill_creator/SKILL.md) | Distills a completed user workflow or interaction into a reusable agent skill. Use when the user asks to turn their workflow, interaction, or multi-step process into a skill, or when they say "make this a skill", "create a skill from what we... |

</details>

<details>
<summary><strong><code>virustotal</code></strong> — 1 skill · MCP · Investigate files, URLs, domains and IP addresses with VirusTotal threat intelligence, analysis and submission recovery.</summary>

- **Marketplace ID:** `antigravity-plugins-partners/plugin/virustotal` (`v0.1.1`)

| Skill | Description |
| --- | --- |
| [`threat-intelligence`](marketplace-plugins/virustotal/skills/threat-intelligence/SKILL.md) | Investigates file hashes, URLs, domains and IP addresses with VirusTotal reports. Guides authorized analysis requests, sharing decisions and recovery of uncertain submissions. |

</details>

<details>
<summary><strong><code>wispr-flow</code></strong> — 0 skills · MCP · Search and read your Wispr Flow meeting notes, transcripts, scratchpad notes, and calendar events. Read-only access to your own account.</summary>

- **Marketplace ID:** `antigravity-plugins-partners/plugin/wispr-flow` (`v1.0.0`)

| Skill | Description |
| --- | --- |

</details>

---

## Antigravity Built-in Skills (`builtin/` — 21 skills)

Bundled platform skills and the built-in `swarm` plugin from `~/.gemini/antigravity/builtin/`.

| Skill | Description |
| --- | --- |
| [`agy-customizations`](builtin/skills/agy-customizations/SKILL.md) | Comprehensive guide and reference for the Antigravity Customization System. Use to explain how customizations work, their loading priority, discovery mechanisms, and to guide the creation of skills, rules, plugins, hooks, and MCP servers. |
| [`antigravity-guide`](builtin/skills/antigravity_guide/SKILL.md) | Guide and live docs workflow for Google Antigravity (AGY, `agy` CLI, App, IDE, extensions, Python SDK). Activate for questions on Antigravity features, models, sign-in, plans, Google Workspace, Gemini for business (Team Standard and Team... |
| [`automation`](builtin/skills/automation/SKILL.md) | Interactive guide to design, create, verify, and troubleshoot scheduled background automations. Use this skill when the user wants to create an automated or recurring scheduled task (e.g. |
| [`conversations`](builtin/skills/conversations/SKILL.md) | Manage local Antigravity conversations programmatically over HTTP+JSON: create a new conversation (with an optional initial prompt), list conversations, read conversation metadata and run state, rename, archive, pin, star, tag, or group... |
| [`document_deliverables`](builtin/skills/document_deliverables/SKILL.md) | Produces and verifies spreadsheets (.xlsx), documents (.docx), slide decks (.pptx), and PDFs (.pdf). Use when creating, editing, or filling .xlsx, .docx, .pptx, or .pdf files. |
| [`generative_ui`](builtin/skills/generative_ui/SKILL.md) | How to render rich interactive HTML widgets inline in the chat or as standalone artifacts. Use this skill when you want to show the user diagrams, data visualizations, interactive controls, educational walkthroughs, or any rich visual content... |
| [`mcp-app-development`](builtin/skills/mcp-app-development/SKILL.md) | Build, package, and debug MCP Apps for Antigravity: MCP server tools whose results render as interactive UI in the conversation, in the side pane, or full-page from the sidebar. |
| [`memory`](builtin/skills/memory/SKILL.md) | Review, understand, update, or delete what the agent remembers across chats. |
| [`migrate-agent-settings`](builtin/skills/migrate-agent-settings/SKILL.md) | Migrates the user's MCP servers, skills, slash commands, subagents, and instruction files from other coding agents (Claude Code, Codex, Cursor, Gemini CLI) into one new Antigravity plugin. |
| [`migrate-workflows`](builtin/skills/migrate-workflows/SKILL.md) | Automatically migrate legacy workflows to modern skills across global and workspace configurations. Scans for existing workflows, creates target SKILL.md files, and safely archives old workflow files. |
| [`swarm`](builtin/skills/native_swarm/SKILL.md) | (Preview & Quota Heavy) Run a swarm: several agents working in parallel on one task, each in its own conversation, collaborating through a shared message board. |
| [`swarm`](builtin/skills/native_swarm_coordination/SKILL.md) | (Preview & Quota Heavy) Run a swarm: several agents working in parallel on one task, each in its own conversation, collaborating through a shared message board. |
| [`swarm`](builtin/skills/native_swarm_sizing/SKILL.md) | (Preview & Quota Heavy) Run a swarm: several agents working in parallel on one task, each in its own conversation, collaborating through a shared message board. |
| [`permissioned-github`](builtin/skills/permissioned-github/SKILL.md) | Guidelines for interacting with GitHub and request permissions from the user when commands fail due to restrictions in the agent environment. |
| [`plugin`](builtin/skills/plugin/SKILL.md) | How to manage and create plugins — namespaced bundles of skills, agents, rules, MCP servers and hooks that install, enable and disable as a single unit. |
| [`run-workflow`](builtin/skills/run-workflow/SKILL.md) | How to write and run a dynamic workflow script with the `run_workflow` tool: a Python script that orchestrates many agents with `agent`, `parallel`, `pipeline`, and `phase`. |
| [`swarm_monitor`](builtin/skills/swarm_monitor/SKILL.md) | ONLY for the native-swarm worker whose brief says it is the monitor. On a timer, it checks whether the whole swarm has stalled and calls on the one member who can unstick it. Coordinators and other workers: do not load this. |
| [`swarm_narrator`](builtin/skills/swarm_narrator/SKILL.md) | ONLY for the native-swarm worker whose brief says it is the narrator. It watches the board and keeps the facts behind the user's Overview (view.json) current. Coordinators and other workers: do not load this. |
| [`swarm_pane`](builtin/skills/swarm_pane/SKILL.md) | ONLY for the coordinator of an active /swarm session. What the coordinator writes so the Swarm UI's Overview can show the swarm's goal, its groups of work and a screenshot timeline; load it before you brief and add the first workers. |
| [`theme`](builtin/skills/theme/SKILL.md) | Create, customize, and package UI theme plugins (color palettes, syntax highlighting, and optional Home and Chat wallpapers). |
| [`ui-plugin-navigation`](builtin/skills/ui-plugin-navigation/SKILL.md) | Discover UI plugin panels relevant to the current task and surface a one-click pill in chat to open (toggle) them in the side pane. |

---

## Android Studio Skills (`android-studio/skills/` — 44 skills)

<details>
<summary><strong>Click to expand all 44 Android Studio skills</strong> (Jetpack Compose, Firebase, ML Kit GenAI, CameraX, Wear OS, Security, Navigation 3)</summary>

| Skill | Description |
| --- | --- |
| [`adaptive`](android-studio/skills/adaptive/SKILL.md) | Instructions to make or update an app's UI so that it adapts to different Android devices including phones, tablets, foldables, laptops, desktop, TV, Auto, and XR. |
| [`android-cli`](android-studio/skills/android-cli/SKILL.md) | Provides instructions for installing and using the `android` CLI. The `android` command-line tool is a critical tool for Android development and helps you create new Android projects, install APKs onto devices and emulators and launch and run... |
| [`android-for-cars-parked-apps`](android-studio/skills/android-for-cars-parked-apps/SKILL.md) | Adapt existing Android video streaming apps, games, and web browsers to run as parked apps on Android Auto and Android Automotive OS. |
| [`android-intent-security`](android-studio/skills/android-intent-security/SKILL.md) | Audits, detects, and remediates Android Intent and component security vulnerabilities. Use this skill when auditing component configurations in AndroidManifest.xml (activities, services, receivers) or source code handling incoming Intents... |
| [`android-jni-security`](android-studio/skills/android-jni-security/SKILL.md) | Audits, detects, and remediates Android JNI and native C/C++ boundary security vulnerabilities. Use this skill when reviewing, auditing, hardening, or securing Android JNI boundaries, Kotlin external or Java native methods, and C/C++ shared... |
| [`android-permissions-security`](android-studio/skills/android-permissions-security/SKILL.md) | Audits, detects gaps, and remediates Android permissions and IPC component security vulnerabilities. Use when reviewing AndroidManifest.xml, defining custom permissions, securing Services, Receivers, and Providers, verifying caller signatures... |
| [`android-profiler`](android-studio/skills/android-profiler/SKILL.md) | Records and analyzes Android performance data and diagnoses bottlenecks across user apps, system apps, and system services, even when profiling or traces aren''t mentioned. |
| [`anr-audit-and-fix`](android-studio/skills/anr-audit-and-fix/SKILL.md) | Audits Android codebases for ANR risks and diagnoses ANR stack dumps. Use this skill when scanning Android code for ANR risks or triaging ANR stack dumps. |
| [`appfunctions`](android-studio/skills/appfunctions/SKILL.md) | Analyzes Android apps to find user workflows to expose as AppFunctions, such as creating a note, playing media, or sending a message. AI agents, voice commands, and system shortcuts then run them without opening the app UI. |
| [`camerax`](android-studio/skills/camerax/SKILL.md) | Provide technical guidance for Android camera development with CameraX. Use when implementing camera features, handling asynchronous recording lifecycles, wiring low-level hardware interop using CameraX, or integrating ML Kit or Media3 effects. |
| [`display-glasses-with-jetpack-compose-glimmer`](android-studio/skills/display-glasses-with-jetpack-compose-glimmer/SKILL.md) | Provides guidelines for developing projected Android XR apps for display glasses using the Jetpack Compose Glimmer UI toolkit. Covers Glimmer design principles, workflows, and interaction models for the glasses form factor. |
| [`edge-to-edge`](android-studio/skills/edge-to-edge/SKILL.md) | Use this skill to migrate your Jetpack Compose app to add adaptive edge-to-edge support and troubleshoot common issues. |
| [`engage-sdk-integration`](android-studio/skills/engage-sdk-integration/SKILL.md) | Helps developers integrate, debug, and resolve Play Engage SDK implementation issues. Use when adding Engage SDK support, generating publishing code, mapping data classes to entities, or fixing SDK-related errors. |
| [`firebase-ai-logic-basics`](android-studio/skills/firebase-ai-logic-basics/SKILL.md) | Integrates Firebase AI Logic (formerly Vertex AI for Firebase) into Android apps to call Gemini models from client code. |
| [`firebase-analytics`](android-studio/skills/firebase-analytics/SKILL.md) | Comprehensive guide for Google Analytics for Firebase (GA4F), including base setup, SDK initialization, screen tracking, and event logging on Android. Use this skill when setting up Google Analytics, adding the SDK, or logging analytics events. |
| [`firebase-auth-basics`](android-studio/skills/firebase-auth-basics/SKILL.md) | Guide for setting up and using Firebase Authentication on Android. Use this skill when the user's app requires user sign-in, user management, or secure data access using auth rules. |
| [`firebase-basics`](android-studio/skills/firebase-basics/SKILL.md) | Provides foundational Firebase CLI setup, CLI installation, version checks (`firebase-tools@latest --version`), CLI login (including --no-localhost), project creation, project selection (`firebase use`), and app config file downloads... |
| [`firebase-crashlytics`](android-studio/skills/firebase-crashlytics/SKILL.md) | Comprehensive guide for Firebase Crashlytics on Android, including provisioning and SDK usage. Use this skill when the user needs help setting up Crashlytics, adding crash reporting, or using the Crashlytics SDK in their Android application. |
| [`firebase-data-connect`](android-studio/skills/firebase-data-connect-basics/SKILL.md) | Builds and deploys Firebase SQL Connect (aka Firebase Data Connect) backends with PostgreSQL securely. Use when designing schemas with tables and relations, writing authorized queries and mutations, configuring real-time data updates, or... |
| [`firebase-firestore`](android-studio/skills/firebase-firestore/SKILL.md) | Sets up, manages, queries, and configures Cloud Firestore databases (Standard/Enterprise edition), including data modeling, security rules, indexes, and Android SDK integration. |
| [`firebase-remote-config-basics`](android-studio/skills/firebase-remote-config-basics/SKILL.md) | Manages Firebase Remote Config templates, feature flags, loading strategies, and the Android SDK. Use when downloading/deploying remoteconfig JSON templates, managing version history/feature flags, setting in-app defaults, fetchAndActivate()... |
| [`firebase-security-rules-auditor`](android-studio/skills/firebase-security-rules-auditor/SKILL.md) | Audits Firebase (Firestore, Cloud Storage) security rules for vulnerabilities, privilege escalation, role bypasses, create vs update inconsistencies, resource exhaustion, type safety, size limits, and hasOnly ownership checks. |
| [`firestore-rules-creation`](android-studio/skills/firestore-rules-creation/SKILL.md) | Designs, authors, refactors, and hardens production-grade Cloud Firestore Security Rules (firestore.rules). IMPORTANT: If subagent delegation AND the firestore-rules-author subagent are available in your environment, delegate authoring... |
| [`glance-appwidget-updates-and-memory`](android-studio/skills/glance-appwidget-updates-and-memory/SKILL.md) | Manages Android AppWidget state updates, background syncs, and RemoteViews bitmap memory limits with Jetpack Glance (androidx.glance:glance-appwidget) and AppWidgetProvider receivers on Android 17 (API 37). |
| [`glance-canonical-layouts`](android-studio/skills/glance-canonical-layouts/SKILL.md) | Use this skill to create home screen widgets using Jetpack Glance Canonical Layouts from the Android Platform Samples project, or when asked to implement standard widget layout patterns (including Check List, Image Grid, Snap Scrolling, and... |
| [`ios-to-android`](android-studio/skills/ios-to-android/SKILL.md) | Use for ANY task that ports or implements Android functionality from\ \ an iOS/Swift codebase \u2014 including single-feature tasks (BLE scanning, location/GPS\ \ tracking, billing, Health Connect, background work, database, one screen), not\ \... |
| [`jetpack-compose-performance`](android-studio/skills/jetpack-compose-performance/SKILL.md) | Diagnose and optimize Android Jetpack Compose UI code. Use this skill when analyzing performance bottlenecks of existing code to minimize recomposition overhead and prevent dropped frames and UI lag. |
| [`leanback-to-compose-tv-migration`](android-studio/skills/leanback-to-compose-tv-migration/SKILL.md) | Migrate Android TV apps from legacy Leanback UI Toolkit, Android Views, or Support Fragments to Jetpack Compose for TV (androidx.tv). |
| [`media3-cast-integration`](android-studio/skills/media3-cast-integration/SKILL.md) | Implements Google Cast support in Android apps using Jetpack Media3. Handles adding build dependencies, updating manifest, configuring OptionsProvider, and managing CastPlayer or RemoteCastPlayer for playback in both Compose and View-based UIs. |
| [`ml-kit-genai-decision`](android-studio/skills/ml-kit-genai-decision/SKILL.md) | Implements fast (under 50ms incremental per batched question), calibrated on-device structured decisions in Android apps using the ML Kit GenAI Decisions API (com.google.mlkit:genai-decision:1.0.0-alpha1) backed by AICore and Gemini Nano. |
| [`ml-kit-genai-embedding`](android-studio/skills/ml-kit-genai-embedding/SKILL.md) | Implements on-device text and multimodal vector embeddings and AppSearch semantic search in Android apps with ML Kit GenAI Embeddings (com.google.mlkit:genai-embedding:1.0.0-alpha2, EmbeddingGemma). |
| [`ml-kit-genai-prompt-api`](android-studio/skills/ml-kit-genai-prompt-api/SKILL.md) | Analyzes Android codebases to implement the ML Kit GenAI Prompt API. Use this skill to send natural language requests on-device to Gemini Nano, configure sampling parameters such as topP, use structured output, implement prefix caching, invoke... |
| [`mlkit-agent-api`](android-studio/skills/mlkit-agent-api/SKILL.md) | Builds autonomous on-device agentic workflows in Android apps using the ML Kit GenAI Agent API powered by Gemini Nano and AICore. |
| [`navigation-3`](android-studio/skills/navigation-3/SKILL.md) | Learn how to install and migrate to Jetpack Navigation 3, and how to implement features and patterns such as deep links, multiple backstacks, scenes (dialogs, bottom sheets, list-detail, two-pane, supporting pane), conditional navigation (such... |
| [`navigation-event`](android-studio/skills/navigation-event/SKILL.md) | Intercept back gestures and run Predictive Back animations using the NavigationEvent (androidx.navigationevent) library in Compose Android. |
| [`play-billing-library-version-upgrade`](android-studio/skills/play-billing-library-version-upgrade/SKILL.md) | Use this skill when upgrading or migrating an Android project from any legacy Google Play Billing Library (PBL) version to the latest stable version of PBL. |
| [`play-policy-insights`](android-studio/skills/play-policy-insights/SKILL.md) | Automated auditor designed to verify Android applications against Google Play Policy domains. It cross-references static code analysis with Play Store declarations to generate deterministic compliance reports, identifying undeclared data... |
| [`projected-hardware`](android-studio/skills/projected-hardware/SKILL.md) | Provides instructions and workflows for accessing and managing hardware on Android XR projected devices, such as audio glasses and display glasses. |
| [`r8-analyzer`](android-studio/skills/r8-analyzer/SKILL.md) | Analyzes Android build files and R8 keep rules to identify redundancies, broad package-wide rules, and rules that subsume library consumer keep rules. |
| [`restore-credentials`](android-studio/skills/restore-credentials/SKILL.md) | Provides knowledge and workflows to implement Android's Restore Credentials feature using the androidx.credentials library. |
| [`testing-setup`](android-studio/skills/testing-setup/SKILL.md) | Analyze and create a testing strategy for Android apps - install testing libraries, set up test infrastructure, create harnesses for unit tests, UI tests, screenshot tests, and end-to-end tests. |
| [`verified-email`](android-studio/skills/verified-email/SKILL.md) | Provides a complete workflow for implementing verified email retrieval on Android Credential Manager API. Use this skill to integrate a secure, OTP-less email verification flow into an Android app. |
| [`wear-compose-m3`](android-studio/skills/wear-compose-m3/SKILL.md) | Guidance for Wear OS Compose Material3 (Wear Compose Material 3 / Wear Compose Material3) Android watch and wearable apps. |
| [`wear-widgets`](android-studio/skills/wear-widgets/SKILL.md) | Create, migrate, update, and verify Wear OS widgets using Glance Wear and Remote Compose in an Android project. |

</details>

---

## Cursor Skills (`cursor/skills/` — 13 skills)

| Skill | Description |
| --- | --- |
| [`babysit`](cursor/skills/babysit/SKILL.md) | Keep a PR merge-ready by triaging comments, resolving clear conflicts, and fixing CI in a loop. |
| [`canvas`](cursor/skills/canvas/SKILL.md) | A Cursor Canvas is a live React app that the user can open beside the chat. You MUST use a canvas when the agent produces a standalone analytical artifact — quantitative analyses, billing investigations, security audits, architecture reviews... |
| [`create-hook`](cursor/skills/create-hook/SKILL.md) | Create Cursor hooks. Use when you want to create a hook, write hooks.json, add hook scripts, or automate behavior around agent events. |
| [`create-rule`](cursor/skills/create-rule/SKILL.md) | Create Cursor rules for persistent AI guidance. Use when you want to create a rule, add coding standards, set up project conventions, configure file-specific patterns, create RULE.md files, or asks about .cursor/rules/ or AGENTS.md. |
| [`create-skill`](cursor/skills/create-skill/SKILL.md) | Create Cursor Agent Skills. Use when authoring a new skill or asking about SKILL.md structure. |
| [`create-subagent`](cursor/skills/create-subagent/SKILL.md) | Create custom subagents for specialized AI tasks. Use when you want to create a new type of subagent, set up task-specific agents, configure code reviewers, debuggers, or domain-specific assistants with custom prompts. |
| [`migrate-to-skills`](cursor/skills/migrate-to-skills/SKILL.md) | Convert 'Applied intelligently' Cursor rules (.cursor/rules/*.mdc) and slash commands (.cursor/commands/*.md) to Agent Skills format (.cursor/skills/). |
| [`sdk`](cursor/skills/sdk/SKILL.md) | Guide users building apps, scripts, CI pipelines, or automations on top of the Cursor SDK - TypeScript (`@cursor/sdk`) or Python (`cursor-sdk` / `cursor_sdk`). |
| [`shell`](cursor/skills/shell/SKILL.md) | Runs the rest of a /shell request as a literal shell command. Use only when the user explicitly invokes /shell and wants the following text executed directly in the terminal. |
| [`split-to-prs`](cursor/skills/split-to-prs/SKILL.md) | Split current work into small reviewable PRs. Use when the user asks to split a chat, set of changes, branch, or PR. |
| [`statusline`](cursor/skills/statusline/SKILL.md) | Configure a custom status line in the CLI. Use when the user mentions status line, statusline, statusLine, CLI status bar, prompt footer customization, or wants to add session context above the prompt. |
| [`update-cli-config`](cursor/skills/update-cli-config/SKILL.md) | View and modify Cursor CLI configuration settings in ~/.cursor/cli-config.json. Use when the user wants to change CLI settings, configure permissions, switch approval mode, enable vim mode, toggle display options, configure sandbox, or manage... |
| [`update-cursor-settings`](cursor/skills/update-cursor-settings/SKILL.md) | Modify Cursor/VSCode user settings in settings.json. Use when you want to change editor settings, preferences, configuration, themes, font size, tab size, format on save, auto save, keybindings, or any settings.json values. |

---

## OpenInterpreter / Codex Skills & Plugins (`openinterpreter/` — 542 skills across 7 system skills + 62 plugins)

### System Skills (`openinterpreter/skills/` — 7 skills)

| Skill | Description |
| --- | --- |
| [`imagegen`](openinterpreter/skills/imagegen/SKILL.md) | Generate or edit raster images when the task benefits from AI-created bitmap visuals such as photos, illustrations, textures, sprites, mockups, or transparent-background cutouts. |
| [`openai-docs`](openinterpreter/skills/openai-docs/SKILL.md) | Use for Codex models/pricing, scheduled tasks, skills, settings, setup, troubleshooting, customization, automations, and self-knowledge—including 'you,' 'your,' 'this app,' or 'this coding agent' when they refer to Codex—and for OpenAI... |
| [`plugin-creator`](openinterpreter/skills/plugin-creator/SKILL.md) | Create and scaffold plugin directories for Codex with a required `.codex-plugin/plugin.json`, optional plugin folders/files, valid manifest defaults, and personal-marketplace entries by default. |
| [`qa-testing`](openinterpreter/skills/qa-testing/SKILL.md) | Verify your work by actually operating the app or website you changed, instead of assuming it works. Strongly recommended whenever you build, modify, or debug a web app, website, or desktop GUI app. |
| [`review-agent`](openinterpreter/skills/review-agent/SKILL.md) | Perform a read-only, defect-first review of a specified code change and return every actionable finding. Use when another agent delegates review of uncommitted changes, a base-branch diff, a commit, or custom review instructions. |
| [`skill-creator`](openinterpreter/skills/skill-creator/SKILL.md) | Create or update a Codex skill with appropriately scoped instructions and any needed supporting resources. |
| [`skill-installer`](openinterpreter/skills/skill-installer/SKILL.md) | Install Codex skills into $CODEX_HOME/skills from a curated list or a GitHub repo path. Use when a user asks to list installable skills, install a curated skill, or install a skill from another repo (including private repos). |

### OpenInterpreter / Codex Plugins (`openinterpreter/plugins/` — 62 plugins, 535 skills)

Click any plugin below to inspect every skill inside it:

<details>
<summary><strong><code>adobe</code></strong> — 6 skills · Adobe unlocks more ways to create and get work done from the conversation. Previously available as Photoshop, the Adobe connector now brings creativity and productivity capabilities across Creative Cloud and Acrobat. Describe what you want to make or change, and Adobe can help turn ideas, images, videos, and documents into polished outputs — from editing photos and creating PDFs to designing social assets, resizing videos, searching Creative Cloud assets, and generating data-driven documents. Key capabilities: * Retouch portraits or edit photos in bulk: Drop in photos and describe the look you want — adjust color, lighting, and tone; remove distractions and generate new elements; apply Lightroom presets; remove backgrounds; blur, crop, resize, and expand images. * Design from template: Start from an Express template, update text and colors, and then animate for social media or convert to PDF. * Refine video for any platform: Upload a horizontal clip and ask to reformat it for YouTube Shorts, Instagram Reels, or any platform. You can also stitch clips into a single sequence. * Search and organize creative work: Describe what you're looking for and surface assets from your Creative Cloud library — by subject, style, mood, or content — without browsing folders. * Work with PDFs and documents: Create and convert polished PDFs and documents. * Create data-driven documents: Describe your output and provide your data — the connector turns raw data or content into formatted, shareable PDFs, including badges, cards, catalogs, and more. You can get started as a guest, and sign in with your Adobe account for more capabilities and tools, Creative Cloud storage, and saved work across sessions.</summary>

| Skill | Description |
| --- | --- |
| [`adobe-batch-edit-photos`](openinterpreter/plugins/adobe/skills/adobe-batch-edit-photos/SKILL.md) | Apply consistent photo adjustments across a set of images so they look like they were edited together. Use this skill whenever the user says "make my photos look cohesive", "give all these the same style", "apply a warm and golden feel to all... |
| [`adobe-create-mockups`](openinterpreter/plugins/adobe/skills/adobe-create-mockups/SKILL.md) | Use when a user wants to see their logo, design, or sketch on a product or scene mockup — mugs, t-shirts, business cards, hats, phone screens, posters, billboards, or similar. |
| [`adobe-create-social-variations`](openinterpreter/plugins/adobe/skills/adobe-create-social-variations/SKILL.md) | Resize, crop, or export any image or video into platform-ready social media assets using Adobe Creative Cloud tools. |
| [`adobe-design-from-template`](openinterpreter/plugins/adobe/skills/adobe-design-from-template/SKILL.md) | Create any visual design using Adobe Express templates — flyers, posters, social media posts (Instagram, Facebook, LinkedIn), business cards, invitations, greeting cards, resumes, cover letters, brochures, newsletters, certificates... |
| [`adobe-edit-quick-cut`](openinterpreter/plugins/adobe/skills/adobe-edit-quick-cut/SKILL.md) | Create a punchy sizzle reel from a video using Adobe Quick Cut. Use this skill whenever a user wants to cut, trim, or shorten a video into highlights — including phrases like "make a sizzle reel", "make a highlight reel", "quick cut this", "cut... |
| [`adobe-retouch-portraits`](openinterpreter/plugins/adobe/skills/adobe-retouch-portraits/SKILL.md) | Bulk-retouch a folder of portrait photos using Adobe tools — designed for wedding photographers and event photographers who need fast, walk-away batch processing. |

</details>

<details>
<summary><strong><code>airtable</code></strong> — 3 skills · MCP · Bring operational data and context into the flow of your ChatGPT conversations. You can ask questions, create and update records, and analyze your data—all through conversation. Use the data in Airtable as input to the work you’re doing in ChatGPT, like building a landing page using content you’ve organized in Airtable. Make quick updates to Airtable without leaving the chat. Airtable for ChatGPT is ideal anytime you need quick access to structured internal data to inform your conversation. Airtable's App connects ChatGPT directly to your Airtable bases, so you can ask questions, create and update records, and analyze your data—all through conversation</summary>

| Skill | Description |
| --- | --- |
| [`airtable-cli`](openinterpreter/plugins/airtable/skills/airtable-cli/SKILL.md) | Lists bases, reads and writes records, manages tables and fields, filters and searches data in Airtable via the `airtable-mcp` CLI. Use when the task involves Airtable data or the user mentions airtable-mcp, bases, tables, records, or fields. |
| [`airtable-filters`](openinterpreter/plugins/airtable/skills/airtable-filters/SKILL.md) | Use this skill when the user wants to find, filter, or narrow down Airtable records by field values, even when they don't explicitly say "filter. |
| [`airtable-overview`](openinterpreter/plugins/airtable/skills/airtable-overview/SKILL.md) | Explains what Airtable is and how data is structured — bases, tables, fields, records, views, automations, and interfaces. Use when you need context about the Airtable data model. |

</details>

<details>
<summary><strong><code>atlassian-rovo</code></strong> — 0 skills · MCP · Manage Jira and Confluence fast</summary>

Plugin bundle providing MCP / configuration integration ([`openinterpreter/plugins/atlassian-rovo/`](openinterpreter/plugins/atlassian-rovo/)).

</details>

<details>
<summary><strong><code>boltz-api-cli</code></strong> — 8 skills · Predict structures, screen molecules and proteins, and design binders.</summary>

| Skill | Description |
| --- | --- |
| [`boltz-check-status`](openinterpreter/plugins/boltz-api-cli/skills/boltz-check-status/SKILL.md) | Boltz job status and result recovery. Use when listing jobs, checking progress, resuming downloads, recovering results, or downloading an existing job ID. Not for starting new jobs. |
| [`boltz-cli-setup`](openinterpreter/plugins/boltz-api-cli/skills/boltz-cli-setup/SKILL.md) | Boltz CLI setup and auth. Use when installing, updating, verifying, or authenticating `boltz-api`, or fixing missing CLI, PATH, sandbox, browser login, or auth errors. |
| [`boltz-protein-design`](openinterpreter/plugins/boltz-api-cli/skills/boltz-protein-design/SKILL.md) | Design new protein binders with Boltz. Use when generating protein, peptide, antibody, nanobody, or custom binder candidates for a target. Not for screening existing proteins or small molecules. |
| [`boltz-protein-screen`](openinterpreter/plugins/boltz-api-cli/skills/boltz-protein-screen/SKILL.md) | Screen existing protein binders with Boltz. Use when ranking a supplied protein, peptide, antibody, nanobody, or binder library against a target. Not for designing new proteins or screening small molecules. |
| [`boltz-small-molecule-adme`](openinterpreter/plugins/boltz-api-cli/skills/boltz-small-molecule-adme/SKILL.md) | Predict Tier-1 ADME/ADMET for small molecules with Boltz from bare SMILES — no target, no docking. Use when the user wants solubility, permeability, or lipophilicity/logD for a molecule or list of molecules. |
| [`boltz-small-molecule-design`](openinterpreter/plugins/boltz-api-cli/skills/boltz-small-molecule-design/SKILL.md) | Design new small-molecule binders with Boltz. Use when generating novel ligands or hits for a target without a fixed compound library. Not for screening existing molecules or one-off docking. |
| [`boltz-small-molecule-screen`](openinterpreter/plugins/boltz-api-cli/skills/boltz-small-molecule-screen/SKILL.md) | Screen existing small-molecule libraries with Boltz. Use when docking, scoring, or ranking a supplied SMILES or compound library against a target; also returns free Tier-1 ADME/ADMET (solubility, permeability, lipophilicity/logD) per molecule. |
| [`boltz-structure-and-binding`](openinterpreter/plugins/boltz-api-cli/skills/boltz-structure-and-binding/SKILL.md) | Predict structures and binding for one defined complex with Boltz. Use when folding a protein, RNA, DNA, or ligand complex, docking one ligand, predicting an interface, or scoring binding. Not for screening libraries or design. |

</details>

<details>
<summary><strong><code>build-ios-apps</code></strong> — 9 skills · MCP · Build iOS apps with workflows for App Intents, SwiftUI UI work, Simulator mirroring in the Codex in-app browser, performance profiling, leak investigation, and simulator debugging.</summary>

| Skill | Description |
| --- | --- |
| [`ios-app-intents`](openinterpreter/plugins/build-ios-apps/skills/ios-app-intents/SKILL.md) | Design App Intents, app entities, and App Shortcuts for iOS system surfaces. Use when exposing app actions or content to Shortcuts, Siri, Spotlight, widgets, or controls. |
| [`ios-debugger-agent`](openinterpreter/plugins/build-ios-apps/skills/ios-debugger-agent/SKILL.md) | Build, run, and debug iOS apps on Simulator with XcodeBuildMCP. Use when launching an app, inspecting simulator UI or logs, or diagnosing runtime behavior. |
| [`ios-ettrace-performance`](openinterpreter/plugins/build-ios-apps/skills/ios-ettrace-performance/SKILL.md) | Capture and interpret iOS Simulator ETTrace profiles. Use when profiling launch or runtime latency, comparing traces, or finding CPU-heavy stacks. |
| [`ios-memgraph-leaks`](openinterpreter/plugins/build-ios-apps/skills/ios-memgraph-leaks/SKILL.md) | Capture and inspect iOS leaks and memgraphs. Use when debugging leaked objects, retain cycles, memory growth, or before/after leak evidence. |
| [`ios-simulator-browser`](openinterpreter/plugins/build-ios-apps/skills/ios-simulator-browser/SKILL.md) | Mirror an iOS Simulator into the Codex in-app browser and render SwiftUI previews from importable Swift packages in that simulator with hot reload. |
| [`swiftui-liquid-glass`](openinterpreter/plugins/build-ios-apps/skills/swiftui-liquid-glass/SKILL.md) | Implement and review iOS 26+ SwiftUI Liquid Glass UI. Use when adopting Liquid Glass or checking its correctness, performance, and design fit. |
| [`swiftui-performance-audit`](openinterpreter/plugins/build-ios-apps/skills/swiftui-performance-audit/SKILL.md) | Audit SwiftUI runtime performance from code first. Use when diagnosing slow rendering, janky scrolling, expensive updates, or profiling needs. |
| [`swiftui-ui-patterns`](openinterpreter/plugins/build-ios-apps/skills/swiftui-ui-patterns/SKILL.md) | Build and refactor SwiftUI UI with component patterns and examples. Use when shaping navigation, state, layouts, controls, or screen composition. |
| [`swiftui-view-refactor`](openinterpreter/plugins/build-ios-apps/skills/swiftui-view-refactor/SKILL.md) | Refactor SwiftUI view files into stable, testable structure. Use when splitting large views, tightening data flow, or cleaning Observation ownership. |

</details>

<details>
<summary><strong><code>build-macos-apps</code></strong> — 11 skills · Build, run, test, debug, instrument, and implement local macOS apps using Xcode, SwiftUI, AppKit interop, unified logging, and shell-first desktop workflows.</summary>

| Skill | Description |
| --- | --- |
| [`appkit-interop`](openinterpreter/plugins/build-macos-apps/skills/appkit-interop/SKILL.md) | Bridge macOS SwiftUI into AppKit narrowly. Use when implementing representables, reaching NSWindow or panels, handling menus, or using the responder chain. |
| [`build-run-debug`](openinterpreter/plugins/build-macos-apps/skills/build-run-debug/SKILL.md) | Build, run, and debug macOS apps with shell-first Xcode and Swift workflows. Use when launching apps or diagnosing build, startup, or runtime failures. |
| [`liquid-glass`](openinterpreter/plugins/build-macos-apps/skills/liquid-glass/SKILL.md) | Implement and review macOS SwiftUI Liquid Glass UI. Use when adopting system glass, removing conflicting custom chrome, or building glass surfaces. |
| [`packaging-notarization`](openinterpreter/plugins/build-macos-apps/skills/packaging-notarization/SKILL.md) | Prepare macOS packaging and notarization workflows. Use when archiving apps, validating bundles, or explaining distribution-only failures. |
| [`signing-entitlements`](openinterpreter/plugins/build-macos-apps/skills/signing-entitlements/SKILL.md) | Inspect macOS signing, entitlements, and Gatekeeper issues. Use when diagnosing code signing, sandbox, hardened runtime, or trust failures. |
| [`swiftpm-macos`](openinterpreter/plugins/build-macos-apps/skills/swiftpm-macos/SKILL.md) | Build, run, and test SwiftPM macOS packages and executables. Use when the repo is package-first or has no Xcode project. |
| [`swiftui-patterns`](openinterpreter/plugins/build-macos-apps/skills/swiftui-patterns/SKILL.md) | Build macOS SwiftUI scenes and components with desktop patterns. Use when shaping windows, commands, toolbars, settings, split views, or inspectors. |
| [`telemetry`](openinterpreter/plugins/build-macos-apps/skills/telemetry/SKILL.md) | Add and verify lightweight macOS runtime telemetry. Use when wiring Logger events or inspecting logs for windows, sidebars, menus, and actions. |
| [`test-triage`](openinterpreter/plugins/build-macos-apps/skills/test-triage/SKILL.md) | Triage macOS tests across Xcode and SwiftPM. Use when narrowing failures, explaining assertions or crashes, or separating setup from regressions. |
| [`view-refactor`](openinterpreter/plugins/build-macos-apps/skills/view-refactor/SKILL.md) | Refactor macOS SwiftUI views and scenes into stable structure. Use when splitting large views, tightening scene state, or narrowing AppKit escapes. |
| [`window-management`](openinterpreter/plugins/build-macos-apps/skills/window-management/SKILL.md) | Customize macOS SwiftUI windows and scene behavior. Use when tuning window chrome, drag regions, placement, restoration, launch behavior, or borderless windows. |

</details>

<details>
<summary><strong><code>build-web-apps</code></strong> — 6 skills · Build web apps with frontend asset design, browser testing, UI components, payments, and database guidance.</summary>

| Skill | Description |
| --- | --- |
| [`frontend-app-builder`](openinterpreter/plugins/build-web-apps/skills/frontend-app-builder/SKILL.md) | Use for new frontend applications, dashboards, games, creative websites, hero sections, and visually driven UI from scratch, or when the user explicitly asks for a redesign/restyle/modernization. |
| [`frontend-testing-debugging`](openinterpreter/plugins/build-web-apps/skills/frontend-testing-debugging/SKILL.md) | Use when testing, debugging, or making targeted improvements to rendered frontend apps through the Build Web Apps or web dev plugin: local dev servers, UI regressions, interaction bugs, console errors, responsive layout, and visual QA. |
| [`react-best-practices`](openinterpreter/plugins/build-web-apps/skills/react-best-practices/SKILL.md) | React and Next.js performance optimization guidelines from Vercel Engineering. This skill should be used when writing, reviewing, or refactoring React/Next.js code to ensure optimal performance patterns. |
| [`shadcn`](openinterpreter/plugins/build-web-apps/skills/shadcn-best-practices/SKILL.md) | Manages shadcn components and projects — adding, searching, fixing, debugging, styling, and composing UI. Provides project context, component docs, and usage examples. |
| [`stripe-best-practices`](openinterpreter/plugins/build-web-apps/skills/stripe-best-practices/SKILL.md) | Guides Stripe integration decisions — API selection (Checkout Sessions vs PaymentIntents), Connect platform setup (Accounts v2, controller properties), billing/subscriptions, Treasury financial accounts, integration surfaces (Checkout, Payment... |
| [`supabase-postgres-best-practices`](openinterpreter/plugins/build-web-apps/skills/supabase-best-practices/SKILL.md) | Postgres performance optimization and best practices from Supabase. Use this skill when writing, reviewing, or optimizing Postgres queries, schema designs, or database configurations. |

</details>

<details>
<summary><strong><code>build-web-data-visualization</code></strong> — 18 skills · Design, critique, implement, test, and export web data visualizations in Codex, including charts, maps, dashboards, Gantt, UML, scrollytelling, reports, slides, mobile views, shareable state, and advanced WebGL concepts.</summary>

| Skill | Description |
| --- | --- |
| [`accessibility-and-inclusive-visualization`](openinterpreter/plugins/build-web-data-visualization/skills/accessibility-and-inclusive-visualization/SKILL.md) | Make data visualizations accessible and inclusive. Use when the user needs chart or diagram accessibility guidance, text alternatives for complex visuals, color and contrast review, keyboard support, reduced-motion behavior for animation or... |
| [`canvas2d-data-visualization`](openinterpreter/plugins/build-web-data-visualization/skills/canvas2d-data-visualization/SKILL.md) | Render data visualizations with Canvas2D. Use when the visualization needs high mark counts, fast redraws, immediate-mode rendering, custom hit testing, or a hybrid Canvas plus SVG or HTML architecture. |
| [`d3-data-visualization`](openinterpreter/plugins/build-web-data-visualization/skills/d3-data-visualization/SKILL.md) | Build custom data visualizations with D3. Use when the user needs SVG or DOM-based charts, rich annotation, domain-native contextual backgrounds, data joins, custom scales or interactions, scroll-driven SVG scene states, or precise control over... |
| [`dashboards-and-real-time-visualization`](openinterpreter/plugins/build-web-data-visualization/skills/dashboards-and-real-time-visualization/SKILL.md) | Design dashboards and live visualization systems. Use when the user needs monitoring views, streaming charts, coordinated interactions, downsampling, or performance-aware operational visualization. |
| [`data-visualization`](openinterpreter/plugins/build-web-data-visualization/skills/data-visualization/SKILL.md) | Route web data visualization work. Use when the user needs chart choice, visual critique, dashboards, maps or geospatial views, Gantt timelines, UML/software diagrams, scrollytelling, reports or exports, testing, accessibility, browser... |
| [`gantt-chart-visualization`](openinterpreter/plugins/build-web-data-visualization/skills/gantt-chart-visualization/SKILL.md) | Design, critique, route, and implement Gantt charts and schedule visualizations. Use when the user mentions Gantt charts, project schedules, roadmaps with task spans, milestones, dependencies, predecessors, critical path, baselines, WBS... |
| [`geospatial-and-cartographic-visualization`](openinterpreter/plugins/build-web-data-visualization/skills/geospatial-and-cartographic-visualization/SKILL.md) | Design geospatial and cartographic visualizations. Use when the user needs help deciding whether to use a map, choosing projections or basemaps, building choropleths or symbol maps, or implementing thematic maps, slippy maps, or geospatial... |
| [`grammar-of-graphics-and-declarative-visualization`](openinterpreter/plugins/build-web-data-visualization/skills/grammar-of-graphics-and-declarative-visualization/SKILL.md) | Build data visualizations with declarative grammars. Use when the user needs Vega-Lite, Vega, Observable Plot, or grammar-of-graphics reasoning, especially for tabular charts that do not require bespoke rendering. |
| [`node-link-and-diagram-layout`](openinterpreter/plugins/build-web-data-visualization/skills/node-link-and-diagram-layout/SKILL.md) | Choose and apply automatic layout strategies for node-link diagrams and connected-node visuals. Use when the user asks how to auto-arrange nodes, reduce line crossings, route edges, avoid overlaps, stabilize layout, or choose graph-layout... |
| [`react-and-nextjs-data-visualization`](openinterpreter/plugins/build-web-data-visualization/skills/react-and-nextjs-data-visualization/SKILL.md) | Integrate data visualizations into React and Next.js applications. Use when the user needs chart components, UML-like or architecture diagram components, React integration patterns, Next.js client or server boundaries, hydration-safe rendering... |
| [`reports-pdfs-and-slide-automation`](openinterpreter/plugins/build-web-data-visualization/skills/reports-pdfs-and-slide-automation/SKILL.md) | Lay out and export data-rich reports and documents. Use when the user needs report structure, figure packaging, PDFs, PowerPoint or Google Slides automation, or programmatic insertion of visualizations, UML-like diagrams, or architecture... |
| [`scrollytelling-and-parallax-data-visualization`](openinterpreter/plugins/build-web-data-visualization/skills/scrollytelling-and-parallax-data-visualization/SKILL.md) | Design and implement parallax scrolling and scrollytelling data visualizations. Use when the user asks for parallax scrolling, scrollytelling, scroll-driven timelines, sticky graphics, Scrollama, ScrollTrigger, ScrollTimeline, view timelines... |
| [`statistical-and-uncertainty-visualization`](openinterpreter/plugins/build-web-data-visualization/skills/statistical-and-uncertainty-visualization/SKILL.md) | Design statistically honest and uncertainty-aware visualizations. Use when the user needs help showing distributions, intervals, confidence, missingness, sampling effects, or analytical rigor in charts and dashboards. |
| [`testing-data-visualizations`](openinterpreter/plugins/build-web-data-visualization/skills/testing-data-visualizations/SKILL.md) | Test data visualizations and dashboards. Use when the user needs chart or diagram test strategy, screenshot or image diff testing, visual regression, mocked or synthetic chart data, component or unit tests, E2E dashboard QA, interactive... |
| [`threejs-data-visualization`](openinterpreter/plugins/build-web-data-visualization/skills/threejs-data-visualization/SKILL.md) | Render WebGL-accelerated data visualizations with Three.js, raw WebGL, deck.gl, luma.gl, PixiJS, Sigma.js, Plotly WebGL traces, ECharts GL, CesiumJS, Babylon.js, or related GPU libraries. |
| [`typescript-data-visualization-engineering`](openinterpreter/plugins/build-web-data-visualization/skills/typescript-data-visualization-engineering/SKILL.md) | Build typed data visualizations in TypeScript. Use when the user wants TypeScript visualization code, typed data models, browser visualization components, UML-like diagram models, interactive graph or architecture diagram contracts... |
| [`uml-and-software-architecture-visualization`](openinterpreter/plugins/build-web-data-visualization/skills/uml-and-software-architecture-visualization/SKILL.md) | Design, critique, read, write, render, and implement UML and UML-like software diagrams. Use when the user mentions UML, sequence diagrams, class diagrams, activity diagrams, state machines, use case diagrams, component diagrams, deployment... |
| [`visualization-strategy-and-critique`](openinterpreter/plugins/build-web-data-visualization/skills/visualization-strategy-and-critique/SKILL.md) | Choose, lay out, critique, and explain data visualizations. Use when the user asks what visualization fits a dataset or goal, how a chart, dashboard, operational workspace, UML-like diagram, or software architecture diagram should be composed... |

</details>

<details>
<summary><strong><code>canva</code></strong> — 8 skills · MCP · Bring your Canva design workflow into Codex and create, refine, and review designs through natural conversation. Available skills: Resize for social media: Adapt a design for Facebook, Instagram, and LinkedIn in one step. Bulk create: Generate multiple designs from spreadsheet data using a brand template. Edit designs: Update text, media, and formatting, or reposition and resize elements. Get design feedback: Receive structured feedback on visual hierarchy, layout, readability, consistency, and accessibility. Implement feedback: Review comment threads and apply clear, actionable changes. Brand check: Check colors, fonts, logo usage, and copy against your Brand Kit. Once installed, describe what you want in plain language or invoke Canva directly with @Canva. Try prompts like: - @Canva, resize this design for social media. - @Canva, create designs from this spreadsheet using my brand template. - @Canva, update the headline in this design. - @Canva, review this design’s visual hierarchy and readability. - @Canva, implement the feedback in the comment threads. - @Canva, check this design against my Brand Kit. Requirements: Connect your Canva account to use the plugin. Bulk Create requires an eligible Canva Enterprise plan. Want to take a more hands-on approach? Instantly open your design in Canva’s powerful editor for the final touches.</summary>

| Skill | Description |
| --- | --- |
| [`canva-brand-check`](openinterpreter/plugins/canva/skills/canva-brand-check/SKILL.md) | Check a Canva design against a brand kit and report where it diverges — off-palette colors, non-brand fonts, logo misuse, and off-tone copy. Read-only; makes no changes. |
| [`canva-branded-presentation`](openinterpreter/plugins/canva/skills/canva-branded-presentation/SKILL.md) | Create on-brand Canva presentations from an outline or brief. Use when the user asks to create a branded presentation, make an on-brand deck, turn an outline into slides, or generate a presentation from a brief. |
| [`canva-bulk-create`](openinterpreter/plugins/canva/skills/canva-bulk-create/SKILL.md) | Bulk-create Canva designs from tabular data using a brand template with autofill fields, producing one design per row. |
| [`canva-design-feedback`](openinterpreter/plugins/canva/skills/canva-design-feedback/SKILL.md) | Read a Canva design and return structured, actionable design feedback — visual hierarchy, copy/messaging, layout & spacing, consistency, readability, and accessibility. Read-only; makes no changes to the design. |
| [`canva-edit-design`](openinterpreter/plugins/canva/skills/canva-edit-design/SKILL.md) | Make edits to an existing Canva design — change or fix text, replace/insert/delete images and videos, reformat text (size, weight, style, color, alignment, lists, line height), reposition or resize elements, and update the title. |
| [`canva-implement-feedback`](openinterpreter/plugins/canva/skills/canva-implement-feedback/SKILL.md) | Implement reviewer feedback on a Canva design. Reads all comment threads, synthesises what reviewers want, makes the clear-cut changes directly, and flags anything that needs a human decision. |
| [`canva-resize-for-social-media`](openinterpreter/plugins/canva/skills/canva-resize-for-social-media/SKILL.md) | Resize a Canva design into multiple social media formats (Facebook post, Facebook story, Instagram post, Instagram story, LinkedIn post). |
| [`canva-translate-design`](openinterpreter/plugins/canva/skills/canva-translate-design/SKILL.md) | Translate all text in a Canva design to another language, creating a translated copy. Faster than manually copying and editing each text box in Canva's editor. |

</details>

<details>
<summary><strong><code>chatcut</code></strong> — 1 skill · Install, open, and connect the signed ChatCut Desktop app from Codex.</summary>

| Skill | Description |
| --- | --- |
| [`connect-chatcut-desktop`](openinterpreter/plugins/chatcut/skills/connect-chatcut-desktop/SKILL.md) | Install, open, connect, or repair ChatCut Desktop when the chatcut_desktop MCP tools are missing or unavailable. Do not use from a managed agent already running inside ChatCut Desktop, or when chatcut_desktop tools are already available. |

</details>

<details>
<summary><strong><code>circleci</code></strong> — 4 skills · Build, test, and deploy any application</summary>

| Skill | Description |
| --- | --- |
| [`circleci-builds`](openinterpreter/plugins/circleci/skills/builds/SKILL.md) | Diagnose and fix failing CircleCI builds quickly and safely. Use when users ask to investigate failed CircleCI jobs, triage flaky pipelines, identify root causes from logs, and implement minimal fixes in configuration, test setup, or... |
| [`chunk`](openinterpreter/plugins/circleci/skills/chunk/SKILL.md) | Use CircleCI Chunk for AI-assisted CI/CD work through either the Chunk web UI or the chunk-cli. Trigger this skill when users ask to set up Chunk, troubleshoot or fix failing builds with Chunk, configure Chunk environments, schedule/proactively... |
| [`circleci-cli`](openinterpreter/plugins/circleci/skills/cli/SKILL.md) | Operate and troubleshoot CircleCI using the CircleCI CLI. Use when users ask to authenticate CLI access, inspect pipeline/workflow/job status, validate configuration locally, rerun pipelines/jobs, trigger pipelines, or gather actionable... |
| [`circleci-config`](openinterpreter/plugins/circleci/skills/config/SKILL.md) | Optimize CircleCI configuration for speed, reliability, and maintainability. Use when users ask to improve `.circleci/config.yml`, reduce CI runtime, tune caching/workspaces/parallelism, remove pipeline waste, or fix flaky pipeline behavior... |

</details>

<details>
<summary><strong><code>clickup</code></strong> — 0 skills · MCP · Turn Codex into your ClickUp command center.</summary>

Plugin bundle providing MCP / configuration integration ([`openinterpreter/plugins/clickup/`](openinterpreter/plugins/clickup/)).

</details>

<details>
<summary><strong><code>cloudflare</code></strong> — 9 skills · MCP · Cloudflare platform plugin with curated skills for Workers, Wrangler, and Agents SDK plus the official Cloudflare API MCP server.</summary>

| Skill | Description |
| --- | --- |
| [`agents-sdk`](openinterpreter/plugins/cloudflare/skills/agents-sdk/SKILL.md) | Build AI agents on Cloudflare Workers using the Agents SDK. Load when creating stateful agents, durable workflows, real-time WebSocket apps, scheduled tasks, MCP servers, or chat applications. |
| [`building-ai-agent-on-cloudflare`](openinterpreter/plugins/cloudflare/skills/building-ai-agent-on-cloudflare/SKILL.md) | Builds AI agents on Cloudflare using the Agents SDK with state management, real-time WebSockets, scheduled tasks, tool integration, and chat capabilities. Generates production-ready agent code deployed to Workers. |
| [`building-mcp-server-on-cloudflare`](openinterpreter/plugins/cloudflare/skills/building-mcp-server-on-cloudflare/SKILL.md) | Builds remote MCP (Model Context Protocol) servers on Cloudflare Workers with tools, OAuth authentication, and production deployment. Generates server code, configures auth providers, and deploys to Workers. |
| [`cloudflare`](openinterpreter/plugins/cloudflare/skills/cloudflare/SKILL.md) | Comprehensive Cloudflare platform skill covering Workers, Pages, storage (KV, D1, R2), AI (Workers AI, Vectorize, Agents SDK), networking (Tunnel, Spectrum), security (WAF, DDoS), and infrastructure-as-code (Terraform, Pulumi). |
| [`durable-objects`](openinterpreter/plugins/cloudflare/skills/durable-objects/SKILL.md) | Create and review Cloudflare Durable Objects. Use when building stateful coordination (chat rooms, multiplayer games, booking systems), implementing RPC methods, SQLite storage, alarms, WebSockets, or reviewing DO code for best practices. |
| [`sandbox-sdk`](openinterpreter/plugins/cloudflare/skills/sandbox-sdk/SKILL.md) | Build sandboxed applications for secure code execution. Load when building AI code execution, code interpreters, CI/CD systems, interactive dev environments, or executing untrusted code. |
| [`web-perf`](openinterpreter/plugins/cloudflare/skills/web-perf/SKILL.md) | Analyzes web performance using Chrome DevTools MCP. Measures Core Web Vitals (FCP, LCP, TBT, CLS, Speed Index), identifies render-blocking resources, network dependency chains, layout shifts, caching issues, and accessibility gaps. |
| [`workers-best-practices`](openinterpreter/plugins/cloudflare/skills/workers-best-practices/SKILL.md) | Reviews and authors Cloudflare Workers code against production best practices. Load when writing new Workers, reviewing Worker code, configuring wrangler.jsonc, or checking for common Workers anti-patterns (streaming, floating promises, global... |
| [`wrangler`](openinterpreter/plugins/cloudflare/skills/wrangler/SKILL.md) | Cloudflare Workers CLI for deploying, developing, and managing Workers, KV, R2, D1, Vectorize, Hyperdrive, Workers AI, Containers, Queues, Workflows, Pipelines, and Secrets Store. |

</details>

<details>
<summary><strong><code>coderabbit</code></strong> — 1 skill · AI-powered code review in Codex, powered by CodeRabbit.</summary>

| Skill | Description |
| --- | --- |
| [`code-review`](openinterpreter/plugins/coderabbit/skills/coderabbit-review/SKILL.md) | Reviews code changes using CodeRabbit AI. Use when user asks for code review, PR feedback, code quality checks, security issues, or requests fix-review cycles. |

</details>

<details>
<summary><strong><code>codex-security</code></strong> — 15 skills · MCP · Codex Security workflows for security scans, analysis, and investigation.</summary>

| Skill | Description |
| --- | --- |
| [`assess-patch-risk`](openinterpreter/plugins/codex-security/skills/assess-patch-risk/SKILL.md) | Assess an immutable patch artifact's program impact, regression risk, and auto-merge eligibility. Use for generated patch files, provider pull-request diffs, or commit ranges when reviewers need evidence about affected runtime paths, contracts... |
| [`attack-path-analysis`](openinterpreter/plugins/codex-security/skills/attack-path-analysis/SKILL.md) | Use when Codex is already in the attack-path-analysis phase of a security scan or the user explicitly asks to trace a security finding from source to sink and calibrate severity. |
| [`deep-security-scan`](openinterpreter/plugins/codex-security/skills/deep-security-scan/SKILL.md) | Use when the user asks for a deep, exhaustive, multi-pass, or variance-reducing repository-wide or scoped-path Codex Security scan. |
| [`define-security-policy`](openinterpreter/plugins/codex-security/skills/define-security-policy/SKILL.md) | Define, review, or update SECURITY.md guidance for a repository or component. Use when the user wants to clarify what Codex Security should review, what is out of scope, which security properties must hold, or whether existing guidance still... |
| [`finding-discovery`](openinterpreter/plugins/codex-security/skills/finding-discovery/SKILL.md) | Use when Codex is already in the finding-discovery phase of a security scan or the user explicitly asks to discover candidate security findings in a repository or code change. |
| [`fix-finding`](openinterpreter/plugins/codex-security/skills/fix-finding/SKILL.md) | Use when the user explicitly asks to fix and verify a validated or plausible security finding. Do not use as the primary trigger for full PR, commit, branch, patch, or repository scans. |
| [`propose-security-hardening`](openinterpreter/plugins/codex-security/skills/propose-security-hardening/SKILL.md) | Develop evidence-backed structural and architectural security hardening proposals from vulnerability disclosures, supplied findings, incident or assessment documents, source code, or a completed Codex Security scan. |
| [`security-diff-scan`](openinterpreter/plugins/codex-security/skills/security-diff-scan/SKILL.md) | Review a pull request, commit, branch diff, or working-tree patch for security vulnerabilities. |
| [`security-scan`](openinterpreter/plugins/codex-security/skills/security-scan/SKILL.md) | Use for a standard, single-pass security audit of an entire repository or a scoped path, package, folder, or submodule with no diff to review. This is the default repository scan. |
| [`threat-model`](openinterpreter/plugins/codex-security/skills/threat-model/SKILL.md) | Use when Codex is already in the threat-modeling phase of a security scan, the user explicitly invokes $threat-model, or the user explicitly asks to create, update, or persist a repository threat model. |
| [`track-findings`](openinterpreter/plugins/codex-security/skills/track-findings/SKILL.md) | Track validated Codex Security findings in Linear, Jira, GitHub issues, or draft GitHub security advisories. Use it for one finding or an explicitly selected batch of up to 25 findings tracked as Linear, Jira, or GitHub issues. |
| [`triage-finding`](openinterpreter/plugins/codex-security/skills/triage-finding/SKILL.md) | Use when the user supplies or imports existing security findings, vulnerability reports, or security/vulnerability Jira/Linear tickets from scanners, advisories, GitHub, Atlassian Rovo, Linear, or similar backlog sources and wants static... |
| [`validation`](openinterpreter/plugins/codex-security/skills/validation/SKILL.md) | Use when Codex is already in the validation phase of a security scan or the user explicitly asks to determine whether one or more candidate security findings are valid. |
| [`verify-fix`](openinterpreter/plugins/codex-security/skills/verify-fix/SKILL.md) | Use only when the user explicitly requests verification that a security fix remediates a reported vulnerability. Do not invoke automatically while implementing fixes, reviewing ordinary code changes, or running tests. |
| [`vulnerability-writeup`](openinterpreter/plugins/codex-security/skills/vulnerability-writeup/SKILL.md) | Turn vulnerability notes, disclosure reports, PoCs, source code, or Codex Security findings into self-contained, sceptically validated, natural-sounding vulnerability reports. |

</details>

<details>
<summary><strong><code>consensus</code></strong> — 0 skills · MCP · Consensus is the go-to MCP for academic research. Connect directly to 220M+ peer-reviewed papers to search, synthesize, and build structured research outputs from within your conversation. Run literature reviews, build boolean search strategies, generate bibliographies, identify research gaps, and draft cited content — grounded in studies from PubMed, Semantic Scholar, and ArXiv. Pre-built workflows handle complex tasks in minutes: systematic reviews, curriculum reading lists, grant research with novelty analysis, and clinical evidence synthesis. Built for researchers, students, faculty, and clinicians across biomedical, social science, STEM, and all academic disciplines.</summary>

Plugin bundle providing MCP / configuration integration ([`openinterpreter/plugins/consensus/`](openinterpreter/plugins/consensus/)).

</details>

<details>
<summary><strong><code>creative-production</code></strong> — 2 skills · MCP · Explore campaign ideas, concept images, mood boards, product placements, ad directions, listing images, social posts, and launch assets.</summary>

| Skill | Description |
| --- | --- |
| [`intake`](openinterpreter/plugins/creative-production/skills/intake/SKILL.md) | Use when Creative Production is explicitly invoked or mentioned without a concrete request, when the user asks what Creative Production can do, or when the user wants help getting started without enough context to choose a workflow. |
| [`produce`](openinterpreter/plugins/creative-production/skills/produce/SKILL.md) | Use when the user wants to create, explore, adapt, refine, polish, or review visual creative such as campaigns, ads, social posts, product imagery, scenes, offers, logos, brand systems, styles, charts, decks, or related marketing and design assets. |

</details>

<details>
<summary><strong><code>data-analytics</code></strong> — 18 skills · MCP · Answer product and business questions with data</summary>

| Skill | Description |
| --- | --- |
| [`analyze-data-quality`](openinterpreter/plugins/data-analytics/skills/analyze-data-quality/SKILL.md) | Assess whether structured data, query results, dashboards, or analytical evidence are trustworthy enough to use. |
| [`build-dashboard`](openinterpreter/plugins/data-analytics/skills/build-dashboard/SKILL.md) | Build source-backed dashboards for monitoring performance, exploring drivers, or acting on product and business metrics. Use when the task needs a dashboard, scorecard, or monitoring view with clear metrics, filters, source definitions, and QA. |
| [`report-to-google-doc`](openinterpreter/plugins/data-analytics/skills/build-report/report-to-google-doc/SKILL.md) | Narrow conversion skill. Invoke only when the user explicitly asks to convert an existing local or blob-hosted HTML analytics report into a Google Doc, DOCX, or shareable document. |
| [`report-to-google-slides`](openinterpreter/plugins/data-analytics/skills/build-report/report-to-google-slides/SKILL.md) | Narrow conversion skill. Invoke only when the user explicitly asks to convert an existing HTML analytics report into a native Google Slides deck. |
| [`report-to-pdf`](openinterpreter/plugins/data-analytics/skills/build-report/report-to-pdf/SKILL.md) | Narrow conversion skill. Invoke only when the user explicitly asks to convert an existing Data Analytics report, dashboard, or inline chart export into a PDF artifact. |
| [`build-report`](openinterpreter/plugins/data-analytics/skills/build-report/SKILL.md) | Build polished analytical reports for executive, product, business, or technical audiences. Use when the task needs a durable answer-first narrative with evidence-backed findings, visuals or tables, caveats, and source context. |
| [`create-data-context`](openinterpreter/plugins/data-analytics/skills/create-data-context/SKILL.md) | Create, update, inspect, or repair Data Analytics semantic layers. Use when the user asks to save data context or create a semantic layer that future Data Analytics work can inspect and cite. |
| [`design-kpis`](openinterpreter/plugins/data-analytics/skills/design-kpis/SKILL.md) | Design KPI frameworks, metric definitions, targets, guardrails, and measurement plans for product or business decisions. Use when success metrics, drivers, guardrails, targets, or the measurement approach need to be defined or improved. |
| [`gather-business-context`](openinterpreter/plugins/data-analytics/skills/gather-business-context/SKILL.md) | Gather business context from connected or provided sources so downstream analysis starts with the right framing. |
| [`index`](openinterpreter/plugins/data-analytics/skills/index/SKILL.md) | Route Data Analytics plugin-level requests and broad analytics work to the right focused workflow. Use when Data Analytics is at-mentioned, or for analytics requests involving data, metrics, dashboards, reports, charts, notebooks, spreadsheets... |
| [`jupyter-notebooks`](openinterpreter/plugins/data-analytics/skills/jupyter-notebooks/SKILL.md) | Create, edit, or validate reproducible SQL or Python notebooks. Use for notebooks, SQL/Python scratchpads, reproducible exploration, audit trails, or runnable companions where the analysis should be reviewable or rerunnable. |
| [`kpi-reporting`](openinterpreter/plugins/data-analytics/skills/kpi-reporting/SKILL.md) | Prepare KPI readouts, scorecards, WBR/MBR/QBR updates, and executive summaries from quantitative business or product metrics; use when the task is to report status, compare against targets, explain validated drivers, and state operating implications. |
| [`market-sizing`](openinterpreter/plugins/data-analytics/skills/market-sizing/SKILL.md) | Estimate market, segment, or opportunity size with transparent assumptions and uncertainty. Use for TAM/SAM/SOM, sizing scenarios, or comparing the scale of possible opportunities. |
| [`metric-diagnostics`](openinterpreter/plugins/data-analytics/skills/metric-diagnostics/SKILL.md) | Diagnose why a metric changed or differs from expectation. Use when the task is to identify likely drivers of a metric movement, anomaly, gap, or discrepancy. |
| [`product-business-analysis`](openinterpreter/plugins/data-analytics/skills/product-business-analysis/SKILL.md) | Analyze product or business data to support a decision or recommendation. Use when a decision depends on metric-backed evidence, such as choosing a direction, prioritizing an opportunity, evaluating a change, segmenting users, sizing tradeoffs... |
| [`publish-artifact-to-sites`](openinterpreter/plugins/data-analytics/skills/publish-artifact-to-sites/SKILL.md) | Publish a validated Data Analytics report or dashboard artifact through Sites. Use automatically for durable artifacts in any positively identified Work Mode when the full Sites lifecycle is callable, or in ChatGPT Desktop outside Work Mode... |
| [`validate-data`](openinterpreter/plugins/data-analytics/skills/validate-data/SKILL.md) | Validate whether an analysis is accurate, well-supported, and ready to share or use for a decision. Use when reviewing methodology, calculations, comparisons, visuals, caveats, or conclusions. |
| [`visualize-data`](openinterpreter/plugins/data-analytics/skills/visualize-data/SKILL.md) | Design, build, revise, or QA quantitative charts and figures. Use when an analytical answer needs visual judgment, whether for an inline answer, report, dashboard, notebook, or artifact. |

</details>

<details>
<summary><strong><code>datadog</code></strong> — 0 skills · MCP · Available for US1 customers only. Analyze, investigate, and act on your Datadog telemetry directly from ChatGPT using natural language. Ask questions about your production applications, identify, visualize, and remediate issues in your critical services. Run agentic loops to ensure you continue to maintain good observability and service management posture.</summary>

Plugin bundle providing MCP / configuration integration ([`openinterpreter/plugins/datadog/`](openinterpreter/plugins/datadog/)).

</details>

<details>
<summary><strong><code>dropbox</code></strong> — 6 skills · MCP · The Dropbox plugin for ChatGPT connects your Dropbox files directly to ChatGPT. You can access files, save ChatGPT-generated content to Dropbox, and create sharing links without switching tools. Everything respects your existing Dropbox permissions, and ChatGPT only works with files you already have access to.</summary>

| Skill | Description |
| --- | --- |
| [`clean-up-dropbox-content`](openinterpreter/plugins/dropbox/skills/clean-up-dropbox-content/SKILL.md) | Clean up Dropbox content by identifying obsolete, duplicate, temporary, or unwanted files and deleting only after explicit review. Use when the user explicitly asks to delete, remove, or clean up Dropbox files or folders. |
| [`collect-files-with-request`](openinterpreter/plugins/dropbox/skills/collect-files-with-request/SKILL.md) | Create, inspect, and manage Dropbox file requests for collecting uploads from other people. Use when the user asks to collect files, request uploads, create an upload portal, check a file request, or list existing file requests. |
| [`find-dropbox-content`](openinterpreter/plugins/dropbox/skills/find-dropbox-content/SKILL.md) | Find Dropbox files and folders relevant to a user request. Use when the user asks to search Dropbox, find a document, locate recent files, browse a folder, identify likely source files, or narrow down where content lives before reading... |
| [`inspect-dropbox-file`](openinterpreter/plugins/dropbox/skills/inspect-dropbox-file/SKILL.md) | Inspect a Dropbox file or folder by checking metadata, shared links, and file content when needed. Use when the user asks what a file is, whether it is shared, when it changed, what access links exist, or asks to read/analyze a Dropbox file. |
| [`organize-dropbox-folder`](openinterpreter/plugins/dropbox/skills/organize-dropbox-folder/SKILL.md) | Organize Dropbox files and folders by creating folders, copying content, or moving content into a cleaner structure. Use when the user asks to organize, archive, consolidate, restructure, copy, or move Dropbox content. |
| [`share-dropbox-content`](openinterpreter/plugins/dropbox/skills/share-dropbox-content/SKILL.md) | Share Dropbox files or folders by creating shared links, inspecting existing shared links, or explaining current shared-link state. Use only when the user explicitly asks to create a shared link, check access, or inspect a Dropbox shared link. |

</details>

<details>
<summary><strong><code>expo</code></strong> — 13 skills · Official Expo skills for building, deploying, upgrading, and debugging Expo and React Native apps.</summary>

| Skill | Description |
| --- | --- |
| [`building-native-ui`](openinterpreter/plugins/expo/skills/building-native-ui/SKILL.md) | Complete guide for building beautiful apps with Expo Router. Covers fundamentals, styling, components, navigation, animations, patterns, and native tabs. |
| [`codex-expo-run-actions`](openinterpreter/plugins/expo/skills/codex-expo-run-actions/SKILL.md) | Wire Expo projects into the Codex app with project-local run scripts and .codex/environments/environment.toml actions. |
| [`expo-api-routes`](openinterpreter/plugins/expo/skills/expo-api-routes/SKILL.md) | Guidelines for creating API routes in Expo Router with EAS Hosting |
| [`expo-cicd-workflows`](openinterpreter/plugins/expo/skills/expo-cicd-workflows/SKILL.md) | Helps understand and write EAS workflow YAML files for Expo projects. Use this skill when the user asks about CI/CD or workflows in an Expo or EAS context, mentions .eas/workflows/, or wants help with EAS build pipelines or deployment automation. |
| [`expo-deployment`](openinterpreter/plugins/expo/skills/expo-deployment/SKILL.md) | Deploying Expo apps to iOS App Store, Android Play Store, web hosting, and API routes |
| [`expo-dev-client`](openinterpreter/plugins/expo/skills/expo-dev-client/SKILL.md) | Build and distribute Expo development clients locally or via TestFlight |
| [`expo-module`](openinterpreter/plugins/expo/skills/expo-module/SKILL.md) | Guide for writing Expo native modules and views using the Expo Modules API (Swift, Kotlin, TypeScript). Covers module definition DSL, native views, shared objects, config plugins, lifecycle hooks, autolinking, and type system. |
| [`expo-tailwind-setup`](openinterpreter/plugins/expo/skills/expo-tailwind-setup/SKILL.md) | Set up Tailwind CSS v4 in Expo with react-native-css and NativeWind v5 for universal styling |
| [`expo-ui-jetpack-compose`](openinterpreter/plugins/expo/skills/expo-ui-jetpack-compose/SKILL.md) | `@expo/ui/jetpack-compose` package lets you use Jetpack Compose Views and modifiers in your app. |
| [`expo-ui-swift-ui`](openinterpreter/plugins/expo/skills/expo-ui-swift-ui/SKILL.md) | `@expo/ui/swift-ui` package lets you use SwiftUI Views and modifiers in your app. |
| [`native-data-fetching`](openinterpreter/plugins/expo/skills/native-data-fetching/SKILL.md) | Use when implementing or debugging ANY network request, API call, or data fetching. Covers fetch API, React Query, SWR, error handling, caching, offline support, and Expo Router data loaders (`useLoaderData`). |
| [`upgrading-expo`](openinterpreter/plugins/expo/skills/upgrading-expo/SKILL.md) | Guidelines for upgrading Expo SDK versions and fixing dependency issues |
| [`use-dom`](openinterpreter/plugins/expo/skills/use-dom/SKILL.md) | Use Expo DOM components to run web code in a webview on native and as-is on web. Migrate web code to native incrementally. |

</details>

<details>
<summary><strong><code>figma</code></strong> — 12 skills · MCP · Figma workflows for design implementation, Code Connect templates, and design system rule generation.</summary>

| Skill | Description |
| --- | --- |
| [`figma-code-connect`](openinterpreter/plugins/figma/skills/figma-code-connect/SKILL.md) | Creates and maintains Figma Code Connect template files that map Figma components to code snippets. Use when the user mentions Code Connect, Figma component mapping, design-to-code translation, or asks to create/update .figma.ts or .figma.js files. |
| [`figma-create-new-file`](openinterpreter/plugins/figma/skills/figma-create-new-file/SKILL.md) | **MANDATORY prerequisite** — you MUST invoke this skill BEFORE every `create_new_file` tool call. NEVER call `create_new_file` directly without loading this skill first. |
| [`figma-design-to-code`](openinterpreter/plugins/figma/skills/figma-design-to-code/SKILL.md) | **MANDATORY prerequisite** — you MUST invoke this skill BEFORE calling the `get_design_context` Figma MCP tool. You MUST trigger this skill whenever the user wants to implement, build, port, or code up a Figma design as code. |
| [`figma-generate-design`](openinterpreter/plugins/figma/skills/figma-generate-design/SKILL.md) | Use this skill alongside figma-use when the task involves translating an application page, view, or multi-section layout into Figma. |
| [`figma-generate-diagram`](openinterpreter/plugins/figma/skills/figma-generate-diagram/SKILL.md) | MANDATORY prerequisite — load this skill BEFORE every `generate_diagram` tool call. NEVER call `generate_diagram` directly without loading this skill first. |
| [`figma-generate-library`](openinterpreter/plugins/figma/skills/figma-generate-library/SKILL.md) | Build or update a professional-grade design system in Figma from a codebase. Use when the user wants to create variables/tokens, build component libraries, create individual components with proper variant sets and variable bindings, set up... |
| [`figma-implement-motion`](openinterpreter/plugins/figma/skills/figma-implement-motion/SKILL.md) | Translates Figma motion and animations into production-ready application code. Use when implementing animation/motion from a Figma design — user mentions "implement this motion", "add animation from Figma", "animate this component", provides a... |
| [`figma-swiftui`](openinterpreter/plugins/figma/skills/figma-swiftui/SKILL.md) | SwiftUI ↔ Figma translation. Use whenever the user mentions Swift, SwiftUI, iOS, iPhone, or iPad — in EITHER direction — translating a Figma design into SwiftUI (design → code), or pushing SwiftUI views / screens / tokens back into a Figma file... |
| [`figma-use-figjam`](openinterpreter/plugins/figma/skills/figma-use-figjam/SKILL.md) | This skill helps agents use Figma's use_figma MCP tool in the FigJam context. Can be used alongside figma-use which has foundational context for using the use_figma tool. |
| [`figma-use-motion`](openinterpreter/plugins/figma/skills/figma-use-motion/SKILL.md) | Motion / animation context for the `use_figma` MCP tool — animating Figma nodes via manual keyframes, animation styles, easing, and timeline duration. |
| [`figma-use-slides`](openinterpreter/plugins/figma/skills/figma-use-slides/SKILL.md) | This skill helps agents use Figma's use_figma MCP tool in the Slides context. Can be used alongside figma-use which has foundational context for using the use_figma tool. |
| [`figma-use`](openinterpreter/plugins/figma/skills/figma-use/SKILL.md) | **MANDATORY prerequisite** — you MUST invoke this skill BEFORE every `use_figma` tool call. NEVER call `use_figma` directly without loading this skill first. Skipping it causes common, hard-to-debug failures. |

</details>

<details>
<summary><strong><code>game-studio</code></strong> — 9 skills · Design, prototype, and ship browser games with guided 2D and 3D workflows, asset pipelines, and playtesting support.</summary>

| Skill | Description |
| --- | --- |
| [`game-playtest`](openinterpreter/plugins/game-studio/skills/game-playtest/SKILL.md) | Run browser-game playtests and frontend QA. Use when the user asks for smoke tests, screenshot-based verification, browser automation, HUD or overlay review, or structured issue-finding in a browser game. |
| [`game-studio`](openinterpreter/plugins/game-studio/skills/game-studio/SKILL.md) | Route early browser-game work. Use when the user needs stack selection and workflow planning across design, implementation, assets, and playtesting before moving to a specialist skill. |
| [`game-ui-frontend`](openinterpreter/plugins/game-studio/skills/game-ui-frontend/SKILL.md) | Design UI surfaces for browser games. Use when the user asks for HUDs, menus, overlays, responsive layouts, or visual direction that must protect the playfield. |
| [`phaser-2d-game`](openinterpreter/plugins/game-studio/skills/phaser-2d-game/SKILL.md) | Implement 2D browser games with Phaser. Use when the user wants a Phaser, TypeScript, and Vite stack for scenes, gameplay systems, cameras, sprite animation, and DOM-overlay HUD patterns. |
| [`react-three-fiber-game`](openinterpreter/plugins/game-studio/skills/react-three-fiber-game/SKILL.md) | Build React-hosted 3D browser games with React Three Fiber. Use when the user wants pmndrs-based scene composition, shared React state, and 3D HUD integration inside a React app. |
| [`sprite-pipeline`](openinterpreter/plugins/game-studio/skills/sprite-pipeline/SKILL.md) | Generate and normalize 2D sprite animations. Use when the user asks for full-strip generation from approved source frames, consistent anchor and scale normalization, or preview assets for browser-game animation. |
| [`three-webgl-game`](openinterpreter/plugins/game-studio/skills/three-webgl-game/SKILL.md) | Implement browser-game runtimes with plain Three.js. Use when the user wants imperative scene control in TypeScript or Vite with GLB assets, loaders, physics, and low-level WebGL debugging. |
| [`web-3d-asset-pipeline`](openinterpreter/plugins/game-studio/skills/web-3d-asset-pipeline/SKILL.md) | Prepare and optimize browser-game 3D assets. Use when the user asks for GLB or glTF shipping work, including Blender cleanup and export, collision or LOD setup, compression, texture packaging, and runtime validation. |
| [`web-game-foundations`](openinterpreter/plugins/game-studio/skills/web-game-foundations/SKILL.md) | Set browser-game architecture before implementation. Use when the user needs engine choice, simulation and render boundaries, input model, asset organization, or save/debug/performance strategy. |

</details>

<details>
<summary><strong><code>github</code></strong> — 0 skills · MCP · Inspect repositories, triage pull requests and issues, debug CI, and publish changes through a hybrid GitHub connector and CLI workflow.</summary>

Plugin bundle providing MCP / configuration integration ([`openinterpreter/plugins/github/`](openinterpreter/plugins/github/)).

</details>

<details>
<summary><strong><code>gmail</code></strong> — 0 skills · MCP · Work with Gmail using the configured Gmail app connector.</summary>

Plugin bundle providing MCP / configuration integration ([`openinterpreter/plugins/gmail/`](openinterpreter/plugins/gmail/)).

</details>

<details>
<summary><strong><code>google-calendar</code></strong> — 0 skills · MCP · Connect Google Calendar for scheduling, availability, daily briefs, and event management.</summary>

Plugin bundle providing MCP / configuration integration ([`openinterpreter/plugins/google-calendar/`](openinterpreter/plugins/google-calendar/)).

</details>

<details>
<summary><strong><code>google-drive</code></strong> — 5 skills · MCP · Use Google Drive as the single entrypoint for Drive, Docs, Sheets, and Slides work.</summary>

| Skill | Description |
| --- | --- |
| [`google-docs`](openinterpreter/plugins/google-drive/skills/google-docs/SKILL.md) | Prompt- and template-complete Google Docs creation and editing with explicit-instruction-authoritative structural preservation, including semantic roles, relationships, comparison dimensions, and instructed extensions; full-topology native-copy... |
| [`google-drive-comments`](openinterpreter/plugins/google-drive/skills/google-drive-comments/SKILL.md) | Write, reply to, and resolve Google Drive comments on Docs, Sheets, Slides, and Drive files with evidence-backed location context. |
| [`google-drive`](openinterpreter/plugins/google-drive/skills/google-drive/SKILL.md) | Use connected Google Drive as the single entrypoint for Drive, Docs, Sheets, and Slides work. Use when the user wants to find, fetch, organize, share, export, copy, or delete Drive files, or summarize and edit Google Docs, Google Sheets, and... |
| [`google-sheets`](openinterpreter/plugins/google-drive/skills/google-sheets/SKILL.md) | Analyze and edit connected Google Sheets with range precision. Use when the user wants to create Google Sheets, find a spreadsheet, inspect tabs or ranges, search rows, plan formulas, create or repair charts, clean or restructure tables, write... |
| [`google-slides`](openinterpreter/plugins/google-drive/skills/google-slides/SKILL.md) | Route Google Slides authoring requests and derive a design system from a native template or reference deck. Use this skill when the user provides an existing native Google Slides deck as a template, reference, or prior-period source, or asks to... |

</details>

<details>
<summary><strong><code>granola</code></strong> — 0 skills · MCP · Granola MCP connects your meeting history to ChatGPT so your assistant can pull real context from past conversations while you work. Use MCP when you're already working on something bigger: - Writing PRDs or proposals: Pull customer feedback, stakeholder input, and decisions from relevant meetings directly into your draft - Building presentations or reports: Combine insights from multiple conversations with your other research and data - Coding with context: Give your AI the project background, requirements, and technical decisions discussed in planning meetings - Strategic analysis: Merge meeting insights with documents, data, and other sources for comprehensive analysis How it works: Your AI assistant can search your Granola meetings by topic, person, company, or timeframe - then cite specific conversations in its responses. No more switching tabs to find "what the customer said" or "when we decided that." The difference: Instead of copy-pasting meeting notes into prompts, your AI pulls exactly what it needs from your meeting history automatically. You stay focused on the work, not the research or context.</summary>

Plugin bundle providing MCP / configuration integration ([`openinterpreter/plugins/granola/`](openinterpreter/plugins/granola/)).

</details>

<details>
<summary><strong><code>higgsfield</code></strong> — 3 skills · MCP · Generate images and videos from a text prompt or your own photo. Turn a product shot into a video ad, restyle a photo, animate a still, or build a two-minute narrated explainer. Every major image and video model in one place.</summary>

| Skill | Description |
| --- | --- |
| [`faceless-channel`](openinterpreter/plugins/higgsfield/skills/faceless-channel/SKILL.md) | Use only when the user asks to produce a finished multi-scene narrator-led video and explicitly requests a faceless channel, YouTube automation, narrated explainer/story/education, documentary, storybook or myth retelling, or kids song video. |
| [`narrator`](openinterpreter/plugins/higgsfield/skills/narrator/SKILL.md) | Activate when the user explicitly names the narrator skill or requests production-ready narration in either case: (1) numbered takes fitted to fixed video windows, or (2) one continuous long-form story read in a locked voice that must be... |
| [`subtitles`](openinterpreter/plugins/higgsfield/skills/subtitles/SKILL.md) | Burn timed subtitles onto a finished video or configure Whisper-timed caption burning during faceless-video assembly. |

</details>

<details>
<summary><strong><code>hyperframes</code></strong> — 5 skills · Write HTML, render video. Compositions, GSAP animations, captions, voiceovers, audio-reactive visuals, and website-to-video capture for HyperFrames.</summary>

| Skill | Description |
| --- | --- |
| [`gsap`](openinterpreter/plugins/hyperframes/skills/gsap/SKILL.md) | GSAP animation reference for HyperFrames. Covers gsap.to(), from(), fromTo(), easing, stagger, defaults, timelines (gsap.timeline(), position parameter, labels, nesting, playback), and performance (transforms, will-change, quickTo). |
| [`hyperframes-cli`](openinterpreter/plugins/hyperframes/skills/hyperframes-cli/SKILL.md) | HyperFrames CLI tool — hyperframes init, lint, inspect, preview, render, transcribe, tts, doctor, browser, info, upgrade, compositions, docs, benchmark. |
| [`hyperframes-registry`](openinterpreter/plugins/hyperframes/skills/hyperframes-registry/SKILL.md) | Install and wire registry blocks and components into HyperFrames compositions. Use when running hyperframes add, installing a block or component, wiring an installed item into index.html, or working with hyperframes.json. |
| [`hyperframes`](openinterpreter/plugins/hyperframes/skills/hyperframes/SKILL.md) | Create video compositions, animations, title cards, overlays, captions, voiceovers, audio-reactive visuals, and scene transitions in HyperFrames HTML. |
| [`website-to-hyperframes`](openinterpreter/plugins/hyperframes/skills/website-to-hyperframes/SKILL.md) | Capture a website and create a HyperFrames video from it. Use when: (1) a user provides a URL and wants a video, (2) someone says "capture this site", "turn this into a video", "make a promo from my site", (3) the user wants a social ad... |

</details>

<details>
<summary><strong><code>life-science-research</code></strong> — 50 skills · General life-sciences research workflows with query routing, evidence synthesis, and optional parallel subagent analysis across genetics, omics, biology, chemistry, structure, clinical evidence, and public dataset discovery.</summary>

| Skill | Description |
| --- | --- |
| [`alphafold-skill`](openinterpreter/plugins/life-science-research/skills/alphafold-skill/SKILL.md) | Submit compact AlphaFold Protein Structure Database API requests for prediction, UniProt summary, sequence summary, and annotation lookups. Use when a user wants AlphaFold metadata or concise structure summaries |
| [`bgee-skill`](openinterpreter/plugins/life-science-research/skills/bgee-skill/SKILL.md) | Submit compact Bgee SPARQL requests for healthy wild-type expression metadata and ontology-aware lookup patterns. Use when a user wants concise Bgee summaries; save raw results only on request. |
| [`bindingdb-skill`](openinterpreter/plugins/life-science-research/skills/bindingdb-skill/SKILL.md) | Submit compact BindingDB REST API requests for ligand-target binding lookups by PDB, UniProt, or similarity search. Use when a user wants concise BindingDB summaries; save raw payloads only on request. |
| [`biobankjapan-phewas-skill`](openinterpreter/plugins/life-science-research/skills/biobankjapan-phewas-skill/SKILL.md) | Fetch compact BioBank Japan PheWAS summaries for single variants by accepting rsID, GRCh38, or GRCh37 input and resolving to the required GRCh37 query. Use when a user wants concise BBJ association results for one variant |
| [`biorxiv-skill`](openinterpreter/plugins/life-science-research/skills/biorxiv-skill/SKILL.md) | Submit compact bioRxiv and medRxiv API requests for details, publication-linkage, and DOI lookups. Use when a user wants concise preprint metadata summaries |
| [`biostudies-arrayexpress-skill`](openinterpreter/plugins/life-science-research/skills/biostudies-arrayexpress-skill/SKILL.md) | Submit compact BioStudies and ArrayExpress API requests for free-text search and accession-based study retrieval. Use when a user wants concise BioStudies summaries |
| [`cbioportal-skill`](openinterpreter/plugins/life-science-research/skills/cbioportal-skill/SKILL.md) | Submit compact cBioPortal API requests for studies, molecular profiles, mutations, clinical data, and samples. Use when a user wants concise cBioPortal summaries |
| [`cellxgene-skill`](openinterpreter/plugins/life-science-research/skills/cellxgene-skill/SKILL.md) | Submit compact CELLxGENE Discover API requests for public collection and dataset metadata. Use when a user wants concise single-cell collection summaries |
| [`chebi-skill`](openinterpreter/plugins/life-science-research/skills/chebi-skill/SKILL.md) | Submit compact ChEBI 2.0 API requests for chemical search, compound lookup, ontology traversal, and structure metadata. Use when a user wants concise ChEBI summaries |
| [`chembl-skill`](openinterpreter/plugins/life-science-research/skills/chembl-skill/SKILL.md) | Submit compact ChEMBL API requests for activity, molecule, target, mechanism, and text-search endpoints. Use when a user wants concise ChEMBL summaries |
| [`civic-skill`](openinterpreter/plugins/life-science-research/skills/civic-skill/SKILL.md) | Submit compact CIViC GraphQL requests for cancer variant interpretation schema inspection and targeted evidence retrieval. Use when a user wants concise CIViC summaries |
| [`clinicaltrials-skill`](openinterpreter/plugins/life-science-research/skills/clinicaltrials-skill/SKILL.md) | Submit compact ClinicalTrials.gov API v2 requests for study search, metadata, enums, search areas, and field statistics. Use when a user wants concise ClinicalTrials.gov summaries |
| [`clinvar-variation-skill`](openinterpreter/plugins/life-science-research/skills/clinvar-variation-skill/SKILL.md) | Submit compact ClinVar Clinical Tables and NCBI Variation requests for search, VCV, RCV, SCV, and RefSNP lookups. Use when a user wants variant-level summaries or identifier mapping |
| [`efo-ontology-skill`](openinterpreter/plugins/life-science-research/skills/efo-ontology-skill/SKILL.md) | Submit compact EFO OLS4 requests for search, term lookup, children, and descendants. Use when a user wants concise EFO resolution or ontology-expansion summaries |
| [`encode-skill`](openinterpreter/plugins/life-science-research/skills/encode-skill/SKILL.md) | Submit compact ENCODE REST API requests for object lookups, portal-style search, and metadata retrieval. Use when a user wants concise ENCODE summaries |
| [`ensembl-skill`](openinterpreter/plugins/life-science-research/skills/ensembl-skill/SKILL.md) | Submit compact Ensembl REST API requests for lookup, overlap, cross-reference, and variation endpoints. Use when a user wants concise Ensembl summaries |
| [`epigraphdb-skill`](openinterpreter/plugins/life-science-research/skills/epigraphdb-skill/SKILL.md) | Submit compact EpiGraphDB API requests for ontology, literature, MR, gene-drug, and support-path evidence. Use when a user wants concise EpiGraphDB summaries |
| [`eqtl-catalogue-skill`](openinterpreter/plugins/life-science-research/skills/eqtl-catalogue-skill/SKILL.md) | Submit compact eQTL Catalogue API requests for association retrieval and documented metadata endpoints. Use when a user wants concise public eQTL Catalogue summaries |
| [`eva-skill`](openinterpreter/plugins/life-science-research/skills/eva-skill/SKILL.md) | Submit compact EVA REST requests for species metadata and archived variant lookups. Use when a user wants concise European Variation Archive summaries |
| [`finngen-phewas-skill`](openinterpreter/plugins/life-science-research/skills/finngen-phewas-skill/SKILL.md) | Fetch compact FinnGen PheWAS summaries for single variants by accepting rsID, GRCh37, or GRCh38 input and resolving to the required GRCh38 query. Use when a user wants concise FinnGen association results for one variant |
| [`genebass-gene-burden-skill`](openinterpreter/plugins/life-science-research/skills/genebass-gene-burden-skill/SKILL.md) | Submit compact Genebass gene burden requests for one Ensembl gene ID and one burden set. Use when a user wants concise Genebass PheWAS summaries |
| [`gnomad-graphql-skill`](openinterpreter/plugins/life-science-research/skills/gnomad-graphql-skill/SKILL.md) | Submit compact gnomAD GraphQL requests for frequency, gene constraint, and variant context queries. Use when a user wants concise gnomAD summaries |
| [`gtex-eqtl-skill`](openinterpreter/plugins/life-science-research/skills/gtex-eqtl-skill/SKILL.md) | Fetch GTEx single-tissue eQTL associations from one variant input by accepting rsID, GRCh37, or GRCh38 input and resolving to the required GRCh38 query for the GTEx v2 API. Use when a user wants eQTL associations returned as JSON. |
| [`gwas-catalog-skill`](openinterpreter/plugins/life-science-research/skills/gwas-catalog-skill/SKILL.md) | Submit compact GWAS Catalog REST API v2 requests for studies, associations, SNPs, EFO traits, genes, publications, loci, and metadata. Use when a user wants concise GWAS Catalog summaries |
| [`hmdb-skill`](openinterpreter/plugins/life-science-research/skills/hmdb-skill/SKILL.md) | Submit compact HMDB search requests for metabolites, proteins, diseases, and pathways. Use when a user wants concise HMDB summaries |
| [`human-protein-atlas-skill`](openinterpreter/plugins/life-science-research/skills/human-protein-atlas-skill/SKILL.md) | Submit compact Human Protein Atlas requests for gene JSON, search downloads, and page-level tissue or cell-line lookups. Use when a user wants concise Human Protein Atlas summaries; save raw JSON or HTML only on request. |
| [`ipd-skill`](openinterpreter/plugins/life-science-research/skills/ipd-skill/SKILL.md) | Submit compact IPD REST requests for HLA allele and cell-level metadata using the public IPD query API. Use when a user wants concise IPD summaries; save raw JSON or text only on request. |
| [`locus-to-gene-mapper-skill`](openinterpreter/plugins/life-science-research/skills/locus-to-gene-mapper-skill/SKILL.md) | Map GWAS loci to ranked candidate genes using a deterministic multi-skill chain (EFO -> GWAS -> coordinates -> Open Targets L2G/coloc -> eQTL -> burden/coding context), with reproducible tables and optional figures. |
| [`metabolights-skill`](openinterpreter/plugins/life-science-research/skills/metabolights-skill/SKILL.md) | Submit compact MetaboLights requests for study discovery and study-level metabolomics metadata. Use when a user wants concise MetaboLights summaries |
| [`mgnify-skill`](openinterpreter/plugins/life-science-research/skills/mgnify-skill/SKILL.md) | Submit compact MGnify API requests for microbiome studies, samples, and biome metadata. Use when a user wants concise MGnify summaries |
| [`ncbi-blast-skill`](openinterpreter/plugins/life-science-research/skills/ncbi-blast-skill/SKILL.md) | Submit, poll, and summarize NCBI BLAST Common URL API jobs (Blast.cgi) for nucleotide or protein sequences. Use when a user wants RID status, BLAST results, or compact top-hit summaries; fetch raw Text/JSON2 only on request. |
| [`ncbi-clinicaltables-skill`](openinterpreter/plugins/life-science-research/skills/ncbi-clinicaltables-skill/SKILL.md) | Submit compact Clinical Tables NCBI Gene requests for human gene lookup, pagination, and field selection. Use when a user wants concise autocomplete-style human gene search results |
| [`ncbi-datasets-skill`](openinterpreter/plugins/life-science-research/skills/ncbi-datasets-skill/SKILL.md) | Submit compact NCBI Datasets v2 requests for assembly, genome, taxonomy, and related metadata endpoints. Use when a user wants concise NCBI Datasets summaries; save raw JSON or text only on request. |
| [`ncbi-entrez-skill`](openinterpreter/plugins/life-science-research/skills/ncbi-entrez-skill/SKILL.md) | Submit compact NCBI Entrez E-Utilities requests for PubMed, Gene, Protein, Nucleotide, PMC metadata, and GEO metadata workflows. Use when a user wants concise Entrez search, fetch, summary, or link results; save raw JSON or XML only on request. |
| [`ncbi-pmc-skill`](openinterpreter/plugins/life-science-research/skills/ncbi-pmc-skill/SKILL.md) | Submit compact NCBI PMC Open Access requests for article/file availability metadata. Use when a user wants concise PMC Open Access summaries; save raw XML only on request. |
| [`opentargets-skill`](openinterpreter/plugins/life-science-research/skills/opentargets-skill/SKILL.md) | Submit compact Open Targets Platform GraphQL requests for target, disease, drug, variant, study, and search data, including associated-disease datasource heatmap matrices. |
| [`pharmgkb-skill`](openinterpreter/plugins/life-science-research/skills/pharmgkb-skill/SKILL.md) | Submit compact PharmGKB API requests for genes, variants, clinical annotations, dosing guidelines, and search. Use when a user wants concise PharmGKB summaries |
| [`pride-skill`](openinterpreter/plugins/life-science-research/skills/pride-skill/SKILL.md) | Submit compact PRIDE Archive API requests for proteomics project discovery and project-level metadata. Use when a user wants concise PRIDE summaries |
| [`proteomexchange-skill`](openinterpreter/plugins/life-science-research/skills/proteomexchange-skill/SKILL.md) | Submit compact ProteomeXchange PROXI requests for datasets, libraries, peptidoforms, proteins, PSMs, spectra, and USI examples. Use when a user wants concise PROXI summaries |
| [`pubchem-pug-skill`](openinterpreter/plugins/life-science-research/skills/pubchem-pug-skill/SKILL.md) | Submit compact PubChem PUG REST requests for compound properties, descriptions, assay summaries, and substance metadata. Use when a user wants concise PubChem summaries |
| [`quickgo-skill`](openinterpreter/plugins/life-science-research/skills/quickgo-skill/SKILL.md) | Submit compact QuickGO requests for GO terms, annotations, and ontology traversal. Use when a user wants concise QuickGO summaries |
| [`rcsb-pdb-skill`](openinterpreter/plugins/life-science-research/skills/rcsb-pdb-skill/SKILL.md) | Submit compact RCSB PDB requests for core metadata, Search API queries, and FASTA downloads. Use when a user wants concise RCSB summaries; save raw JSON or FASTA only on request. |
| [`reactome-skill`](openinterpreter/plugins/life-science-research/skills/reactome-skill/SKILL.md) | Submit compact Reactome ContentService requests for pathway, event, participant, search, and diagram-related data. Use when a user wants concise Reactome summaries |
| [`research-router-skill`](openinterpreter/plugins/life-science-research/skills/research-router-skill/SKILL.md) | Route broad or ambiguous life-sciences research requests to the right skills, normalize core entities, optionally parallelize independent evidence gathering with subagents when available, and synthesize a concise evidence-backed answer. |
| [`rhea-skill`](openinterpreter/plugins/life-science-research/skills/rhea-skill/SKILL.md) | Submit compact Rhea reaction search requests for biochemical reactions and reaction IDs. Use when a user wants concise Rhea summaries |
| [`rnacentral-skill`](openinterpreter/plugins/life-science-research/skills/rnacentral-skill/SKILL.md) | Submit compact RNAcentral API requests for RNA entry browsing, single-entry lookup, and cross-reference retrieval. Use when a user wants concise RNAcentral summaries |
| [`string-skill`](openinterpreter/plugins/life-science-research/skills/string-skill/SKILL.md) | Submit compact STRING API requests for network, interaction partner, and enrichment endpoints. Use when a user wants concise STRING summaries |
| [`tpmi-phewas-skill`](openinterpreter/plugins/life-science-research/skills/tpmi-phewas-skill/SKILL.md) | Fetch compact TPMI PheWAS summaries for single variants by accepting rsID, GRCh37, or GRCh38 input and resolving to the required GRCh38 query. Use when a user wants concise TPMI association results for one variant |
| [`ukb-topmed-phewas-skill`](openinterpreter/plugins/life-science-research/skills/ukb-topmed-phewas-skill/SKILL.md) | Fetch compact UKB-TOPMed PheWAS summaries for single variants by accepting rsID, GRCh37, or GRCh38 input and resolving to the required GRCh38 query. Use when a user wants concise UKB-TOPMed association results for one variant |
| [`uniprot-skill`](openinterpreter/plugins/life-science-research/skills/uniprot-skill/SKILL.md) | Submit compact UniProt REST API requests for UniProtKB, UniRef, UniParc, and FASTA stream endpoints. Use when a user wants concise UniProt summaries; save raw JSON or FASTA only on request. |

</details>

<details>
<summary><strong><code>linear</code></strong> — 0 skills · MCP · Search, create and update Linear issues, projects, and initiatives. Draft PRDs, write updates, analyze customer requests, and keep plans up to date — all from within ChatGPT</summary>

Plugin bundle providing MCP / configuration integration ([`openinterpreter/plugins/linear/`](openinterpreter/plugins/linear/)).

</details>

<details>
<summary><strong><code>lovable</code></strong> — 0 skills · Build apps and websites</summary>

Plugin bundle providing MCP / configuration integration ([`openinterpreter/plugins/lovable/`](openinterpreter/plugins/lovable/)).

</details>

<details>
<summary><strong><code>magicpath</code></strong> — 1 skill · Use MagicPath to find, inspect, install, create, and edit UI components from Codex.</summary>

| Skill | Description |
| --- | --- |
| [`magicpath`](openinterpreter/plugins/magicpath/skills/magicpath/SKILL.md) | Use when the user mentions MagicPath, designs, UI components, themes, canvas selections, or repo-to-canvas UI work; run magicpath-ai to search, inspect, install, or author components. |

</details>

<details>
<summary><strong><code>mixpanel-headless</code></strong> — 4 skills · Analyze Mixpanel data with the mixpanel_headless Python SDK and Codex skills.</summary>

| Skill | Description |
| --- | --- |
| [`dashboard-expert`](openinterpreter/plugins/mixpanel-headless/skills/dashboard-expert/SKILL.md) | Full CRUD and analysis for Mixpanel dashboards. Use when the user asks to build, create, analyze, read, understand, explain, modify, update, enhance, or manage dashboards, or asks about dashboard layout, text cards, or report arrangement. |
| [`mixpanel-auth`](openinterpreter/plugins/mixpanel-headless/skills/mixpanel-auth/SKILL.md) | Manage Mixpanel Headless authentication: check session state, list/add/use accounts, run OAuth login, switch projects/workspaces, manage targets, and check bridge credentials. |
| [`mixpanelyst`](openinterpreter/plugins/mixpanel-headless/skills/mixpanelyst/SKILL.md) | This skill should be used when the user asks about Mixpanel product analytics, event data, funnel analysis, retention curves, cohort analysis, segmentation queries, user behavior, conversion rates, churn, DAU/MAU, ARPU, revenue metrics, feature... |
| [`mixpanel-headless-setup`](openinterpreter/plugins/mixpanel-headless/skills/setup/SKILL.md) | This skill installs mixpanel_headless, pandas, numpy, matplotlib, seaborn, networkx, anytree, scipy (and pyarrow on Python 3.11+), then verifies Mixpanel credentials. |

</details>

<details>
<summary><strong><code>monday-com</code></strong> — 0 skills · MCP · The monday.com AI Connector brings core platform capabilities directly to agents and AI assistants. It supports searching boards, creating and updating items and columns, assigning owners, setting timelines, and posting updates — enabling a wide range of work management and CRM use cases across teams and departments. Teams of people and agents use monday.com as a task tracker and project tracking hub: planning campaigns and events, tracking milestones, dependencies, and workload, managing approval workflows and request intake, and sharing status updates across projects and portfolios — as well as a CRM for managing leads, contacts, and deals. Beyond day-to-day work management, the connector lets agents answer questions using monday.com's official knowledge base, plan and build automations and multi-step workflows, run and save reusable code actions, and configure other monday.com agents .</summary>

Plugin bundle providing MCP / configuration integration ([`openinterpreter/plugins/monday-com/`](openinterpreter/plugins/monday-com/)).

</details>

<details>
<summary><strong><code>ngs-analysis</code></strong> — 18 skills · Guided NGS intake, local execution, and public-pipeline routing for BCL, FASTQ, DNA variant, RNA-seq, single-cell, epigenomics, amplicon, and metagenomics analyses, with deeper decision skills for high-risk assay branches.</summary>

| Skill | Description |
| --- | --- |
| [`ngs-amplicon-microbiome`](openinterpreter/plugins/ngs-analysis/skills/ngs-amplicon-microbiome/SKILL.md) | Kick off public 16S, 18S, ITS, COI, or other marker-gene amplicon microbiome workflows using nf-core/ampliseq, QIIME2, DADA2, and Cutadapt. |
| [`ngs-analysis-router`](openinterpreter/plugins/ngs-analysis/skills/ngs-analysis-router/SKILL.md) | Route BCL, FASTQ, BAM/CRAM, count-matrix, or VCF sequencing requests to the right public NGS analysis skill and ask only the missing assay-specific setup questions. |
| [`ngs-atacseq-peaks-qc`](openinterpreter/plugins/ngs-analysis/skills/ngs-atacseq-peaks-qc/SKILL.md) | Run or plan ATAC-seq QC, alignment, TSS enrichment, fragment-size, blacklist, peak-calling, consensus peak, and differential accessibility workflows. |
| [`ngs-bcl-to-fastq`](openinterpreter/plugins/ngs-analysis/skills/ngs-bcl-to-fastq/SKILL.md) | Validate Illumina BCL run folders and sample sheets, plan demultiplexing, review index/UMI/lane choices, run BCL-to-FASTQ conversion, and interpret demux metrics while surfacing license/download boundaries. |
| [`ngs-bulk-rnaseq-counts-qc`](openinterpreter/plugins/ngs-analysis/skills/ngs-bulk-rnaseq-counts-qc/SKILL.md) | Run or plan bulk RNA-seq FASTQ-to-count processing with sample-sheet, strandedness, genome annotation, alignment or pseudoalignment, MultiQC, and count-matrix QC checks. |
| [`ngs-bulk-rnaseq-differential-expression`](openinterpreter/plugins/ngs-analysis/skills/ngs-bulk-rnaseq-differential-expression/SKILL.md) | Run or plan bulk RNA-seq differential-expression analysis from count matrices with replicate, design formula, contrast, batch, normalization, QC plot, and result-table checks. |
| [`ngs-bulk-rnaseq`](openinterpreter/plugins/ngs-analysis/skills/ngs-bulk-rnaseq/SKILL.md) | Dispatch bulk RNA-seq requests to FASTQ-to-count QC or count-matrix differential-expression skills using nf-core/rnaseq, STAR, Salmon, featureCounts, MultiQC, and R/Bioconductor workflows. |
| [`ngs-chip-cutrun-peaks-qc`](openinterpreter/plugins/ngs-analysis/skills/ngs-chip-cutrun-peaks-qc/SKILL.md) | Run or plan ChIP-seq, CUT&RUN, or CUT&Tag QC, control handling, spike-in, peak calling, broad-vs-narrow target selection, replicate, bigWig, and differential binding workflows. |
| [`ngs-dna-germline-variants`](openinterpreter/plugins/ngs-analysis/skills/ngs-dna-germline-variants/SKILL.md) | Run or plan deep germline WGS, WES, targeted-panel, cohort, or trio variant-calling workflows with reference-build, known-sites, QC, joint-calling, and annotation checks. |
| [`ngs-dna-somatic-variants`](openinterpreter/plugins/ngs-analysis/skills/ngs-dna-somatic-variants/SKILL.md) | Run or plan tumor-normal, tumor-only, WGS, WES, or cancer-panel somatic variant workflows with pairing, contamination, panel-of-normals, purity, QC, and annotation checks. |
| [`ngs-dna-umi-panel-variants`](openinterpreter/plugins/ngs-analysis/skills/ngs-dna-umi-panel-variants/SKILL.md) | Run or plan targeted DNA panel variant workflows that use UMIs, duplex consensus reads, molecular barcodes, low-frequency calling, target coverage, and panel-specific QC. |
| [`ngs-dna-variant-calling`](openinterpreter/plugins/ngs-analysis/skills/ngs-dna-variant-calling/SKILL.md) | Dispatch WGS, WES, or targeted DNA variant requests to germline, somatic, or UMI-panel skills, then plan public nf-core/sarek, GATK4, DeepVariant, samtools, or bcftools workflows. |
| [`ngs-epigenomics-peaks`](openinterpreter/plugins/ngs-analysis/skills/ngs-epigenomics-peaks/SKILL.md) | Dispatch ATAC-seq, ChIP-seq, CUT&RUN, or CUT&Tag requests to assay-specific QC, alignment, signal-track, peak-calling, consensus, and differential peak workflows. |
| [`ngs-fastq-qc`](openinterpreter/plugins/ngs-analysis/skills/ngs-fastq-qc/SKILL.md) | Validate FASTQ inputs, run local FastQC/MultiQC QC, interpret QC signals, and optionally execute fastp or Cutadapt trimming branches without overwriting raw reads. |
| [`ngs-runtime-env`](openinterpreter/plugins/ngs-analysis/skills/ngs-runtime-env/SKILL.md) | Check whether public NGS tools and packages already exist before downloading, installing, or running a sequencing pipeline. |
| [`ngs-scrna-seq`](openinterpreter/plugins/ngs-analysis/skills/ngs-scrna-seq/SKILL.md) | Route single-cell or single-nucleus RNA-seq FASTQs to public count-generation workflows and defer post-count matrix QC, annotation, clustering, and UMAP analysis to the embedded scrna-seq-qc skill. |
| [`ngs-shotgun-metagenomics`](openinterpreter/plugins/ngs-analysis/skills/ngs-shotgun-metagenomics/SKILL.md) | Kick off public shotgun metagenomics QC, host-depletion, taxonomic profiling, and functional profiling workflows using nf-core/taxprofiler, Kraken2, Bracken, MetaPhlAn, and HUMAnN. |
| [`scrna-seq-qc`](openinterpreter/plugins/ngs-analysis/skills/scrna-seq-qc/SKILL.md) | Process, quality-control, annotate, and visualize single-cell or single-nucleus RNA-seq datasets across tissues and species. |

</details>

<details>
<summary><strong><code>notion</code></strong> — 4 skills · MCP · Notion workflows for implementation planning, research synthesis, meeting preparation, and knowledge capture.</summary>

| Skill | Description |
| --- | --- |
| [`notion-knowledge-capture`](openinterpreter/plugins/notion/skills/notion-knowledge-capture/SKILL.md) | Capture conversations and decisions into structured Notion pages; use when turning chats/notes into wiki entries, how-tos, decisions, or FAQs with proper linking. |
| [`notion-meeting-intelligence`](openinterpreter/plugins/notion/skills/notion-meeting-intelligence/SKILL.md) | Prepare meeting materials with Notion context and supplemental research; use when gathering context, drafting agendas/pre-reads, and tailoring materials to attendees. |
| [`notion-research-documentation`](openinterpreter/plugins/notion/skills/notion-research-documentation/SKILL.md) | Research across Notion and synthesize into structured documentation; use when gathering info from multiple Notion sources to produce briefs, comparisons, or reports with citations. |
| [`notion-spec-to-implementation`](openinterpreter/plugins/notion/skills/notion-spec-to-implementation/SKILL.md) | Turn Notion specs into implementation plans, tasks, and progress tracking; use when implementing PRDs/feature specs and creating Notion plans + tasks from them. |

</details>

<details>
<summary><strong><code>nvidia</code></strong> — 12 skills · Skills for NVIDIAs ecosystem spans GPU acceleration, CUDA, AI agents, inference, robotics, Physical AI, Omniverse, and simulation. This plugin helps you understand the pieces, choose a path, validate your setup, and build practical NVIDIA-powered workflows.</summary>

| Skill | Description |
| --- | --- |
| [`aiq-deploy`](openinterpreter/plugins/nvidia/skills/aiq-deploy/SKILL.md) | Use when asked to install, deploy, run, validate, troubleshoot, or stop NVIDIA AI-Q Blueprint infrastructure. |
| [`aiq-research`](openinterpreter/plugins/nvidia/skills/aiq-research/SKILL.md) | Use when asked to run deep research or AI-Q research through a reachable NVIDIA AI-Q Blueprint backend. |
| [`cuopt-user-rules`](openinterpreter/plugins/nvidia/skills/cuopt-user-rules/SKILL.md) | Base rules for end users calling NVIDIA cuOpt (routing/LP/MILP/QP/install/server). Not for cuOpt internals — use cuopt-developer for those. |
| [`dynamo-interconnect-check`](openinterpreter/plugins/nvidia/skills/dynamo-interconnect-check/SKILL.md) | Validate that a Dynamo deployment's NIXL/UCX/NCCL interconnect is ready for disaggregated serving over RDMA/NVLink. |
| [`dynamo-router-starter`](openinterpreter/plugins/nvidia/skills/dynamo-router-starter/SKILL.md) | Start or patch Dynamo router modes and run router endpoint smoke checks. Use for round-robin, KV-aware, least-loaded, or device-aware routing setup; use recipe-runner for recipe deployment and troubleshoot for failure diagnosis. |
| [`nemoclaw-user-get-started`](openinterpreter/plugins/nvidia/skills/nemoclaw-user-get-started/SKILL.md) | Installs NemoClaw, launches a sandbox, and runs the first agent prompt. Use when onboarding, installing, or launching a NemoClaw sandbox for the first time. |
| [`nvidia-skill-finder`](openinterpreter/plugins/nvidia/skills/nvidia-skill-finder/SKILL.md) | Use for NVIDIA-related requests where an NVIDIA skill might help, even if the user did not ask for a skill. Trigger on NVIDIA products, hardware, software, SDKs, GPUs, Jetson/JetPack/L4T/BSP/SDK Manager/driver/flashing/setup, CUDA, NIM, NeMo... |
| [`omniverse-cad-to-simready`](openinterpreter/plugins/nvidia/skills/omniverse-cad-to-simready/SKILL.md) | Coordinate the end-to-end CAD/source-asset to SimReady workflow. Use for broad requests such as CAD to SimReady, source asset to simulation-ready USD, or prop packaging that require conversion, material/physics assignment, SimReady conformance... |
| [`omniverse-realtime-viewer`](openinterpreter/plugins/nvidia/skills/omniverse-realtime-viewer/SKILL.md) | Use as the top-level router for Omniverse Realtime Viewer USD app requests and focused viewer reference documents. |
| [`omniverse-usd-performance-tuning`](openinterpreter/plugins/nvidia/skills/omniverse-usd-performance-tuning/SKILL.md) | Top-level workflow skill for USD performance diagnosis and optimization. Use for slow loading, high memory, low FPS, or 'optimize my scene' requests; delegates auth/runtime setup to Phase 0 owners. |
| [`physical-ai-infrastructure-setup-and-resilient-scaling`](openinterpreter/plugins/nvidia/skills/physical-ai-infrastructure-setup-and-resilient-scaling/SKILL.md) | Use when the user wants to set up, scale, validate, or harden NVIDIA physical AI infrastructure for synthetic data generation workflows across local MicroK8s or Azure AKS, including Kubernetes clusters, inference endpoint deployment, OSMO... |
| [`physical-ai-neural-reconstruction`](openinterpreter/plugins/nvidia/skills/physical-ai-neural-reconstruction/SKILL.md) | Router for NVIDIA NuRec/NRE: USDZ rendering, NCore conversion, 3DGS, gRPC sensor sim, PhysicalAI HF datasets. Do NOT use for SimReady or infra setup. |

</details>

<details>
<summary><strong><code>openai-ads-conversions</code></strong> — 1 skill · Set up OpenAI Ads Measurement Pixel and optional Conversions API instrumentation.</summary>

| Skill | Description |
| --- | --- |
| [`openai-ads-conversions-setup`](openinterpreter/plugins/openai-ads-conversions/skills/openai-ads-conversions-setup/SKILL.md) | Guide Codex through instrumenting or extending repositories with OpenAI Ads Measurement Pixel and optional Conversions API (CAPI). |

</details>

<details>
<summary><strong><code>openai-developers</code></strong> — 5 skills · MCP · Build with OpenAI APIs, Agents SDK, and ChatGPT Apps, and create and save OpenAI API keys from Codex.</summary>

| Skill | Description |
| --- | --- |
| [`agents-sdk`](openinterpreter/plugins/openai-developers/skills/agents-sdk/SKILL.md) | Build, run, deploy, and evaluate OpenAI Agents SDK apps from Codex. Use when the user asks to create or adapt an Agents SDK app, build from a prompt or Codex thread, prepare a runnable agent prototype, add a focused eval harness, or deploy... |
| [`build-chatgpt-app`](openinterpreter/plugins/openai-developers/skills/build-chatgpt-app/SKILL.md) | Build, scaffold, refactor, and troubleshoot ChatGPT Apps SDK applications that combine an MCP server and widget UI. |
| [`chatgpt-app-submission`](openinterpreter/plugins/openai-developers/skills/chatgpt-app-submission/SKILL.md) | Inspect a ChatGPT Apps MCP server codebase and generate chatgpt-app-submission.json with app info suggestions, tool hint justifications, test cases, and negative test cases, then report review-check findings and outputSchema warnings for... |
| [`openai-api-troubleshooting`](openinterpreter/plugins/openai-developers/skills/openai-api-troubleshooting/SKILL.md) | Use when an OpenAI API request fails and Codex needs to classify the likely cause, explain the next step, and route to the right follow-up. |
| [`openai-platform-api-key`](openinterpreter/plugins/openai-developers/skills/openai-platform-api-key/SKILL.md) | Use when Codex is asked to build, run, test, debug, or configure an OpenAI-backed or provider-unspecified AI app, UI, script, CLI, generator, or tool, especially requests phrased only as "using AI" or generators driven by forms/user input; also... |

</details>

<details>
<summary><strong><code>outlook-calendar</code></strong> — 0 skills · Connect Microsoft Outlook Calendar for scheduling, daily briefs, event prep, and safe meeting changes.</summary>

Plugin bundle providing MCP / configuration integration ([`openinterpreter/plugins/outlook-calendar/`](openinterpreter/plugins/outlook-calendar/)).

</details>

<details>
<summary><strong><code>outlook-email</code></strong> — 0 skills · Work with Outlook Email using the configured Microsoft Outlook app connector.</summary>

Plugin bundle providing MCP / configuration integration ([`openinterpreter/plugins/outlook-email/`](openinterpreter/plugins/outlook-email/)).

</details>

<details>
<summary><strong><code>plugin-eval</code></strong> — 9 skills · Evaluate Codex skills and plugins from chat with a beginner-friendly start command, local-first reports, token budget explanations, and guided benchmarking.</summary>

| Skill | Description |
| --- | --- |
| [`minimal-plugin-skill`](openinterpreter/plugins/plugin-eval/fixtures/minimal-plugin/skills/minimal-plugin-skill/SKILL.md) | Minimal plugin skill fixture. Use when a test needs a valid plugin skill. |
| [`minimal-skill`](openinterpreter/plugins/plugin-eval/fixtures/minimal-skill/SKILL.md) | Minimal example skill for plugin-eval tests. Use when the user wants a compact demonstration of a well-structured skill. |
| [`alpha`](openinterpreter/plugins/plugin-eval/fixtures/multi-skill-plugin/skills/alpha/SKILL.md) | Alpha fixture skill. Use when plugin-eval tests need one of two bundled skills. |
| [`beta`](openinterpreter/plugins/plugin-eval/fixtures/multi-skill-plugin/skills/beta/SKILL.md) | Beta fixture skill. Use when plugin-eval tests need the second bundled skill. |
| [`evaluate-plugin`](openinterpreter/plugins/plugin-eval/skills/evaluate-plugin/SKILL.md) | Evaluate a local Codex plugin in engineer-friendly language. Use when the user says "evaluate this plugin", "audit this plugin", "why did this score that way", "what should I fix first", "help me benchmark this plugin", or asks for a... |
| [`evaluate-skill`](openinterpreter/plugins/plugin-eval/skills/evaluate-skill/SKILL.md) | Evaluate a local Codex skill in engineer-friendly terms. Use when the user says "evaluate this skill", "give me an analysis of the game dev skill", "audit this skill", "why did this score that way", "what should I fix first", or asks for a... |
| [`improve-skill`](openinterpreter/plugins/plugin-eval/skills/improve-skill/SKILL.md) | Turn plugin-eval findings into a concrete rewrite brief for a Codex skill. Use when the user already evaluated a skill and now wants Codex to improve it, especially after asking what to fix first. |
| [`metric-pack-designer`](openinterpreter/plugins/plugin-eval/skills/metric-pack-designer/SKILL.md) | Design custom metric packs for plugin-eval so teams can add local evaluation rubrics that emit schema-compatible checks and metrics. Use when the user wants their own evaluation criteria or visualizations. |
| [`plugin-eval`](openinterpreter/plugins/plugin-eval/skills/plugin-eval/SKILL.md) | Help engineers evaluate a local skill or plugin, explain why it scored that way, show what to fix first, measure real token usage, benchmark starter scenarios, or decide what to run next. |

</details>

<details>
<summary><strong><code>posthog</code></strong> — 1 skill · MCP · PostHog gives your AI agent direct access to your product analytics, feature flags, experiments, error tracking, surveys, logs, and LLM analytics. Ask questions about your data, create insights, toggle feature flags, analyze errors, search docs, and more — all from chat.</summary>

| Skill | Description |
| --- | --- |
| [`posthog`](openinterpreter/plugins/posthog/skills/posthog/SKILL.md) | Analyze product data and manage product tooling in PostHog. Use when the user wants product analytics or insights, HogQL/SQL queries, feature flags, experiments and A/B tests, error tracking, session replay, surveys, LLM analytics, dashboards... |

</details>

<details>
<summary><strong><code>product-design</code></strong> — 10 skills · The Product Design plugin is built for turning early ideas into prototypes teams can review. It starts design and build work by confirming the brief, then helps teams explore product directions, audit user flows, prototype from a live URL, and make static screenshots interactive.</summary>

| Skill | Description |
| --- | --- |
| [`audit`](openinterpreter/plugins/product-design/skills/audit/SKILL.md) | Audit or critique a product flow, journey, workflow, funnel, onboarding path, checkout path, settings path, screen, or multi-step product experience by capturing screenshots first, then reporting UX, design, and accessibility findings inline... |
| [`design-qa`](openinterpreter/plugins/product-design/skills/design-qa/SKILL.md) | Internal prototype QA helper. Use only after a Product Design prototype, URL-to-code build, or image-to-code build has a source visual target and a rendered implementation to compare before handoff. |
| [`get-context`](openinterpreter/plugins/product-design/skills/get-context/SKILL.md) | Mandatory design-brief gate for clarifying the product and outcome. Use before ideation, image-to-code builds, redesigns, or product UI work to clarify missing product information and play back the brief before proceeding. |
| [`ideate`](openinterpreter/plugins/product-design/skills/ideate/SKILL.md) | Generate image-based alternatives, remixes, or new design directions from a Product Design brief. Use when the user asks for design variants, visual exploration, remixes, or image-generated approaches from provided context. |
| [`image-to-code`](openinterpreter/plugins/product-design/skills/image-to-code/SKILL.md) | Implement a selected image, screenshot, mockup, or Image Gen reference as a faithful, responsive frontend. |
| [`index`](openinterpreter/plugins/product-design/skills/index/SKILL.md) | Use when Product Design is explicitly invoked, or when the user's main goal is to explore a design, research UX, audit or critique a flow, faithfully clone a visual source, check a built design, or share a prototype. |
| [`research`](openinterpreter/plugins/product-design/skills/research/SKILL.md) | Run fast, source-grounded UX research on the highest-signal problems users are experiencing with a user-specified digital product. |
| [`share`](openinterpreter/plugins/product-design/skills/share/SKILL.md) | Share a runnable prototype using the user's preferred deployment tool. |
| [`url-to-code`](openinterpreter/plugins/product-design/skills/url-to-code/SKILL.md) | Clone a live URL as a runnable frontend-only local app. |
| [`user-context`](openinterpreter/plugins/product-design/skills/user-context/SKILL.md) | Load or manage Product Design's saved user context. Use when the user asks to set up Product Design, get started, onboard, save product or design sources, see what Product Design remembers, update saved context, or remember Product Design... |

</details>

<details>
<summary><strong><code>public-equity-investing</code></strong> — 23 skills · Public equity investing workflows for listed-company research, earnings analysis, valuation, model updates, long/short pitches, catalysts, thesis tracking, ETF/index and constituent diligence, sell-side research notes, risk sizing, hedging, dashboards, and investment memos.</summary>

| Skill | Description |
| --- | --- |
| [`catalyst-calendar`](openinterpreter/plugins/public-equity-investing/skills/catalyst-calendar/SKILL.md) | Use when building public-equity-investing catalyst calendars. Do not use for full event underwriting; use event-driven-analyzer. |
| [`company-tearsheet`](openinterpreter/plugins/public-equity-investing/skills/company-tearsheet/SKILL.md) | Use when creating source-backed public issuer tearsheets. Do not use for private diligence, fund diligence, vendors, or market maps. |
| [`comps-valuation`](openinterpreter/plugins/public-equity-investing/skills/comps-valuation/SKILL.md) | Produce Public Equity Investing comparable-company valuation in report or workbook mode. Use for peer selection, multiple analysis, valuation read-throughs, implied prices, comps dashboards, Excel or Sheets comps, refreshable peer tables, model... |
| [`dcf-model-builder`](openinterpreter/plugins/public-equity-investing/skills/dcf-model-builder/SKILL.md) | Use when building public-equity DCF valuation workbooks. Default to the banker formula workbook path for new model builds; use deterministic exports only for controlled support calculations or explicit lightweight runs. |
| [`deck-report-qc`](openinterpreter/plugins/public-equity-investing/skills/deck-report-qc/SKILL.md) | Use when running first-pass QC on Public Equity Investing decks or reports. Do not use as external-circulation certification. |
| [`earnings-deep-dive`](openinterpreter/plugins/public-equity-investing/skills/earnings-deep-dive/SKILL.md) | Use when analyzing public-company earnings after results, guidance, transcript, or call commentary. Do not use for pre-print previews. |
| [`earnings-preview`](openinterpreter/plugins/public-equity-investing/skills/earnings-preview/SKILL.md) | Use when preparing full pre-earnings preview reports with executive summary, expectation bar, guidance credibility, KPI dashboard, scenarios, and call questions. |
| [`economic-impact-report`](openinterpreter/plugins/public-equity-investing/skills/economic-impact-report/SKILL.md) | Use when translating a specific event, policy change, macro shock, or industry development into public-equity issuer, sector, earnings, valuation, positioning, and portfolio implications. |
| [`equity-model-update`](openinterpreter/plugins/public-equity-investing/skills/equity-model-update/SKILL.md) | Safely update public-company Excel model copies from source-to-model maps; emits XLSX as the hero artifact and CSV/log/manifest as support. Do not use for pure earnings notes or broad workbook audits. |
| [`event-driven-analyzer`](openinterpreter/plugins/public-equity-investing/skills/event-driven-analyzer/SKILL.md) | Use when analyzing dated public-equity event paths, probabilities, payoffs, and expected returns. Do not use for generic catalyst lists, risk sizing, hedges, capital structure, covenants, or credit recovery. |
| [`financials-normalizer`](openinterpreter/plugins/public-equity-investing/skills/financials-normalizer/SKILL.md) | Use when normalizing public-company financials from source materials. Do not use for private data rooms or non-financial cleanup. |
| [`idea-generation`](openinterpreter/plugins/public-equity-investing/skills/idea-generation/SKILL.md) | Use when triaging public-equity idea candidates. Do not use for final trade recommendations, pitches, memos, or models. |
| [`initiating-coverage`](openinterpreter/plugins/public-equity-investing/skills/initiating-coverage/SKILL.md) | Use when building public-equity-investing initiating coverage reports. Do not use for trade pitches, memos, earnings notes, models, or tearsheets. |
| [`long-short-pitch`](openinterpreter/plugins/public-equity-investing/skills/long-short-pitch/SKILL.md) | Use when building PM-facing Public Equity Investing trade pitches, including sparse-context or partial-section requests. Do not use for formal memos; use memo-builder. |
| [`meeting-prep`](openinterpreter/plugins/public-equity-investing/skills/meeting-prep/SKILL.md) | Use when creating Public Equity Investing meeting prep briefs. Do not use for private diligence, IB, FP&A, legal, or scheduling-only tasks. |
| [`memo-builder`](openinterpreter/plugins/public-equity-investing/skills/memo-builder/SKILL.md) | Use when drafting or reviewing formal public-equity investment memos. Do not use for live trade construction or credit-first memos; use long-short-pitch or Credit Markets as appropriate. |
| [`model-audit-tieout`](openinterpreter/plugins/public-equity-investing/skills/model-audit-tieout/SKILL.md) | Use when auditing existing Public Equity Investing models or spreadsheets. Do not use to build a new model from scratch. |
| [`portfolio-risk-management`](openinterpreter/plugins/public-equity-investing/skills/portfolio-risk-management/SKILL.md) | Use when sizing Public Equity Investing positions, finding equity hedges, or building an integrated position-and-hedge risk plan from a listed-equity thesis. |
| [`public-equity-investing`](openinterpreter/plugins/public-equity-investing/skills/public-equity-investing/SKILL.md) | Route Public Equity Investing workflows for listed-company and public-security research, earnings analysis, valuation, model updates, long/short pitches, catalysts, thesis tracking, ETF/index and constituent diligence, position sizing, hedging... |
| [`scenario-sensitivity-generator`](openinterpreter/plugins/public-equity-investing/skills/scenario-sensitivity-generator/SKILL.md) | Use when turning a public-equity base case, model, thesis, event, or catalyst into scenario skew, sensitivity, breakpoint, and PM action-threshold analysis. Do not use for first-pass model builds, credit-security valuation, or generic planning. |
| [`thesis-tracker`](openinterpreter/plugins/public-equity-investing/skills/thesis-tracker/SKILL.md) | Use when building or updating Public Equity Investing thesis trackers. Do not use for generic news summaries, trade pitches, or first-pass memos. |
| [`three-statement-model-builder`](openinterpreter/plugins/public-equity-investing/skills/three-statement-model-builder/SKILL.md) | Use when building public-equity three-statement operating model workbooks. Default to the banker formula workbook path for new model builds; use deterministic exports only for controlled support calculations or explicit lightweight runs. |
| [`user-context`](openinterpreter/plugins/public-equity-investing/skills/user-context/SKILL.md) | Initialize, inspect, save, update, forget, export, or explicitly reset the Public Equity Investing plugin's local user context, source setup, or optional automation setup. |

</details>

<details>
<summary><strong><code>remotion</code></strong> — 12 skills · Remotion video creation skills — best practices, animations, audio, captions, 3D, and more for building programmatic videos with React.</summary>

| Skill | Description |
| --- | --- |
| [`remotion-best-practices`](openinterpreter/plugins/remotion/skills/remotion-best-practices/SKILL.md) | Router for all Remotion skills |
| [`remotion-captions`](openinterpreter/plugins/remotion/skills/remotion-captions/SKILL.md) | Transcribing, displaying and animating captions |
| [`remotion-create`](openinterpreter/plugins/remotion/skills/remotion-create/SKILL.md) | Create a new Remotion video |
| [`remotion-docs`](openinterpreter/plugins/remotion/skills/remotion-docs/SKILL.md) | Search Remotion documentation |
| [`remotion-interactivity`](openinterpreter/plugins/remotion/skills/remotion-interactivity/SKILL.md) | Structure Remotion markup for interactivity |
| [`remotion-maps`](openinterpreter/plugins/remotion/skills/remotion-maps/SKILL.md) | Remotion Map animation knowledge |
| [`remotion-markup`](openinterpreter/plugins/remotion/skills/remotion-markup/SKILL.md) | Content, animation and effects best practices |
| [`remotion-multimedia`](openinterpreter/plugins/remotion/skills/remotion-multimedia/SKILL.md) | Interacting with Mediabunny |
| [`remotion-render`](openinterpreter/plugins/remotion/skills/remotion-render/SKILL.md) | Export a Remotion video |
| [`remotion-saas`](openinterpreter/plugins/remotion/skills/remotion-saas/SKILL.md) | Build an app with Remotion |
| [`remotion-studio`](openinterpreter/plugins/remotion/skills/remotion-studio/SKILL.md) | Preview a Remotion video |
| [`remotion-upgrade`](openinterpreter/plugins/remotion/skills/remotion-upgrade/SKILL.md) | Upgrade Remotion, and related packages |

</details>

<details>
<summary><strong><code>sentry</code></strong> — 1 skill · MCP · Inspect recent issues and events in Sentry from Codex.</summary>

| Skill | Description |
| --- | --- |
| [`sentry`](openinterpreter/plugins/sentry/skills/sentry/SKILL.md) | Use when the user asks to inspect Sentry issues or events, summarize recent production errors, or pull basic Sentry health data via the Sentry API; perform read-only queries with the bundled script and require `SENTRY_AUTH_TOKEN`. |

</details>

<details>
<summary><strong><code>sharepoint</code></strong> — 0 skills · Work with SharePoint using the configured Microsoft SharePoint app connector.</summary>

Plugin bundle providing MCP / configuration integration ([`openinterpreter/plugins/sharepoint/`](openinterpreter/plugins/sharepoint/)).

</details>

<details>
<summary><strong><code>shopify</code></strong> — 20 skills · MCP · Shopify for ChatGPT makes store building and management as easy as having a conversation. Effortlessly connect your existing store or create a new online store by describing your business. Simply chat to add products, adjust inventory across locations, create discount codes, browse recent orders, view customer details, or pull analytics on your store’s performance.</summary>

| Skill | Description |
| --- | --- |
| [`shopify-admin`](openinterpreter/plugins/shopify/skills/shopify-admin/SKILL.md) | Write or explain **Admin GraphQL** queries and mutations for apps and integrations that extend the Shopify admin. Use when the user wants to **understand, design, or generate** the operation itself—even before deciding how to run it. |
| [`shopify-app-store-review`](openinterpreter/plugins/shopify/skills/shopify-app-store-review/SKILL.md) | Run a pre-submission compliance check against your Shopify app's codebase. Reviews App Store requirements and surfaces likely issues before you submit for official review. |
| [`shopify-custom-data`](openinterpreter/plugins/shopify/skills/shopify-custom-data/SKILL.md) | MUST be used first when prompts mention Metafields or Metaobjects. Use Metafields and Metaobjects to model and store custom data for your app. |
| [`shopify-customer`](openinterpreter/plugins/shopify/skills/shopify-customer/SKILL.md) | The Customer Account API allows customers to access their own data including orders, payment methods, and addresses. |
| [`shopify-dev`](openinterpreter/plugins/shopify/skills/shopify-dev/SKILL.md) | Search Shopify developer documentation across all APIs. Use only when no API-specific skill applies. |
| [`shopify-functions`](openinterpreter/plugins/shopify/skills/shopify-functions/SKILL.md) | Shopify Functions allow developers to customize the backend logic that powers parts of Shopify. Available APIs: Discount, Cart and Checkout Validation, Cart Transform, Pickup Point Delivery Option Generator, Delivery Customization, Fulfillment... |
| [`shopify-hydrogen`](openinterpreter/plugins/shopify/skills/shopify-hydrogen/SKILL.md) | Hydrogen storefront implementation cookbooks. Some of the available recipes are: B2B Commerce, Bundles, Combined Listings, Custom Cart Method, Dynamic Content with Metaobjects, Express Server, Google Tag Manager Integration, Infinite Scroll... |
| [`shopify-liquid`](openinterpreter/plugins/shopify/skills/shopify-liquid/SKILL.md) | Liquid is an open-source templating language created by Shopify. It is the backbone of Shopify themes and is used to load dynamic content on storefronts. |
| [`shopify-onboarding-dev`](openinterpreter/plugins/shopify/skills/shopify-onboarding-dev/SKILL.md) | Get started building on Shopify. Use when a developer asks to build an app, build a theme, create a dev store, set up a partner account, scaffold a project, or get started developing for Shopify. NOT for merchants managing stores. |
| [`shopify-onboarding-merchant`](openinterpreter/plugins/shopify/skills/shopify-onboarding-merchant/SKILL.md) | Set up and connect a Shopify store from your AI assistant. Use when the user wants to: set up my Shopify store, connect my store, install Shopify plugin, get started with Shopify, manage my store, add products to my store, merchant onboarding... |
| [`shopify-partner`](openinterpreter/plugins/shopify/skills/shopify-partner/SKILL.md) | The Partner API lets you programmatically access data about your Partner Dashboard, including your apps, themes, and affiliate referrals. |
| [`shopify-payments-apps`](openinterpreter/plugins/shopify/skills/shopify-payments-apps/SKILL.md) | The Payments Apps API enables payment providers to integrate their payment solutions with Shopify's checkout. |
| [`shopify-polaris-admin-extensions`](openinterpreter/plugins/shopify/skills/shopify-polaris-admin-extensions/SKILL.md) | Add custom actions and blocks from your app at contextually relevant spots throughout the Shopify Admin. Admin UI Extensions also supports scaffolding new adminextensions using Shopify CLI commands. |
| [`shopify-polaris-app-home`](openinterpreter/plugins/shopify/skills/shopify-polaris-app-home/SKILL.md) | Build your app's primary user interface embedded in the Shopify admin. If the prompt just mentions `Polaris` and you can't tell based off of the context what API they meant, assume they meant this API. |
| [`shopify-polaris-checkout-extensions`](openinterpreter/plugins/shopify/skills/shopify-polaris-checkout-extensions/SKILL.md) | Build custom functionality that merchants can install at defined points in the checkout flow, including product information, shipping, payment, order summary, and Shop Pay. |
| [`shopify-polaris-customer-account-extensions`](openinterpreter/plugins/shopify/skills/shopify-polaris-customer-account-extensions/SKILL.md) | Build custom functionality that merchants can install at defined points on the Order index, Order status, and Profile pages in customer accounts. |
| [`shopify-pos-ui`](openinterpreter/plugins/shopify/skills/shopify-pos-ui/SKILL.md) | Build retail point-of-sale applications using Shopify's POS UI components. These components provide a consistent and familiar interface for POS applications. |
| [`shopify-storefront-graphql`](openinterpreter/plugins/shopify/skills/shopify-storefront-graphql/SKILL.md) | Use for custom storefronts requiring direct GraphQL queries/mutations for data fetching and cart operations. Choose this when you need full control over data fetching and rendering your own UI. |
| [`shopify-use-shopify-cli`](openinterpreter/plugins/shopify/skills/shopify-use-shopify-cli/SKILL.md) | Choose when the user needs **Shopify CLI** to run or fix something now: validate app or extension config on disk (`shopify.app.toml`, `shopify.app.<name>.toml`, `shopify.extension.toml`); run or troubleshoot store workflows (`shopify store... |
| [`ucp`](openinterpreter/plugins/shopify/skills/ucp/SKILL.md) | Use when the user wants to use the UCP CLI to find, compare, buy, or track products from online merchants, or to set up and troubleshoot the local UCP profile required for merchant-scoped operations. |

</details>

<details>
<summary><strong><code>slack</code></strong> — 0 skills · MCP · Work with Slack using the configured Slack integration.</summary>

Plugin bundle providing MCP / configuration integration ([`openinterpreter/plugins/slack/`](openinterpreter/plugins/slack/)).

</details>

<details>
<summary><strong><code>stripe</code></strong> — 7 skills · MCP · Develop your payments integration faster with the ability to create products, prices, and payment links directly in ChatGPT. Run your business from ChatGPT with the ability to retrieve and manage payments, subscriptions, invoices, refunds, disputes, and customers. Build and debug your payment integration quicker than ever by searching the Stripe documentation and getting integration recommendations without needing to leave ChatGPT.</summary>

| Skill | Description |
| --- | --- |
| [`connect-recommend`](openinterpreter/plugins/stripe/skills/connect-recommend/SKILL.md) | Use this skill when the user asks about Stripe Connect configuration, charge patterns, Dashboard access, or how to get started with Connect, is building a marketplace, platform, multi-vendor store, gig platform, or subscription platform, needs... |
| [`stripe-apps`](openinterpreter/plugins/stripe/skills/stripe-apps/SKILL.md) | Use when building, modifying, or reviewing a Stripe App — or when the user describes something that implies one (e.g. |
| [`stripe-best-practices`](openinterpreter/plugins/stripe/skills/stripe-best-practices/SKILL.md) | Guides Stripe integration decisions across API selection (Checkout Sessions vs PaymentIntents), Connect platform setup (Accounts v2, controller properties), billing/subscriptions, tax and registrations (Stripe Tax, automatic_tax, product tax... |
| [`stripe-directory`](openinterpreter/plugins/stripe/skills/stripe-directory/SKILL.md) | Use when the user wants to find businesses, software, service providers, or partners for a specific industry, workflow, pain point, capability, or job to be done. Also use when the agent needs to programmatically purchase or consume a service. |
| [`stripe-docs`](openinterpreter/plugins/stripe/skills/stripe-docs/SKILL.md) | Use when the user or agent needs to read, search, or look up Stripe documentation or API reference. Prefer this over curl or WebFetch for any docs.stripe.com content. |
| [`stripe-projects`](openinterpreter/plugins/stripe/skills/stripe-projects/SKILL.md) | Use when the user wants to provision infrastructure or third-party services using Stripe Projects. Triggers: "I need a database", "set up auth", "add caching", "give me a Postgres", "provision Redis", "I need hosting", "add a vector DB", "get... |
| [`upgrade-stripe`](openinterpreter/plugins/stripe/skills/upgrade-stripe/SKILL.md) | Guide for upgrading Stripe API versions and SDKs |

</details>

<details>
<summary><strong><code>supabase</code></strong> — 2 skills · MCP · Manage Supabase projects directly through ChatGPT. Execute SQL queries on PostgreSQL databases, design and modify table schemas, deploy serverless edge functions, and configure user authentication. Access real-time logs for debugging, create and apply database migrations, and manage development branches through natural language.</summary>

| Skill | Description |
| --- | --- |
| [`supabase-postgres-best-practices`](openinterpreter/plugins/supabase/skills/supabase-postgres-best-practices/SKILL.md) | Postgres performance optimization and best practices from Supabase. Use this skill when writing, reviewing, or optimizing Postgres queries, schema designs, or database configurations. |
| [`supabase`](openinterpreter/plugins/supabase/skills/supabase/SKILL.md) | Use when doing ANY task involving Supabase. Triggers: Supabase products (Database, Auth, Edge Functions, Realtime, Storage, Vectors, Cron, Queues); client libraries and SSR integrations (supabase-js, @supabase/ssr) in Next.js, React, SvelteKit... |

</details>

<details>
<summary><strong><code>superpowers</code></strong> — 14 skills · An agentic skills framework & software development methodology that works: planning, TDD, debugging, and collaboration workflows.</summary>

| Skill | Description |
| --- | --- |
| [`brainstorming`](openinterpreter/plugins/superpowers/skills/brainstorming/SKILL.md) | You MUST use this before any creative work - creating features, building components, adding functionality, or modifying behavior. Explores user intent, requirements and design before implementation. |
| [`dispatching-parallel-agents`](openinterpreter/plugins/superpowers/skills/dispatching-parallel-agents/SKILL.md) | Use when facing 2+ independent tasks that can be worked on without shared state or sequential dependencies |
| [`executing-plans`](openinterpreter/plugins/superpowers/skills/executing-plans/SKILL.md) | Use when you have a written implementation plan to execute in a separate session with review checkpoints |
| [`finishing-a-development-branch`](openinterpreter/plugins/superpowers/skills/finishing-a-development-branch/SKILL.md) | Use when implementation is complete, all tests pass, and you need to decide how to integrate the work |
| [`receiving-code-review`](openinterpreter/plugins/superpowers/skills/receiving-code-review/SKILL.md) | Use when receiving code review feedback, before implementing suggestions, especially if feedback seems unclear or technically questionable - requires technical rigor and verification, not performative agreement or blind implementation |
| [`requesting-code-review`](openinterpreter/plugins/superpowers/skills/requesting-code-review/SKILL.md) | Use when completing tasks, implementing major features, or before merging to verify work meets requirements |
| [`subagent-driven-development`](openinterpreter/plugins/superpowers/skills/subagent-driven-development/SKILL.md) | Use when executing implementation plans with independent tasks in the current session |
| [`systematic-debugging`](openinterpreter/plugins/superpowers/skills/systematic-debugging/SKILL.md) | Use when encountering any bug, test failure, or unexpected behavior, before proposing fixes |
| [`test-driven-development`](openinterpreter/plugins/superpowers/skills/test-driven-development/SKILL.md) | Use when implementing any feature or bugfix, before writing implementation code |
| [`using-git-worktrees`](openinterpreter/plugins/superpowers/skills/using-git-worktrees/SKILL.md) | Use when starting feature work that needs isolation from current workspace or before executing implementation plans - ensures an isolated workspace exists via native tools or git worktree fallback |
| [`using-superpowers`](openinterpreter/plugins/superpowers/skills/using-superpowers/SKILL.md) | Use when starting any conversation - establishes how to find and use skills, requiring skill invocation before ANY response including clarifying questions |
| [`verification-before-completion`](openinterpreter/plugins/superpowers/skills/verification-before-completion/SKILL.md) | Use when about to claim work is complete, fixed, or passing, before committing or creating PRs - requires running verification commands and confirming output before making any success claims; evidence before assertions always |
| [`writing-plans`](openinterpreter/plugins/superpowers/skills/writing-plans/SKILL.md) | Use when you have a spec or requirements for a multi-step task, before touching code |
| [`writing-skills`](openinterpreter/plugins/superpowers/skills/writing-skills/SKILL.md) | Use when creating new skills, editing existing skills, or verifying skills work before deployment |

</details>

<details>
<summary><strong><code>teams</code></strong> — 0 skills · Work with Teams using the configured Microsoft Teams app connector.</summary>

Plugin bundle providing MCP / configuration integration ([`openinterpreter/plugins/teams/`](openinterpreter/plugins/teams/)).

</details>

<details>
<summary><strong><code>temporal</code></strong> — 4 skills · Comprehensive skill for the entire Temporal lifecycle — developing applications, using the Temporal CLI, running and managing Temporal Server, and working with Temporal Cloud.</summary>

| Skill | Description |
| --- | --- |
| [`temporal-cloud-setup`](openinterpreter/plugins/temporal/skills/temporal-cloud-setup/SKILL.md) | Set up Temporal Cloud and run a sample Workflow on it for the user, doing the work end to end. Use when the user wants to set up Temporal Cloud, get started on Temporal Cloud, install the unified Temporal CLI (prerelease cloud-cli), create a... |
| [`temporal-developer`](openinterpreter/plugins/temporal/skills/temporal-developer/SKILL.md) | Develop, debug, and manage Temporal applications across Python, TypeScript, Go, Java, .NET, Ruby, and Rust. Use when the user is building workflows, activities, or workers with a Temporal SDK, debugging issues like non-determinism errors, stuck... |
| [`temporal-ops`](openinterpreter/plugins/temporal/skills/temporal-ops/SKILL.md) | Administer and diagnose running Temporal Cloud or self-hosted Temporal Server environments via CLI (temporal, tcld) — not SDK code. |
| [`temporal-serverless`](openinterpreter/plugins/temporal/skills/temporal-serverless/SKILL.md) | Deploy and operate Temporal Workers on serverless compute (AWS Lambda) driven by the Worker Controller Instance (WCI). |

</details>

<details>
<summary><strong><code>test-android-apps</code></strong> — 2 skills · Test Android apps with emulator workflows for reproduction, screenshots, UI inspection, log capture, and performance profiling.</summary>

| Skill | Description |
| --- | --- |
| [`android-emulator-qa`](openinterpreter/plugins/test-android-apps/skills/android-emulator-qa/SKILL.md) | Use when validating Android feature flows in an emulator with adb-driven launch, input, UI-tree inspection, screenshots, and logcat capture. |
| [`android-performance`](openinterpreter/plugins/test-android-apps/skills/android-performance/SKILL.md) | Gather and interpret Android performance evidence on an adb target using Simpleperf CPU profiles, Perfetto or Compose traces, gfxinfo frame data, dumpsys meminfo snapshots, Java heap dumps, and native allocation traces. |

</details>

<details>
<summary><strong><code>twilio-developer-kit</code></strong> — 55 skills · Twilio Skills provide procedural knowledge for AI coding agents — which APIs to use, in what order, and what to avoid. Covers Messaging, Voice, Verify, SendGrid, and 30+ products.</summary>

| Skill | Description |
| --- | --- |
| [`twilio-account-setup`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-account-setup/SKILL.md) | Create and configure a Twilio account from scratch. Covers free trial signup, trial limitations, getting credentials (Account SID and Auth Token), buying a phone number, verifying recipient numbers for trial use, SDK installation, first API... |
| [`twilio-agent-augmentation-architect`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-agent-augmentation-architect/SKILL.md) | Planning skill for augmenting human agents with real-time AI intelligence. Qualifies the developer's use case across coaching, compliance, QA, and routing to recommend the right Conversation Intelligence + Conversation Memory + TaskRouter... |
| [`twilio-agent-connect`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-agent-connect/SKILL.md) | Use when building or integrating Twilio Agent Connect (TAC) to connect third-party LLM agent runtimes with Twilio Voice, Messaging, ConversationRelay, Conversation Memory, Conversation Orchestrator, or Enterprise Knowledge. |
| [`twilio-ai-agent-architect`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-ai-agent-architect/SKILL.md) | Planning skill for AI-powered conversational agents. Qualifies the developer's use case across outcome sophistication, entry point, and customer profile to recommend the right Twilio Conversations architecture and implementation skills. |
| [`twilio-call-recordings`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-call-recordings/SKILL.md) | Record Twilio voice calls correctly. Covers the critical distinction between Record verb (voicemail) and Dial record (call recording), dual-channel for QA, mid-call pause for PCI, Conference recording, and the ConversationRelay workaround. |
| [`twilio-cli-reference`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-cli-reference/SKILL.md) | Twilio CLI reference for managing Twilio resources from the terminal. Covers installation, credential profiles, phone number provisioning, sending SMS and email, webhook configuration, local development with a tunneling service, debugging with... |
| [`twilio-compliance-onboarding`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-compliance-onboarding/SKILL.md) | Registrations required BEFORE Twilio traffic works. Covers messaging programs (A2P 10DLC, toll-free verification, WhatsApp WABA, RCS, short code, alphanumeric sender) and voice trust programs (STIR/SHAKEN, Voice Integrity, Branded Calling... |
| [`twilio-compliance-traffic`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-compliance-traffic/SKILL.md) | Rules you must follow for Twilio messaging and voice traffic. Covers TCPA (consent tiers, quiet hours, DNC), GDPR (EU consent, right to deletion), PCI DSS (payment recording, Pay verb), HIPAA (BAA, PHI), FDCPA (debt collection limits)... |
| [`twilio-conference-calls`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-conference-calls/SKILL.md) | Build multi-party calls using Twilio Conference. Covers warm transfer, cold transfer, coaching (whisper), hold vs mute, participant modes, and supervisor barge. |
| [`twilio-content-template-builder`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-content-template-builder/SKILL.md) | Create, manage, and send message templates using Twilio's Content API. Covers template creation for WhatsApp, SMS, RCS, and MMS; variable usage; WhatsApp Meta approval; and sending templates via ContentSid. |
| [`conversation-intelligence`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-conversation-intelligence/SKILL.md) | Twilio Conversation Intelligence development guide. Use when building real-time or post-call conversation analysis, language operator pipelines, sentiment analysis, agent assist, cross-channel analytics, or querying aggregated conversation... |
| [`twilio-conversation-orchestrator`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-conversation-orchestrator/SKILL.md) | Configure automatic conversation capture and routing with Twilio Conversation Orchestrator. Covers Configuration creation, channel capture rules, grouping types, status timeouts, Memory Store linkage, Intelligence linkage, and conversation... |
| [`twilio-conversations-classic-api`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-conversations-classic-api/SKILL.md) | Build multi-channel messaging experiences using Twilio Conversations (classic) API. Covers creating conversations, adding participants (SMS, WhatsApp, chat), sending messages, and handling webhooks. |
| [`twilio-customer-memory`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-customer-memory/SKILL.md) | Store and retrieve customer context using Twilio Conversation Memory. Covers Memory Store provisioning, profile management, traits, observations, conversation summaries, and semantic Recall. |
| [`twilio-customer-support-architect`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-customer-support-architect/SKILL.md) | Planning skill for building customer service and support systems. Qualifies the developer's needs across the support ladder (self-service → AI agents → contact center), channel mix, and scale to recommend the right Twilio architecture. |
| [`twilio-debugging-observability`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-debugging-observability/SKILL.md) | Debug Twilio integrations and set up production observability. Covers the Console Debugger, Monitor Alerts API, Event Streams for error log streaming, status callback tracking, common error codes, and a systematic debugging workflow. |
| [`twilio-email-deliverability-advisor`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-email-deliverability-advisor/SKILL.md) | Deliverability advisor for the Twilio Email API specifically. Use ONLY when the developer explicitly mentions Twilio Email, comms.twilio.com, or a Twilio (non-SendGrid) email program. |
| [`twilio-email-send`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-email-send/SKILL.md) | Use when the caller has Twilio credentials (Account SID + Auth Token or API Key SID + Secret) and needs to send email via comms.twilio.com/v1/Emails. This is Twilio-native email — NOT SendGrid. |
| [`twilio-enterprise-knowledge`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-enterprise-knowledge/SKILL.md) | Add knowledge retrieval to AI agents using Twilio's Enterprise Knowledge product. Enterprise Knowledge is a centralized, searchable repository of your organization's documents, websites, and content — FAQs, support policies, warranty terms... |
| [`twilio-iam-auth-setup`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-iam-auth-setup/SKILL.md) | Set up and manage Twilio authentication credentials: Auth Tokens, API keys (Standard, Main, Restricted), Access Tokens for client-side SDKs, and credential rotation. Use this skill as a prerequisite foundation before making any Twilio API calls. |
| [`twilio-identity-verification-advisor`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-identity-verification-advisor/SKILL.md) | Planning skill for identity verification and fraud prevention. Qualifies the developer's needs across authentication method, channel selection, fraud risk level, and user experience to recommend the right Twilio Verify + Lookup architecture. |
| [`twilio-lookup-phone-intelligence`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-lookup-phone-intelligence/SKILL.md) | Look up phone number intelligence via Twilio Lookup v2 API. Covers number validation, line type detection (mobile/landline/VoIP), SIM swap detection, caller name, identity match, and SMS pumping risk scoring. |
| [`twilio-marketing-promotions-advisor`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-marketing-promotions-advisor/SKILL.md) | Planning skill for marketing and promotional messaging. Qualifies the developer's campaign needs across channel selection, compliance, audience segmentation, and delivery tracking to recommend the right Twilio messaging architecture. |
| [`twilio-messaging-channel-advisor`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-messaging-channel-advisor/SKILL.md) | Planning skill that helps the developer pick the right Twilio messaging channel — SMS, MMS, RCS, or WhatsApp — for a given use case. |
| [`twilio-messaging-overview`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-messaging-overview/SKILL.md) | Twilio Messaging channel overview and onboarding guide. Covers all channels (SMS, WhatsApp, RCS, Facebook Messenger), the unified Messages API, channel selection guidance, and the recommended setup sequence from first message to production... |
| [`twilio-messaging-services`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-messaging-services/SKILL.md) | Create and configure Twilio Messaging Services for production messaging. Covers sender pools, geo-match, sticky sender, message scheduling, compliance toolkit, SMS pumping protection, link shortening, and intelligent alerts. |
| [`twilio-messaging-webhooks`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-messaging-webhooks/SKILL.md) | Receive and respond to inbound messages and track outbound delivery status via Twilio webhooks — across SMS, MMS, WhatsApp, and RCS. |
| [`twilio-notifications-alerts-advisor`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-notifications-alerts-advisor/SKILL.md) | Planning skill for transactional notifications, alerts, and reminders. Qualifies the developer's needs across urgency, channel selection, delivery confirmation, and fallback patterns to recommend the right Twilio notification architecture. |
| [`twilio-numbers-senders`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-numbers-senders/SKILL.md) | Choose the right Twilio number type and sender BEFORE building. Covers phone numbers (local, toll-free, short code, mobile), alphanumeric sender IDs, WhatsApp senders, RCS agents, international availability, and regulatory bundles. |
| [`twilio-organizations-setup`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-organizations-setup/SKILL.md) | Set up and manage Twilio Organizations for centralized account and user governance. Covers the Organization > Account > Subaccount hierarchy, roles (Owner/Admin/Standard), managed vs independent accounts, domain registration, SSO enforcement... |
| [`twilio-rcs-messaging`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-rcs-messaging/SKILL.md) | Send RCS Business Messages via Twilio. Covers compliance onboarding (7-part US process), sender profile setup, sending rich cards and carousels, SMS fallback, device support (Android + iOS 18 caveats), and common errors. |
| [`twilio-regulatory-compliance-bundles`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-regulatory-compliance-bundles/SKILL.md) | Manage regulatory compliance for international phone numbers. Covers what bundles are, which countries require them, how to create End-Users and Supporting Documents, evaluate and submit bundles, fix evaluation failures, update bundles when... |
| [`twilio-reliability-patterns`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-reliability-patterns/SKILL.md) | Handle rate limits, retries, and failures when building on Twilio at scale. Covers 429 exponential backoff with jitter, per-number throughput limits, StatusCallback resilience, thin-receiver pattern, and fallback chains. |
| [`twilio-security-api-auth`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-security-api-auth/SKILL.md) | Choose the right Twilio authentication method and implement it correctly. Covers Auth Token (testing only), API Keys (production standard), OAuth2 client_credentials (time-limited bearer tokens), Access Tokens (client-side SDKs), and test... |
| [`twilio-security-compliance-hipaa`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-security-compliance-hipaa/SKILL.md) | Configure Twilio accounts for HIPAA compliance. Covers BAA requirements, HIPAA Project designation (self-service and support), eligible services list, per-product requirements (Voice, SMS, ConversationRelay, Conversation Intelligence, Flex... |
| [`twilio-security-hardening`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-security-hardening/SKILL.md) | Secure Twilio applications against common attacks. Covers credential management (API keys vs auth tokens), request validation (webhook signature verification), PCI DSS compliance, HIPAA account requirements, SMS pumping prevention... |
| [`twilio-send-message`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-send-message/SKILL.md) | Send messages via Twilio's Programmable Messaging API across all channels — SMS, MMS, RCS, and WhatsApp. Covers text messages, media, rich content (cards, carousels, buttons), template-based sends, Messaging Services, status callbacks, and... |
| [`twilio-sendgrid-account-setup`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-sendgrid-account-setup/SKILL.md) | Set up a SendGrid account for email delivery. Covers API key creation (SG.-prefix), domain authentication (DKIM/SPF via CNAME records), Single Sender Verification for testing, SDK installation, and the relationship between SendGrid and Twilio... |
| [`twilio-sendgrid-deliverability-advisor`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-sendgrid-deliverability-advisor/SKILL.md) | Diagnostic and advisory skill for email deliverability problems. Use when a developer asks why emails are going to spam, not reaching the inbox, getting blocked, bouncing, or how to improve sender reputation — with or without a specified... |
| [`twilio-sendgrid-email-send`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-sendgrid-email-send/SKILL.md) | Send transactional and bulk email via the SendGrid v3 Mail Send API. Covers single sends, personalized batch sends with dynamic templates, scheduled sends with cancellation, attachments, and sandbox mode for testing. |
| [`twilio-sendgrid-email-settings`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-sendgrid-email-settings/SKILL.md) | Configure SendGrid dynamic templates (Handlebars), tracking settings (opens, clicks, subscriptions), link branding for custom tracking domains, and content types (HTML, plain text, AMP). |
| [`twilio-sendgrid-engagement-quality`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-sendgrid-engagement-quality/SKILL.md) | Monitor email program health with SendGrid Engagement Quality (SEQ) scores. Covers the SEQ API endpoints, the 5 scoring metrics (engagement recency, open rate, bounce classification, bounce rate, spam rate), eligibility requirements, and... |
| [`twilio-sendgrid-inbound-parse`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-sendgrid-inbound-parse/SKILL.md) | Receive inbound email via SendGrid Inbound Parse webhook. Covers MX record setup, parsed vs raw mode, handling attachments, and common pitfalls. |
| [`twilio-sendgrid-suppressions`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-sendgrid-suppressions/SKILL.md) | Manage SendGrid email suppressions: bounces, blocks, spam reports, invalid emails, global unsubscribes, and ASM suppression groups. Covers when and how to remove suppressions, reputation impact, and category-based unsubscribe management. |
| [`twilio-sendgrid-webhooks`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-sendgrid-webhooks/SKILL.md) | Track email delivery and engagement via SendGrid Event Webhooks. Covers all 11 event types (delivery + engagement), webhook handler implementation, ECDSA signature verification, batched event processing, and common debugging patterns. |
| [`twilio-isv-sms-best-practices`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-sms-isv-setup/SKILL.md) | Best practices for ISVs (Independent Software Vendors) building SMS features into multi-tenant SaaS platforms using Twilio. |
| [`twilio-sms-send-message`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-sms-send-message/SKILL.md) | SMS and MMS deep-dive reference. Covers SMS-specific error codes, message filtering troubleshooting ("Messages Being Filtered or Blocked?" diagnostic checklist), MMS media support (US/CA/AU only), and SMS pumping indicators. |
| [`twilio-taskrouter-routing`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-taskrouter-routing/SKILL.md) | Route tasks to agents using Twilio TaskRouter. Covers Workers, Task Queues, Workflows, Reservations, skills-based routing, and common gotchas (hyphen attributes, HAS operator, reservation cascade). |
| [`twilio-verify-send-otp`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-verify-send-otp/SKILL.md) | Send and verify one-time passcodes (OTPs) via Twilio Verify over SMS, RCS, voice, email, or WhatsApp. Covers creating a Verify Service, sending tokens, checking submitted codes, automatic WhatsApp-to-SMS fallback, and service configuration. |
| [`twilio-voice-conversation-relay`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-voice-conversation-relay/SKILL.md) | Build AI-powered voice agents using Twilio ConversationRelay. Handles real-time speech recognition (ASR), text-to-speech (TTS), and bidirectional audio streaming via WebSocket. |
| [`twilio-voice-outbound-calls`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-voice-outbound-calls/SKILL.md) | Make outbound phone calls via Twilio's Programmable Voice REST API. Covers the full voice platform: calls.create(), answering machine detection (AMD), conference-based agent bridging, call recording, status tracking, and SIP Trunking. |
| [`twilio-voice-twiml`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-voice-twiml/SKILL.md) | Build voice call logic using TwiML (Twilio Markup Language). Covers the core verbs (Say, Play, Gather, Dial, Record, Conference), generating TwiML with Python and Node.js SDKs, and a complete inbound call IVR example. |
| [`twilio-webhook-architecture`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-webhook-architecture/SKILL.md) | Design, secure, and operate Twilio webhook endpoints. Covers inbound event handling, status callbacks, signature validation, connection overrides for retry and timeout tuning, local development tunneling, and production hardening. |
| [`twilio-whatsapp-manage-senders`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-whatsapp-manage-senders/SKILL.md) | Create, configure, and manage WhatsApp Business senders via Twilio's Channels Senders API. Covers programmatic sender registration, profile setup, webhook configuration, sender lifecycle statuses, and ISV flows. |
| [`twilio-whatsapp-send-message`](openinterpreter/plugins/twilio-developer-kit/skills/twilio-whatsapp-send-message/SKILL.md) | WhatsApp messaging deep-dive reference. Covers the 24-hour service window rules (free-form vs template mode), sandbox setup for testing, template approval workflow, production sender requirements, and WhatsApp-specific error handling. |

</details>

<details>
<summary><strong><code>vercel</code></strong> — 54 skills · MCP · Build and deploy web apps and agents</summary>

| Skill | Description |
| --- | --- |
| [`agent-browser-verify`](openinterpreter/plugins/vercel/skills/agent-browser-verify/SKILL.md) | Automated browser verification for dev servers. Triggers when a dev server starts to run a visual gut-check with agent-browser — verifies the page loads, checks for console errors, validates key UI elements, and reports pass/fail before continuing. |
| [`agent-browser`](openinterpreter/plugins/vercel/skills/agent-browser/SKILL.md) | Browser automation CLI for AI agents. Use when the user needs to interact with websites, verify dev server output, test web apps, navigate pages, fill forms, click buttons, take screenshots, extract data, or automate any browser task. |
| [`ai-elements`](openinterpreter/plugins/vercel/skills/ai-elements/SKILL.md) | AI Elements component library guidance — pre-built React components for AI interfaces built on shadcn/ui. Use when building chat UIs, message displays, tool call rendering, streaming responses, reasoning panels, or any AI-native interface with... |
| [`ai-gateway`](openinterpreter/plugins/vercel/skills/ai-gateway/SKILL.md) | Vercel AI Gateway expert guidance. Use when configuring model routing, provider failover, cost tracking, or managing multiple AI providers through a unified API. |
| [`ai-generation-persistence`](openinterpreter/plugins/vercel/skills/ai-generation-persistence/SKILL.md) | AI generation persistence patterns — unique IDs, addressable URLs, database storage, and cost tracking for every LLM generation |
| [`ai-sdk`](openinterpreter/plugins/vercel/skills/ai-sdk/SKILL.md) | Vercel AI SDK expert guidance. Use when building AI-powered features — chat interfaces, text generation, structured output, tool calling, agents, MCP integration, streaming, embeddings, reranking, image generation, or working with any LLM provider. |
| [`auth`](openinterpreter/plugins/vercel/skills/auth/SKILL.md) | Authentication integration guidance — Clerk (native Vercel Marketplace), Descope, and Auth0 setup for Next.js applications. Covers middleware auth patterns, sign-in/sign-up flows, and Marketplace provisioning. |
| [`bootstrap`](openinterpreter/plugins/vercel/skills/bootstrap/SKILL.md) | Project bootstrapping orchestrator for repos that depend on Vercel-linked resources (databases, auth, and managed integrations). |
| [`cdn-caching`](openinterpreter/plugins/vercel/skills/cdn-caching/SKILL.md) | Debug Vercel CDN caching — cache hit rate, stale content, revalidation behavior, ISR + PPR, per-request cache reasons (cacheReason), and costs. |
| [`chat-sdk`](openinterpreter/plugins/vercel/skills/chat-sdk/SKILL.md) | Vercel Chat SDK expert guidance. Use when building multi-platform chat bots — Slack, Telegram, Microsoft Teams, Discord, Google Chat, GitHub, Linear — with a single codebase. |
| [`cms`](openinterpreter/plugins/vercel/skills/cms/SKILL.md) | Headless CMS integration guidance — Sanity (native Vercel Marketplace), Contentful, DatoCMS, Storyblok, and Builder.io. Covers studio setup, content modeling, preview mode, revalidation webhooks, and Visual Editing. |
| [`cron-jobs`](openinterpreter/plugins/vercel/skills/cron-jobs/SKILL.md) | Vercel Cron Jobs configuration and best practices. Use when adding, editing, or debugging scheduled tasks in vercel.json. |
| [`deployments-cicd`](openinterpreter/plugins/vercel/skills/deployments-cicd/SKILL.md) | Vercel deployment and CI/CD expert guidance. Use when deploying, promoting, rolling back, inspecting deployments, building with --prebuilt, or configuring CI workflow files for Vercel. |
| [`email`](openinterpreter/plugins/vercel/skills/email/SKILL.md) | Email sending integration guidance — Resend (native Vercel Marketplace) with React Email templates. Covers API setup, transactional emails, domain verification, and template patterns. Use when sending emails from a Vercel-deployed application. |
| [`env-vars`](openinterpreter/plugins/vercel/skills/env-vars/SKILL.md) | Vercel environment variable expert guidance. Use when working with .env files, vercel env commands, OIDC tokens, or managing environment-specific configuration. |
| [`eve`](openinterpreter/plugins/vercel/skills/eve/SKILL.md) | Build durable AI agents and agent-powered applications with the eve framework. Use when creating, editing, or debugging an eve project, or when choosing architecture for a new agent or agent experience that could benefit from eve's... |
| [`geist`](openinterpreter/plugins/vercel/skills/geist/SKILL.md) | Expert guidance for Geist, Vercel's default typography system and font family for precise Next.js interfaces. Use when configuring Geist Sans, Geist Mono, or Geist Pixel, setting up font imports, or applying Vercel typography and aesthetic guidance. |
| [`geistdocs`](openinterpreter/plugins/vercel/skills/geistdocs/SKILL.md) | Expert guidance for Geistdocs, Vercel's documentation template built with Next.js and Fumadocs — MDX authoring, configuration, AI chat, i18n, feedback, deployment. |
| [`investigation-mode`](openinterpreter/plugins/vercel/skills/investigation-mode/SKILL.md) | Orchestrated debugging coordinator. Triggers on frustration signals (stuck, hung, broken, waiting) and systematically triages: runtime logs → workflow status → browser verify → deploy/env. Reports findings at every step. |
| [`json-render`](openinterpreter/plugins/vercel/skills/json-render/SKILL.md) | AI chat response rendering guidance — handling UIMessage parts, tool call displays, streaming states, and structured data presentation. Use when building custom chat UIs, rendering tool results, or troubleshooting AI response display issues. |
| [`knowledge-update`](openinterpreter/plugins/vercel/skills/knowledge-update/SKILL.md) | Corrects outdated LLM knowledge about the Vercel platform and introduces new products. Injected at session start. |
| [`marketplace`](openinterpreter/plugins/vercel/skills/marketplace/SKILL.md) | Vercel Marketplace expert guidance — discovering, installing, and managing third-party integrations via the `vercel integration` CLI. |
| [`micro`](openinterpreter/plugins/vercel/skills/micro/SKILL.md) | Expert guidance for micro — asynchronous HTTP microservices framework by Vercel. Use when building lightweight HTTP servers, API endpoints, or microservices using the micro library. |
| [`microfrontends`](openinterpreter/plugins/vercel/skills/microfrontends/SKILL.md) | Guide for building, configuring, and deploying microfrontends on Vercel. Use this skill when the user mentions microfrontends, multi-zones, splitting an app across teams, independent deployments, cross-app routing, incremental migration... |
| [`ncc`](openinterpreter/plugins/vercel/skills/ncc/SKILL.md) | Expert guidance for @vercel/ncc — a simple CLI for compiling Node.js modules into a single file with all dependencies included. Use when bundling serverless functions, CLI tools, or any Node.js project into a self-contained file. |
| [`next-cache-components`](openinterpreter/plugins/vercel/skills/next-cache-components/SKILL.md) | Next.js 16 Cache Components guidance — PPR, use cache directive, cacheLife, cacheTag, updateTag, and migration from unstable_cache. Use when implementing partial prerendering, caching strategies, or migrating from older Next.js cache patterns. |
| [`next-forge`](openinterpreter/plugins/vercel/skills/next-forge/SKILL.md) | next-forge expert guidance — production-grade Turborepo monorepo SaaS starter by Vercel. Use when working in a next-forge project, scaffolding with `npx next-forge init`, or editing @repo/* workspace packages. |
| [`next-upgrade`](openinterpreter/plugins/vercel/skills/next-upgrade/SKILL.md) | Upgrade Next.js to the latest version following official migration guides and codemods. Use when upgrading Next.js versions, running codemods, or migrating between major releases. |
| [`nextjs`](openinterpreter/plugins/vercel/skills/nextjs/SKILL.md) | Next.js App Router expert guidance. Use when building, debugging, or architecting Next.js applications — routing, Server Components, Server Actions, Cache Components, layouts, middleware/proxy, data fetching, rendering strategies, and... |
| [`observability`](openinterpreter/plugins/vercel/skills/observability/SKILL.md) | Vercel Observability expert guidance — Drains (logs, traces, speed insights, web analytics), Web Analytics, Speed Insights, runtime logs, custom events, OpenTelemetry integration, and monitoring dashboards. |
| [`payments`](openinterpreter/plugins/vercel/skills/payments/SKILL.md) | Stripe payments integration guidance — native Vercel Marketplace setup, checkout sessions, webhook handling, subscription billing, and the Stripe SDK. Use when implementing payments, subscriptions, or processing transactions. |
| [`react-best-practices`](openinterpreter/plugins/vercel/skills/react-best-practices/SKILL.md) | React best-practices reviewer for TSX files. Triggers after editing multiple TSX components to run a condensed quality checklist covering component structure, hooks usage, accessibility, performance, and TypeScript patterns. |
| [`routing-middleware`](openinterpreter/plugins/vercel/skills/routing-middleware/SKILL.md) | Vercel Routing Middleware guidance — request interception before cache, rewrites, redirects, personalization. Works with any framework. Supports Edge, Node.js, and Bun runtimes. Use when intercepting requests at the platform level. |
| [`runtime-cache`](openinterpreter/plugins/vercel/skills/runtime-cache/SKILL.md) | Vercel Runtime Cache API guidance — ephemeral per-region key-value cache with tag-based invalidation. Shared across Functions, Routing Middleware, and Builds. Use when implementing caching strategies beyond framework-level caching. |
| [`satori`](openinterpreter/plugins/vercel/skills/satori/SKILL.md) | Expert guidance for Satori — Vercel's library that converts HTML and CSS to SVG, commonly used to generate dynamic OG images for Next.js and other frameworks. |
| [`shadcn`](openinterpreter/plugins/vercel/skills/shadcn/SKILL.md) | shadcn/ui expert guidance — CLI, component installation, composition patterns, custom registries, theming, Tailwind CSS integration, and high-quality interface design. |
| [`sign-in-with-vercel`](openinterpreter/plugins/vercel/skills/sign-in-with-vercel/SKILL.md) | Sign in with Vercel guidance — OAuth 2.0/OIDC identity provider for user authentication via Vercel accounts. Use when implementing user login with Vercel as the identity provider. |
| [`swr`](openinterpreter/plugins/vercel/skills/swr/SKILL.md) | SWR data-fetching expert guidance. Use when building React apps with client-side data fetching, caching, revalidation, mutations, optimistic UI, pagination, or infinite loading using the SWR library. |
| [`turbopack`](openinterpreter/plugins/vercel/skills/turbopack/SKILL.md) | Turbopack expert guidance. Use when configuring the Next.js bundler, optimizing HMR, debugging build issues, or understanding the Turbopack vs Webpack differences. |
| [`turborepo`](openinterpreter/plugins/vercel/skills/turborepo/SKILL.md) | Turborepo expert guidance. Use when setting up or optimizing monorepo builds, configuring task caching, remote caching, parallel execution, or the --affected flag for incremental CI. |
| [`v0-dev`](openinterpreter/plugins/vercel/skills/v0-dev/SKILL.md) | v0 by Vercel expert guidance. Use when discussing AI code generation, generating UI components from prompts, v0 CLI usage, v0 SDK/API integration, or integrating v0 into development workflows with GitHub and Vercel deployment. |
| [`vercel-agent`](openinterpreter/plugins/vercel/skills/vercel-agent/SKILL.md) | Vercel Agent guidance — AI-powered code review, incident investigation, and SDK installation. Automates PR analysis and anomaly debugging. Use when configuring or understanding Vercel's AI development tools. |
| [`vercel-api`](openinterpreter/plugins/vercel/skills/vercel-api/SKILL.md) | Vercel app and REST API expert guidance. Use when the agent needs live access to Vercel projects, deployments, environment variables, domains, logs, or documentation through the connected Vercel app or REST API. |
| [`vercel-cli`](openinterpreter/plugins/vercel/skills/vercel-cli/SKILL.md) | Vercel CLI expert guidance. Use when deploying, managing environment variables, linking projects, viewing logs, querying metrics, managing domains, or interacting with the Vercel platform from the command line. |
| [`vercel-connect`](openinterpreter/plugins/vercel/skills/vercel-connect/SKILL.md) | Vercel Connect expert guidance — securely obtain scoped OAuth tokens for third-party services (Slack, GitHub, MCP servers, OAuth, Snowflake) on behalf of apps or users via Vercel OIDC. |
| [`vercel-firewall`](openinterpreter/plugins/vercel/skills/vercel-firewall/SKILL.md) | Vercel Firewall expert guidance — automatic DDoS mitigation, the Vercel WAF (custom rules, IP blocking, managed rulesets, rate limiting), Attack Mode, system bypass, bot management, and the `vercel firewall` CLI. |
| [`vercel-flags`](openinterpreter/plugins/vercel/skills/vercel-flags/SKILL.md) | Vercel Flags guidance — feature flags platform with unified dashboard, Flags Explorer, gradual rollouts, A/B testing, and provider adapters. Use when implementing feature flags, experimentation, or staged rollouts. |
| [`vercel-functions`](openinterpreter/plugins/vercel/skills/vercel-functions/SKILL.md) | Vercel Functions expert guidance — Serverless Functions, Edge Functions, Fluid Compute, streaming, Cron Jobs, and runtime configuration. Use when configuring, debugging, or optimizing server-side code running on Vercel. |
| [`vercel-queues`](openinterpreter/plugins/vercel/skills/vercel-queues/SKILL.md) | Vercel Queues guidance (public beta) — durable event streaming with topics, consumer groups, retries, and delayed delivery. $0.60/1M ops. Powers Workflow DevKit. Use when building async processing, fan-out patterns, or event-driven architectures. |
| [`vercel-sandbox`](openinterpreter/plugins/vercel/skills/vercel-sandbox/SKILL.md) | Vercel Sandbox guidance — ephemeral Firecracker microVMs for running untrusted code safely. Supports AI agents, code generation, and experimentation. Use when executing user-generated or AI-generated code in isolation. |
| [`vercel-services`](openinterpreter/plugins/vercel/skills/vercel-services/SKILL.md) | Vercel Services — deploy multiple services within a single Vercel project. Use for monorepo layouts or when combining a backend (Python, Go) with a frontend (Next.js, Vite) in one deployment. |
| [`vercel-storage`](openinterpreter/plugins/vercel/skills/vercel-storage/SKILL.md) | Vercel storage expert guidance — Blob, Edge Config, and Marketplace storage (Neon Postgres, Upstash Redis). Use when choosing, configuring, or using data storage with Vercel applications. |
| [`verification`](openinterpreter/plugins/vercel/skills/verification/SKILL.md) | Full-story verification — infers what the user is building, then verifies the complete flow end-to-end: browser → API → data → response. Triggers on dev server start and 'why isn't this working' signals. |
| [`workflow`](openinterpreter/plugins/vercel/skills/workflow/SKILL.md) | Vercel Workflow DevKit (WDK) expert guidance. Use when building durable workflows, long-running tasks, API routes or agents that need pause/resume, retries, step-based execution, or crash-safe orchestration with Vercel Workflow. |

</details>

<details>
<summary><strong><code>zoom</code></strong> — 53 skills · MCP · Smart meeting insights from Zoom</summary>

| Skill | Description |
| --- | --- |
| [`build-zoom-bot`](openinterpreter/plugins/zoom/skills/build-zoom-bot/SKILL.md) | Use when building bots. |
| [`build-zoom-meeting-app`](openinterpreter/plugins/zoom/skills/build-zoom-meeting-app/SKILL.md) | Use when embedding meetings. |
| [`choose-zoom-approach`](openinterpreter/plugins/zoom/skills/choose-zoom-approach/SKILL.md) | Use when choosing architecture. |
| [`zoom-cobrowse-sdk`](openinterpreter/plugins/zoom/skills/cobrowse-sdk/SKILL.md) | Use when using Cobrowse. |
| [`zoom-contact-center-android`](openinterpreter/plugins/zoom/skills/contact-center/android/SKILL.md) | Zoom Contact Center SDK for Android. Use for native Android chat/video/ZVA/scheduled callback integrations, campaign mode, service lifecycle, and rejoin handling. |
| [`zoom-contact-center-ios`](openinterpreter/plugins/zoom/skills/contact-center/ios/SKILL.md) | Zoom Contact Center SDK for iOS. Use for native iOS chat/video/ZVA/scheduled callback integrations, app lifecycle bridging, rejoin flow, and callback handling. |
| [`build-zoom-contact-center-app`](openinterpreter/plugins/zoom/skills/contact-center/SKILL.md) | Use when using Contact Center. |
| [`zoom-contact-center-web`](openinterpreter/plugins/zoom/skills/contact-center/web/SKILL.md) | Zoom Contact Center SDK for Web. Use for web chat/video/campaign embeds, engagement event handling, app-context integrations, and Smart Embed postMessage workflows. |
| [`debug-zoom-integration`](openinterpreter/plugins/zoom/skills/debug-zoom-integration/SKILL.md) | Use when isolating failures. |
| [`debug-zoom`](openinterpreter/plugins/zoom/skills/debug-zoom/SKILL.md) | Use when debugging issues. |
| [`zoom-general`](openinterpreter/plugins/zoom/skills/general/SKILL.md) | Use when comparing products. |
| [`zoom-meeting-sdk-android`](openinterpreter/plugins/zoom/skills/meeting-sdk/android/SKILL.md) | Zoom Meeting SDK for Android native apps. Use when embedding Zoom meetings in Android with default/custom UI, PKCE + SDK auth, join/start flows, and Meeting SDK API integration. |
| [`zoom-meeting-sdk-electron`](openinterpreter/plugins/zoom/skills/meeting-sdk/electron/SKILL.md) | Zoom Meeting SDK for Electron desktop applications. Use when embedding Zoom meetings in an Electron app with the Node addon wrapper, JWT auth, join/start flows, settings controllers, and raw data integration. |
| [`zoom-meeting-sdk-ios`](openinterpreter/plugins/zoom/skills/meeting-sdk/ios/SKILL.md) | Zoom Meeting SDK for iOS native apps. Use when embedding Zoom meetings in iOS with default/custom UI, PKCE + SDK auth, host start with ZAK, and mobile lifecycle handling. |
| [`zoom-meeting-sdk-linux`](openinterpreter/plugins/zoom/skills/meeting-sdk/linux/SKILL.md) | Zoom Meeting SDK for Linux - C++ headless meeting bots with raw audio/video access, transcription, recording, and AI integration for server-side automation |
| [`zoom-meeting-sdk-macos`](openinterpreter/plugins/zoom/skills/meeting-sdk/macos/SKILL.md) | Zoom Meeting SDK for macOS native apps. Use when embedding Zoom meetings in macOS with default/custom UI, PKCE + SDK auth, host start/join flows, and desktop meeting feature controllers. |
| [`zoom-meeting-sdk-react-native`](openinterpreter/plugins/zoom/skills/meeting-sdk/react-native/SKILL.md) | Zoom Meeting SDK for React Native. Use when embedding Zoom meetings in React Native iOS/Android apps with @zoom/meetingsdk-react-native, JWT auth, join/start flows, platform setup, and native bridge troubleshooting. |
| [`build-zoom-meeting-sdk-app`](openinterpreter/plugins/zoom/skills/meeting-sdk/SKILL.md) | Use when using Meeting SDK. |
| [`zoom-meeting-sdk-unreal`](openinterpreter/plugins/zoom/skills/meeting-sdk/unreal/SKILL.md) | Zoom Meeting SDK for Unreal Engine wrapper integrations. Use when building Unreal projects that embed Zoom meetings with C++ and Blueprint wrappers, including wrapper-to-SDK mapping concerns. |
| [`zoom-meeting-sdk-web-client-view`](openinterpreter/plugins/zoom/skills/meeting-sdk/web/client-view/SKILL.md) | Zoom Meeting SDK Web - Client View. Full-page Zoom meeting experience with the familiar Zoom interface. Uses ZoomMtg global singleton with callback-based API. Ideal for quick integration with minimal customization. |
| [`zoom-meeting-sdk-web-component-view`](openinterpreter/plugins/zoom/skills/meeting-sdk/web/component-view/SKILL.md) | Zoom Meeting SDK Web - Component View. Embeddable Zoom meeting components with Promise-based API for flexible integration. Ideal for React/Vue/Angular apps and custom layouts. |
| [`zoom-meeting-sdk-web`](openinterpreter/plugins/zoom/skills/meeting-sdk/web/SKILL.md) | Zoom Meeting SDK for Web - Embed Zoom meeting capabilities into web applications. Two integration options: Client View (full-page, familiar Zoom UI) and Component View (embeddable, Promise-based API). |
| [`zoom-meeting-sdk-windows`](openinterpreter/plugins/zoom/skills/meeting-sdk/windows/SKILL.md) | Zoom Meeting SDK for Windows - Native C++ SDK for embedding Zoom meetings into Windows desktop applications. Supports custom UI architecture with raw video/audio data, headless bots, and deep integration with meeting features. |
| [`zoom-oauth`](openinterpreter/plugins/zoom/skills/oauth/SKILL.md) | Use when implementing OAuth. |
| [`build-zoom-phone-integration`](openinterpreter/plugins/zoom/skills/phone/SKILL.md) | Use when building Phone. |
| [`plan-zoom-integration`](openinterpreter/plugins/zoom/skills/plan-zoom-integration/SKILL.md) | Use when planning Zoom integrations. |
| [`plan-zoom-product`](openinterpreter/plugins/zoom/skills/plan-zoom-product/SKILL.md) | Use when choosing products. |
| [`probe-sdk`](openinterpreter/plugins/zoom/skills/probe-sdk/SKILL.md) | Use when using Probe SDK. |
| [`build-zoom-rest-api-app`](openinterpreter/plugins/zoom/skills/rest-api/SKILL.md) | Use when calling REST APIs. |
| [`rivet-sdk`](openinterpreter/plugins/zoom/skills/rivet-sdk/SKILL.md) | Use when using Rivet SDK. |
| [`zoom-rtms`](openinterpreter/plugins/zoom/skills/rtms/SKILL.md) | Use when using RTMS. |
| [`scribe`](openinterpreter/plugins/zoom/skills/scribe/SKILL.md) | Use when using Scribe. |
| [`setup-zoom-oauth`](openinterpreter/plugins/zoom/skills/setup-zoom-oauth/SKILL.md) | Use when setting up OAuth. |
| [`start`](openinterpreter/plugins/zoom/skills/start/SKILL.md) | Use when starting Zoom work. |
| [`build-zoom-team-chat-app`](openinterpreter/plugins/zoom/skills/team-chat/SKILL.md) | Use when building Team Chat. |
| [`ui-toolkit`](openinterpreter/plugins/zoom/skills/ui-toolkit/SKILL.md) | Use when using Zoom UI Toolkit. |
| [`zoom-video-sdk-android`](openinterpreter/plugins/zoom/skills/video-sdk/android/SKILL.md) | Zoom Video SDK for Android native apps. Use when building custom Android video experiences with full UI control, session tokens, raw media options, and event-driven participant state. |
| [`zoom-video-sdk-flutter`](openinterpreter/plugins/zoom/skills/video-sdk/flutter/SKILL.md) | Zoom Video SDK for Flutter. Use when building custom video session apps in Flutter with flutter_zoom_videosdk, event-driven architecture, session lifecycle handling, and mobile platform integration patterns. |
| [`zoom-video-sdk-ios`](openinterpreter/plugins/zoom/skills/video-sdk/ios/SKILL.md) | Zoom Video SDK for iOS native apps. Use when building custom iOS video sessions with full UI control, token-based session auth, and event-driven media/participant flows. |
| [`zoom-video-sdk-linux`](openinterpreter/plugins/zoom/skills/video-sdk/linux/SKILL.md) | Zoom Video SDK for Linux - C++ headless bots, raw audio/video capture/injection, Qt/GTK integration, Docker support |
| [`zoom-video-sdk-macos`](openinterpreter/plugins/zoom/skills/video-sdk/macos/SKILL.md) | Zoom Video SDK for macOS native desktop apps. Use when building custom macOS video sessions with native UI control, tokenized join, and desktop-oriented media/device workflows. |
| [`zoom-video-sdk-react-native`](openinterpreter/plugins/zoom/skills/video-sdk/react-native/SKILL.md) | Zoom Video SDK for React Native. Use when building custom mobile video session experiences with @zoom/react-native-videosdk, event listeners, helper-based APIs, and backend JWT token flows. |
| [`build-zoom-video-sdk-app`](openinterpreter/plugins/zoom/skills/video-sdk/SKILL.md) | Use when using Video SDK. |
| [`zoom-video-sdk-unity`](openinterpreter/plugins/zoom/skills/video-sdk/unity/SKILL.md) | Zoom Video SDK for Unity wrapper integrations. Use when building custom Unity-based video session experiences and mapping Unity scene/UI state to Video SDK events. |
| [`zoom-video-sdk-web`](openinterpreter/plugins/zoom/skills/video-sdk/web/SKILL.md) | Zoom Video SDK for Web - JavaScript/TypeScript integration for browser-based video sessions, real-time communication, screen sharing, recording, and live transcription |
| [`zoom-video-sdk-windows`](openinterpreter/plugins/zoom/skills/video-sdk/windows/SKILL.md) | Zoom Video SDK for Windows - C++ integration for video sessions, raw audio/video capture, screen sharing, recording, and real-time communication |
| [`zoom-virtual-agent-android`](openinterpreter/plugins/zoom/skills/virtual-agent/android/SKILL.md) | Zoom Virtual Agent Android integration via WebView. Use for Java/Kotlin bridge callbacks, native URL handling, support_handoff relay, and lifecycle-safe embedding. |
| [`zoom-virtual-agent-ios`](openinterpreter/plugins/zoom/skills/virtual-agent/ios/SKILL.md) | Zoom Virtual Agent iOS integration via WKWebView. Use for Swift/Objective-C script injection, message handlers, support_handoff relay, and URL routing policies. |
| [`build-zoom-virtual-agent`](openinterpreter/plugins/zoom/skills/virtual-agent/SKILL.md) | Use when using Virtual Agent. |
| [`zoom-virtual-agent-web`](openinterpreter/plugins/zoom/skills/virtual-agent/web/SKILL.md) | Zoom Virtual Agent SDK for web embeds. Use for campaign or entry ID chat launch, event-driven controls, user context updates, and CSP-safe deployment. |
| [`setup-zoom-webhooks`](openinterpreter/plugins/zoom/skills/webhooks/SKILL.md) | Use when building Zoom webhooks. |
| [`setup-zoom-websockets`](openinterpreter/plugins/zoom/skills/websockets/SKILL.md) | Use when building Zoom WebSockets. |
| [`zoom-apps-sdk`](openinterpreter/plugins/zoom/skills/zoom-apps-sdk/SKILL.md) | Use when using Apps SDK. |

</details>

<details>
<summary><strong><code>zotero</code></strong> — 1 skill · Work with Zotero from Codex: search your library, export BibTeX, insert citations, and import references through the Zotero desktop app.</summary>

| Skill | Description |
| --- | --- |
| [`Zotero`](openinterpreter/plugins/zotero/skills/zotero/SKILL.md) | Use Zotero Desktop from Codex to enable/probe the local API, search a local Zotero library, list items/collections/tags, export BibTeX, insert citation keys into LaTeX or Markdown drafts, read indexed full text when requested, and import... |

</details>

---

## Quick Restore & Setup

### Windows (PowerShell)

```powershell
git clone https://github.com/Dreamthe2nd/antigravity-setup.git
cd antigravity-setup

# Restore Antigravity community plugins + standalone skills + MCP template
.\scripts\install.ps1

# Or restore everything (Marketplace plugins, Android Studio, Cursor, and OpenInterpreter skills too)
.\scripts\install.ps1 -All
```

### Post-Restore Steps
1. **Configure API keys:** Edit `~/.gemini/config/mcp_config.json` and replace `YOUR_STITCH_API_KEY` with your real Stitch API key.
2. **Sign in to Marketplace plugins:** If you prefer managed auto-updates over local copies, install the 28 official/partner plugins listed in [`config/marketplace-plugins.json`](config/marketplace-plugins.json) from the Antigravity **Plugins Manager** and authenticate each OAuth provider.
3. **Optional automations:** Copy `automations/*/sidecar.example.json` to `~/.gemini/config/sidecars/<name>/sidecar.json`, replace `<PRIMARY_VAULT_PATH>`, `<LINKED_VAULT_PATH>`, and `<SIDECAR_DIR>`, and set `VAULT_PATH` / `OLLAMA_URL` / `VISION_MODEL` if running `vault_universal_linker.py`.
