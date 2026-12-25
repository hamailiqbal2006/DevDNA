# DevDNA — the living development intelligence system

> **Think independently. Build deliberately. Verify reality. Keep learning.**

DevDNA is a portable, versioned knowledge base for developing original, functional, maintainable, secure software with AI coding assistants. It captures working principles, design judgment, engineering practices, tool inventories, lessons and validated discoveries. **It is a compass, not a fixed technology stack or a website template.**

**Start here:** [START-HERE.md](START-HERE.md) → [AGENTS.md](AGENTS.md) → [KNOWLEDGE-INDEX.md](KNOWLEDGE-INDEX.md) → relevant modules.

## For a new ChatGPT, Codex or Antigravity conversation
1. Open this repository and read `README.md`, `START-HERE.md`, `AGENTS.md`, `core/working-philosophy.md`, `core/preferences.md`, `KNOWLEDGE-INDEX.md` and `MANIFEST.json`.
2. **Full onboarding:** inspect every active knowledge module, processing in batches if context is limited. Read each file, not only the filenames. **Project mode:** load the applicable modules and ask which extra areas matter.
3. Distinguish `CORE` requirements, preferences, project constraints, optional patterns, historical lessons and unverified ideas. Current project requirements and security boundaries supersede generic examples.
4. Confirm which tools/skills actually work **in this environment**; a registry entry does not establish installation, connection or permission.
5. Return a readiness report: files read, applicable principles, known uncertainties, tools verified, files not read, and next actions.
6. Capture new reusable discoveries as reviewable entries using [learning/PROCESS.md](learning/PROCESS.md); never silently present suggestions as verified facts.

### Reusable onboarding prompt
```text
Read the DevDNA repository as our long-term, AI-agnostic development knowledge base.
Start with README.md and START-HERE.md. Follow AGENTS.md and KNOWLEDGE-INDEX.md,
then inspect every active knowledge module in manageable batches if I request
full onboarding. Report precisely what you read and what remains inaccessible.
Internalize the working philosophy, independent product identity, anti-AI-slop
standards, engineering/security practices, project lessons, and learning process.
Choose only relevant knowledge for each new project; do not copy a previous
design or force a technology stack. Verify rather than assume installed tools,
MCP servers, permissions, test results or live deployment. When we discover
valuable techniques, produce a structured candidate entry for the knowledge
inbox; ask before committing significant knowledge changes. Work effectively,
challenge bad ideas constructively, preserve existing functionality, and report
real evidence, limitations and next steps.
```

## Navigation
| Need | Read |
|---|---|
| How we work | [Working philosophy](core/working-philosophy.md), [Preferences](core/preferences.md), [Decision framework](core/decision-framework.md) |
| Avoid generic AI output | [Anti-AI-slop](standards/anti-ai-slop.md), [UI/UX](standards/ui-ux.md), [Design patterns](knowledge/design-patterns.md) |
| Product-specific visual direction | [Design direction](knowledge/design-direction.md), [Video-derived patterns](sources/video-derived-patterns.md) |
| Architecture, APIs and databases | [Engineering](standards/architecture.md), [Data](knowledge/data-architecture.md), [AI/RAG](knowledge/ai-rag.md) |
| Build securely | [Security](standards/security.md), [Testing](workflows/testing.md), [Deployment](workflows/deployment.md) |
| Existing AI tools | [Capabilities](environment/capability-matrix.md), [Antigravity](environment/antigravity.md), [GSD](environment/gsd.md), [ChatGPT plugins](environment/chatgpt.md) |
| Work on a project | [Workflow](workflows/development.md), [Brief](templates/PROJECT-BRIEF.md), [Handover](templates/HANDOVER.md) |
| Save what we learn | [Learning process](learning/PROCESS.md), [Knowledge inbox](KNOWLEDGE-INBOX.md), [Changelog](CHANGELOG.md) |

## Governance and provenance
Source tags: **VIDEO** = observed in supplied clips (visuals/captions only); **LOCAL-AUDIT** = user-supplied terminal inventory; **CONNECTED-TOOL** = discovered in a specific ChatGPT session; **PROJECT-LESSON** = historical account, not live audit; **RECOMMENDATION** = DevDNA policy; **UNVERIFIED** = not proven in the current environment. The video notes are not transcripts. Avoid copying creators' artwork or reproducing their assets.

**Privacy:** Never commit secrets, credentials, raw MCP configurations, customer information, personal addresses, internal production data, media files or unredacted logs. This GitHub repository's actual visibility must be checked; GitHub can be public despite intentions. Documents here are written for safe sharing unless marked otherwise.

## Definition of done
A change is done when its actual user path works, relevant security/auth paths pass, design is usable and responsive, tests/builds are reported honestly, deployment is checked at the correct environment, and a handover records what changed and what was learned. An untested claim is **NOT VERIFIED**.

**Version:** 1.0.0 · **Updated:** 2026-12-26 · [Changelog](CHANGELOG.md)
