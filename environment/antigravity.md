# Antigravity local inventory [LOCAL-AUDIT: terminal output supplied 2026-12-26]
These are **observed directory/file listings**, not proof a skill was invoked in a session. Scope: Windows profile. Re-verify for a different machine/version.

## Nine global skill directories
| Skill | Declared metadata | Purpose |
|---|---|---|
| banner-design | claudekit 1.0.0 | Banners and hero visual assets |
| brand | claudekit 1.0.0 | Brand voice, identity and consistency |
| design | claudekit 2.1.0 | Broad identity, UI, logo, assets and slides |
| design-system | claudekit 1.0.0 | Primitive/semantic/component tokens and specs |
| find-skills | version not shown | Discover installable skills; no auto-install |
| hallmark | 2.0.0 | Distinctive new UI; existing design only on explicit invocation per its own contract |
| slides | claudekit 1.0.0 | HTML strategic presentations |
| ui-styling | claudekit 1.0.0 | Accessible UI with shadcn/Tailwind patterns |
| ui-ux-pro-max | version not shown | Searchable design/UX knowledge and GSAP presets |

A skill lock also names `accessibility-compliance-accessibility-audit` but its global directory was not seen; **recorded in lock, unavailable/unverified**. Some scripts depend on other skills; check actual SKILL.md and dependencies before invocation.

## Built-in skill names observed
agy-customizations, antigravity-guide, automation, conversations, document_deliverables, generative_ui, mcp-app-development, memory, migrate-agent-settings, migrate-workflows, swarm-related internal skills, permissioned-github, plugin, run-workflow, theme, ui-plugin-navigation. Some native swarm entries are internal and disabled for direct invocation; not all are independent useful skills.

## MCP and extensions
`mcp_config.json` listed a **gsd** command-based server. Connection and successful tool calls not tested. Built-in plugin `swarm` directory observed (quota-heavy preview).
Editor extension directories seen: npm IntelliSense, markdownlint, ESLint, Firefox debugger, container tooling, Docker, Edge DevTools, Rust Analyzer, Tauri. Directory presence ≠ enabled.

## Language/runtime snapshot
Git 2.55, gh 2.105, Node 26, npm 11, Python 3.14, uv 0.13, ffmpeg/ffprobe 9.1, Vercel CLI 58.9, SQLite 3.50, Rust/Cargo 1.95, Java 17, VS Code 1.143. Missing from PATH at time: pnpm, yarn, bun, Docker, Supabase CLI, Wrangler, Firebase, psql, Ollama. npm global inventory failed due to an apparent D:\home path misconfiguration (root cause unverified).

## Safety and drift
Do not ingest raw configs, session logs, tokens or local private data into this repo. Record only descriptive inventory and verified statuses. Cross-platform instructions may differ. This snapshot should never be interpreted as the capability list of a newly connected ChatGPT account.
