# Antigravity Setup — Skills, Plugins, MCP Servers & Automations

A sanitized, portable backup and reference catalog of an **Antigravity** agent configuration: **34 community/custom plugins**, **28 official/partner Marketplace plugins**, **2 standalone skills**, **13 MCP server integrations**, **custom scheduled automations**, and **theme/settings templates**.

> **Privacy note:** All API keys, OAuth tokens, local usernames, absolute paths, hostnames, email addresses, and personal vault caches have been stripped or replaced with placeholders (`*.example.json`).

---

## Repository Structure

```text
antigravity-setup/
├── plugins/                     # 34 community & custom Antigravity plugins (full source)
├── skills/                      # 2 standalone global skills (anatomy, find-skills)
├── mcp/
│   ├── mcp_config.example.json  # Global MCP server template (Stitch, Awwwards)
│   └── marketplace-mcps.json    # Reference list of 11 Marketplace plugin MCP servers
├── config/
│   ├── marketplace-plugins.json # Manifest of all 28 official/partner Marketplace plugins
│   ├── config.example.json      # Sanitized user settings & dark theme preset
│   ├── import_manifest.json     # Imported skill bundles
│   └── skill-lock.json          # Upstream GitHub sources for standalone skills
├── automations/
│   ├── summarize-and-document/  # Scheduled chat & project documentation sidecar template
│   └── weekly-vault-sync/       # Dual-vault sync + local PDF/image/Office TF-IDF linker
└── scripts/
    └── install.ps1              # Windows PowerShell restore script
```

---

## MCP Servers

### Global MCP Servers (`mcp/mcp_config.example.json`)

| Server | Transport | Setup |
| --- | --- | --- |
| **Stitch** | Remote (`https://stitch.googleapis.com/mcp`) | Set `X-Goog-Api-Key` to your Stitch API key |
| **Awwwards** | Stdio (`npx -y awwwards-mcp`) | Runs via `npx` (requires Node.js LTS) |

### Plugin-Bundled MCP Servers (`mcp/marketplace-mcps.json`)

Installed automatically when their corresponding Marketplace plugin is enabled:

- **Canva** (`https://mcp.canva.com/mcp`)
- **Figma** (`https://mcp.figma.com/mcp`)
- **Gemini API Docs** (`https://gemini-api-docs-mcp.dev`)
- **Granola** (`https://mcp.granola.ai/mcp`)
- **Mobbin** (`https://api.mobbin.com/mcp`)
- **Netlify** (`https://mcp.netlify.com/mcp`)
- **Scientific Literature** (`citations_viewer_mcp`, `dataset_viewer` — local sidecars)
- **Spacefast** (`https://mcp.spacefast.com`)
- **Structural Biology** (`structure_viewer` — local sidecar)
- **VirusTotal** (`https://ai.virustotal.com/mcp`)
- **Wispr Flow** (`https://api.wisprflow.ai/connect/mcp`)

---

## Community & Custom Plugins (`plugins/` — 34 included)

### Motion, 3D & WebGL Shaders
| Plugin | Skills / Components | Description |
| --- | --- | --- |
| `animejs` | `animejs` | Lightweight JS animation engine for CSS, SVG, and DOM |
| `barbajs` | `barbajs` | Fluid PJAX page transitions for multi-page sites |
| `curtainsjs` | `curtainsjs` | Interactive WebGL textured planes from DOM media |
| `gsap` | `gsap-core`, `gsap-frameworks`, `gsap-performance`, `gsap-plugins`, `gsap-react`, `gsap-scrolltrigger`, `gsap-timeline`, `gsap-utils` | Full official GreenSock (GSAP) skill suite |
| `instagram-motion-reels` | `expensive-ui-motion`, `logo-reveal-motion`, `portfolio-intro-motion` | UI motion rules, logo reveals, and portfolio intro choreography |
| `lenis` | `lenis` | Smooth scrolling synced with GSAP ScrollTrigger and WebGL |
| `liquid-glass-js` | `liquid-glass-js` | WebGL Liquid Glass UI refraction, dispersion, and blur |
| `liquid-logo` | `liquid-logo` | Real-time animated liquid-metal/chrome logo shaders |
| `ogl` | `ogl` | Ultra-lightweight WebGL library and fullscreen GLSL shaders |
| `postprocessing` | `postprocessing` | Three.js / R3F post-processing (Bloom, DOF, Chromatic Aberration) |
| `r3f-scroll-rig` | `r3f-scroll-rig` | Sync 3D React Three Fiber meshes with HTML DOM on scroll |
| `react-three-fiber` | `react-three-fiber` | Declarative 3D WebGL scenes in React/Next.js with Three.js & Drei |
| `reanimate` | `reanimate` | Frame-by-frame reverse-engineering and verification of UI animations |
| `shadergradient` | `shadergradient` | Animated 3D WebGL shader gradients for React/Next.js |
| `threeui` | `threeui` | Interactive 3D/WebGL UI components from ThreeUI Community |

