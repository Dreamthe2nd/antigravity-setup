# Antigravity & AI Agent Setup — 1,003 Skills, 124 Plugins & 45 MCP Servers

A complete, sanitized, portable archive and reference catalog of my entire multi-agent ecosystem across **Antigravity**, **Android Studio**, **Cursor**, **OpenInterpreter / Codex**, and **VS Code**:

- **1,003 `SKILL.md` skills** across every tool and plugin suite
- **124 plugins** (34 Antigravity community/custom + 28 Antigravity official/partner Marketplace + 62 OpenInterpreter/Codex plugins)
- **45 MCP server integrations** (2 global Antigravity MCPs + 11 Antigravity Marketplace plugin MCPs + 31 OpenInterpreter/Codex plugin MCPs + 1 VS Code Agent Host MCP)
- **2 custom scheduled automations** & **sanitized settings/theme templates**

> **Privacy note:** All API keys, OAuth tokens, local usernames, absolute user paths, hostnames, email addresses, machine UUIDs, compiled binaries, and personal vault caches have been stripped or replaced with placeholders (`*.example.json`).

---

## Inventory at a Glance

| Directory | Contents | Skills (`SKILL.md`) | Files |
| --- | --- | ---: | ---: |
| `plugins/` | 34 Antigravity community & custom plugins (motion, 3D, UI, engineering, Obsidian, theme, mascot) | 74 | 2,599 |
| `marketplace-plugins/` | 28 official & partner Antigravity Marketplace plugins (Workspace, Firebase, Science, Robotics, Design) | 294 | 1,888 |
| `builtin/` | Antigravity built-in skills & `swarm` plugin | 21 | 56 |
| `skills/` | Standalone skills (`anatomy`, `find-skills`, 8 Awwwards skills, `motion-authoring`, `recreate`, `vercel-react-best-practices`, `web-design-guidelines`, `atom-skin-creator`) | 15 | 287 |
| `android-studio/skills/` | Android Studio skills (Jetpack Compose, Firebase, ML Kit GenAI, CameraX, Wear OS, Security) | 44 | 493 |
| `cursor/skills/` | Cursor agent skills (`create-skill`, `create-hook`, `create-rule`, `split-to-prs`, etc.) | 13 | 24 |
| `openinterpreter/` | 7 Codex/OpenInterpreter system skills + 62 plugins (with 31 `.mcp.json` configs) | 542 | 5,439 |
| `mcp/` | Sanitized global MCP template + aggregated MCP indexes across all ecosystems | — | 4 |
| `config/` | Sanitized Antigravity desktop, Antigravity CLI, Atom mascot, VS Code Agent Host configs & manifests | — | 7 |
| `automations/` | Generalized scheduled sidecar templates & local vault TF-IDF/vision linker | — | 3 |
| `scripts/` | Windows PowerShell restore script (`install.ps1`) | — | 1 |
| **Total** | | **1,003** | **10,801+** |

---

## MCP Servers (45 Integrations)

### 1. Global Antigravity MCPs (`mcp/mcp_config.example.json`)
- **Stitch** (`https://stitch.googleapis.com/mcp`) — set `X-Goog-Api-Key` to your Stitch API key
- **Awwwards** (`npx -y awwwards-mcp`) — runs via `npx`

### 2. Antigravity Marketplace Plugin MCPs (`mcp/marketplace-mcps.json` — 11 plugins)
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

### 3. OpenInterpreter / Codex Plugin MCPs (`mcp/openinterpreter-mcps.json` — 31 plugins)
`airtable`, `atlassian-rovo`, `build-ios-apps` (`xcodebuildmcp`), `canva`, `clickup`, `cloudflare`, `codex-security`, `consensus`, `creative-production`, `data-analytics`, `datadog`, `dropbox`, `figma`, `github`, `gmail`, `google-calendar`, `google-drive`, `granola`, `higgsfield`, `linear`, `monday-com`, `notion`, `openai-developers`, `posthog`, `sentry`, `shopify`, `slack`, `stripe`, `supabase`, `vercel`, `zoom`.

### 4. VS Code Agent Host (`mcp/vscode-agent-host-mcp.json`)
- **Computer Use** (`computer-use` stdio MCP reference; compiled binary omitted).

---

## Antigravity Community & Custom Plugins (`plugins/` — 34 plugins, 74 skills)

### Motion, 3D & WebGL Shaders
- `animejs`, `barbajs`, `curtainsjs`, `gsap` (8 skills), `instagram-motion-reels` (3 skills), `lenis`, `liquid-glass-js`, `liquid-logo`, `ogl`, `postprocessing`, `r3f-scroll-rig`, `react-three-fiber`, `reanimate`, `shadergradient`, `threeui`

### UI Component Libraries, Design Systems & Visual Craft
- `hallmark`, `impeccable`, `kokonutui`, `motionsites-ai`, `nateherk-design` (`scroll-craft`), `react-bits`, `shadcn-ui` (2 skills), `skiper-ui`, `taste-skill`, `ui-sdk`, `ui-ux-pro-max` (7 skills), `vengeance-ui`, `watermelon-ui` (2 skills)

### Engineering, Security, Knowledge & Themes
- `cloudflare-security-audit`, `obsidian` (7 skills), `ponytail` (6 skills), `superpowers` (15 workflow skills), `atelier-observatory` (Golden Horizon dark UI theme), `atom` (CLI status-line mascot hooks)

---

## Antigravity Official & Partner Marketplace Plugins (`marketplace-plugins/` — 28 plugins, 294 skills)

Full source included here AND cataloged in `config/marketplace-plugins.json`:

- **Google Workspace:** `gmail`, `gcalendar`, `gdocs`, `gdrive`, `gsheets`, `gslides`
- **Google Platforms & Web:** `android-cli-plugin` (3), `firebase` (13), `gemini-api` (6), `modern-web-guidance-plugin` (2)
- **Design, Media & Publishing:** `canva` (15), `figma` (38), `mobbin` (4), `netlify` (48), `spacefast` (53)
- **Meetings & Security:** `granola`, `wispr-flow`, `virustotal`
- **Science:** `science-overview`, `chemistry` (14), `genomics` (18), `scientific-literature` (19), `structural-biology` (18)
- **Robotics:** `robotics-overview` (2), `robotics-hardware-design` (2), `robotics-planning-and-control` (13), `robotics-simulation` (17), `human-robot-interaction`

---

## Other Agent Ecosystems Included

- **Antigravity Built-in (`builtin/` — 21 skills + `swarm`):** `agy-customizations`, `antigravity_guide`, `automation`, `conversations`, `document_deliverables`, `generative_ui`, `mcp-app-development`, `memory`, `migrate-agent-settings`, `migrate-workflows`, `native_swarm*`, `permissioned-github`, `plugin`, `run-workflow`, `swarm_*`, `theme`, `ui-plugin-navigation`.
- **Standalone Skills (`skills/` — 15 skills):**
  - **Awwwards & Motion Craft (10):** `awwwards-atlas`, `awwwards-design-md`, `awwwards-doctor`, `awwwards-inspiration`, `awwwards-motion-study`, `awwwards-section-loop`, `awwwards-setup`, `build-awwwards-quality-sites`, `motion-authoring`, `recreate`.
  - **Web, Customization & Utility (5):** `anatomy` (`wheresryan22/anatomy`), `atom-skin-creator`, `find-skills` (`vercel-labs/skills`), `vercel-react-best-practices`, `web-design-guidelines`.
- **Android Studio (`android-studio/skills/` — 44 skills):** `adaptive`, `android-cli`, `android-for-cars-parked-apps`, `android-intent-security`, `android-jni-security`, `android-permissions-security`, `android-profiler`, `anr-audit-and-fix`, `appfunctions`, `camerax`, `display-glasses-with-jetpack-compose-glimmer`, `edge-to-edge`, `engage-sdk-integration`, `firebase-*` (10 skills), `glance-*`, `ios-to-android`, `jetpack-compose-performance`, `leanback-to-compose-tv-migration`, `media3-cast-integration`, `ml-kit-genai-*` (4 skills), `navigation-3`, `navigation-event`, `play-billing-library-version-upgrade`, `play-policy-insights`, `projected-hardware`, `r8-analyzer`, `restore-credentials`, `testing-setup`, `verified-email`, `wear-compose-m3`, `wear-widgets`.
- **Cursor (`cursor/skills/` — 13 skills):** `babysit`, `canvas`, `create-hook`, `create-rule`, `create-skill`, `create-subagent`, `migrate-to-skills`, `sdk`, `shell`, `split-to-prs`, `statusline`, `update-cli-config`, `update-cursor-settings`.
- **OpenInterpreter / Codex (`openinterpreter/` — 7 system skills + 62 plugins / 542 total skills):** System skills (`imagegen`, `openai-docs`, `plugin-creator`, `qa-testing`, `review-agent`, `skill-creator`, `skill-installer`) plus 62 full plugins (`adobe`, `airtable`, `atlassian-rovo`, `boltz-api-cli`, `build-ios-apps`, `build-macos-apps`, `build-web-apps`, `build-web-data-visualization`, `canva`, `chatcut`, `circleci`, `clickup`, `cloudflare`, `coderabbit`, `codex-security`, `consensus`, `creative-production`, `data-analytics`, `datadog`, `dropbox`, `expo`, `figma`, `game-studio`, `github`, `gmail`, `google-calendar`, `google-drive`, `granola`, `higgsfield`, `hyperframes`, `life-science-research`, `linear`, `lovable`, `magicpath`, `mixpanel-headless`, `monday-com`, `ngs-analysis`, `notion`, `nvidia`, `openai-ads-conversions`, `openai-developers`, `outlook-calendar`, `outlook-email`, `plugin-eval`, `posthog`, `product-design`, `public-equity-investing`, `remotion`, `sentry`, `sharepoint`, `shopify`, `slack`, `stripe`, `supabase`, `superpowers`, `teams`, `temporal`, `test-android-apps`, `twilio-developer-kit`, `vercel`, `zoom`, `zotero`).

---

## Custom Automations (`automations/`)

1. **`summarize-and-document`** — Scheduled sidecar template that reviews unlinked conversations, builds project/conversation hubs, and saves structured documentation into an Obsidian vault.
2. **`weekly-vault-sync`** — Dual-vault sync & conceptual linker (`vault_universal_linker.py`) that locally extracts PDFs (`pymupdf`), Office docs, JSON/Canvas files, and images (Ollama `moondream` vision model with 30-day cache), builds TF-IDF links, and exports a compact `vault_digest.txt` for low-token LLM cross-linking. Configure via `VAULT_PATH`, `OLLAMA_URL`, and `VISION_MODEL`.

---

## Quick Restore (Windows PowerShell)

```powershell
git clone https://github.com/Dreamthe2nd/antigravity-setup.git
cd antigravity-setup

# Restore Antigravity community plugins + standalone skills + MCP template
.\scripts\install.ps1

# Or restore everything (including Marketplace plugins, Android Studio, Cursor, and OpenInterpreter skills)
.\scripts\install.ps1 -All
```

Then edit `~/.gemini/config/mcp_config.json` to add your Stitch API key (and sign in to any remote Marketplace MCP servers via the Plugins Manager).