### UI Libraries, Design Systems & Visual Craft
| Plugin | Skills / Components | Description |
| --- | --- | --- |
| `hallmark` | `hallmark` | Editorial-quality web design skill to avoid generic AI layouts |
| `impeccable` | `impeccable` | Design vocabulary for steering, auditing, and polishing interfaces |
| `kokonutui` | `kokonutui-install-component` | 100+ open-source React components for AI chat & agents |
| `motionsites-ai` | `motionsites-ai` | Structured prompt patterns for motion-rich SaaS & landing pages |
| `nateherk-design` | `scroll-craft` | Scroll-driven interactive landing pages with full design floor |
| `react-bits` | `react-bits` | Animated React/Next.js text, background, and UI components |
| `shadcn-ui` | `shadcn`, `migrate-radix-to-base` | Official shadcn/ui component management & Radix-to-Base UI migration |
| `skiper-ui` | `skiper-ui` | Uncommon animated shadcn/ui components with Tailwind & Motion |
| `taste-skill` | `taste-skill` | Visual taste, art direction, and browser verification assets |
| `ui-sdk` | `ui-sdk` | Headless UI behaviors (`@ui-sdk/core`) for focus, keyboard & ARIA |
| `ui-ux-pro-max` | `ui-ux-pro-max`, `design`, `design-system`, `brand`, `ui-styling`, `banner-design`, `slides` | Design systems, token architecture, branding, banners & HTML slides |
| `vengeance-ui` | `vengeance-ui` | Copy-paste animated React/Tailwind landing page components |
| `watermelon-ui` | `watermelon-ui`, `make-interfaces-feel-better` | Free, source-backed React UI blocks, dashboards & polish |

### Engineering, Security, Productivity & Customization
| Plugin | Skills / Components | Description |
| --- | --- | --- |
| `cloudflare-security-audit` | `cloudflare-security-audit` | Multi-phase security audit workflow with verified findings |
| `obsidian` | `obsidian-markdown`, `obsidian-bases`, `json-canvas`, `obsidian-cli`, `obsidian-headless`, `defuddle`, `knap` | Complete Obsidian vault toolkit (Markdown, Bases, Canvas, CLI, templates) |
| `ponytail` | `ponytail`, `ponytail-audit`, `ponytail-debt`, `ponytail-gain`, `ponytail-help`, `ponytail-review` | Pragmatic YAGNI & simplicity-first coding and code review suite |
| `superpowers` | 15 workflow skills (`brainstorming`, `writing-plans`, `executing-plans`, `systematic-debugging`, `test-driven-development`, `subagent-driven-development`, `verification-before-completion`, etc.) | End-to-end disciplined software engineering workflow |
| `atelier-observatory` | UI Theme | Warm golden-hour umber, amber gold, and misty cyan dark theme |
| `atom` | Lifecycle Hooks | Pixel mascot for the Antigravity CLI status line |

---

## Standalone Global Skills (`skills/` — 2 included)

| Skill | Upstream Source | Description |
| --- | --- | --- |
| `anatomy` | `wheresryan22/anatomy` | Structural inspection & reference anatomy skill |
| `find-skills` | `vercel-labs/skills` | Discover and install new agent skills |

---

## Official & Partner Marketplace Plugins (`config/marketplace-plugins.json` — 28 cataloged)

Install these directly from the Antigravity Plugins Manager instead of vendoring official bundles:

- **Google Workspace:** `gmail`, `gcalendar`, `gdocs`, `gdrive`, `gsheets`, `gslides`
- **Google Platforms & Web:** `android-cli-plugin`, `firebase`, `gemini-api`, `modern-web-guidance-plugin`
- **Design, Media & Publishing:** `canva`, `figma`, `mobbin`, `netlify`, `spacefast`
- **Meetings & Security:** `granola`, `wispr-flow`, `virustotal`
- **Science:** `science-overview`, `chemistry`, `genomics`, `scientific-literature`, `structural-biology`
- **Robotics:** `robotics-overview`, `robotics-hardware-design`, `robotics-planning-and-control`, `robotics-simulation`, `human-robot-interaction`

---

## Custom Automations (`automations/`)

1. **`summarize-and-document`** — Weekly scheduled sidecar that reviews unlinked conversations, builds project/conversation hubs, and saves structured documentation into an Obsidian vault.
2. **`weekly-vault-sync`** — Weekly dual-vault sync & conceptual linker (`vault_universal_linker.py`) that:
   - Extracts text locally from PDFs (`pymupdf`), Office docs (`.pptx`/`.docx`/`.xlsx`), JSON/Canvas files, and images (local Ollama `moondream` vision model with 30-day caching).
   - Builds TF-IDF similarity links across notes and media and exports a compact 1-line-per-file `vault_digest.txt` for low-token LLM cross-linking.
   - Configure via environment variables: `VAULT_PATH`, `OLLAMA_URL`, and `VISION_MODEL`.

---

## Quick Restore

### Windows (PowerShell)

```powershell
git clone https://github.com/Dreamthe2nd/antigravity-setup.git
cd antigravity-setup
.\scripts\install.ps1
```

Then:
1. Edit `~/.gemini/config/mcp_config.json` and replace `YOUR_STITCH_API_KEY` with your real API key.
2. Open the Antigravity **Plugins Manager** and install any desired official/partner plugins listed in `config/marketplace-plugins.json`.
3. Optionally copy `automations/*/sidecar.example.json` to `~/.gemini/config/sidecars/<name>/sidecar.json` and replace `<PRIMARY_VAULT_PATH>`, `<LINKED_VAULT_PATH>`, and `<SIDECAR_DIR>` with your local paths.
