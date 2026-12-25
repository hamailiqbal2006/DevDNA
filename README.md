<div align="center">

<img src="assets/devdna.svg" alt="DevDNA double helix emblem" width="92" height="92">

# DevDNA.

**Think independently. Build deliberately. Keep evolving.**

A living development knowledge base for original software, thoughtful design, secure engineering and effective AI collaboration.

[![Version](https://img.shields.io/badge/Version-1.1.0-DBF86D?style=for-the-badge&labelColor=161822)](CHANGELOG.md)
[![Knowledge base](https://img.shields.io/badge/Knowledge-Living-3044EE?style=for-the-badge)](KNOWLEDGE-INDEX.md)
[![Validation](https://github.com/hamailiqbal2006/DevDNA/actions/workflows/validate.yml/badge.svg)](https://github.com/hamailiqbal2006/DevDNA/actions/workflows/validate.yml)

[Overview](#overview) · [Capabilities](#capabilities) · [How it works](#how-it-works) · [Getting started](#getting-started) · [Roadmap](#roadmap) · [About](#about)

</div>

---

## Overview

AI-assisted development should produce software with a purpose, its own identity and real functionality—not interchangeable templates or plausible-looking demos. DevDNA preserves development judgment across projects, assistants and accounts.

It combines working principles, design intelligence, anti-AI-slop standards, engineering practices, capability inventories and a continuous learning process. It guides decisions rather than prescribing a universal stack.

## Capabilities

| Creative direction | Engineering and delivery |
| --- | --- |
| Project-specific identity and art direction | Architecture, databases and API contracts |
| Typography, responsive UI and accessibility | Authentication, authorization and security |
| Motion and interaction patterns | AI/RAG design and evaluation |
| Anti-AI-slop review | Testing, deployment and production verification |
| Reference-video design knowledge | GitHub presentation and repository standards |

## How it works

```mermaid
flowchart TD
    A[Read DevDNA entrypoints] --> B[Understand project and constraints]
    B --> C[Select applicable knowledge and verified tools]
    C --> D[Design and implement]
    D --> E[Test and verify]
    E --> F[Capture new learning]
    F --> G[Review and integrate]
    G --> A
```

## Getting started

For a new ChatGPT, Codex or Antigravity session, provide the repository URL and ask the assistant to follow [START-HERE.md](START-HERE.md). Full onboarding reads the active modules in batches; project mode loads only relevant guidance.

```text
Read https://github.com/hamailiqbal2006/DevDNA as my development knowledge base.
Follow README.md, START-HERE.md, AGENTS.md, KNOWLEDGE-INDEX.md and MANIFEST.json.
Read the active modules, report inaccessible files, and understand rather than
blindly apply the guidance. Verify tools in your own environment. Every project
must retain its own identity. Preserve new discoveries as reviewable entries.
```

For local access and validation:

```bash
git clone https://github.com/hamailiqbal2006/DevDNA.git
cd DevDNA
python scripts/validate.py
```

Python is needed only for the documentation validator. DevDNA is not a runtime dependency or hosted application.

## Knowledge map

| Area | Start here |
| --- | --- |
| Working philosophy | [Principles](core/working-philosophy.md) · [Preferences](core/preferences.md) |
| Design quality | [Anti-AI-slop](standards/anti-ai-slop.md) · [UI/UX](standards/ui-ux.md) · [Patterns](knowledge/design-patterns.md) |
| Engineering | [Architecture](standards/architecture.md) · [Data](knowledge/data-architecture.md) · [AI/RAG](knowledge/ai-rag.md) |
| Delivery | [Security](standards/security.md) · [Testing](workflows/testing.md) · [Deployment](workflows/deployment.md) |
| GitHub presentation | [Repository standards](workflows/github.md) · [README template](templates/REPOSITORY-README.md) |
| Tools | [Capability matrix](environment/capability-matrix.md) · [Antigravity](environment/antigravity.md) · [GSD](environment/gsd.md) · [ChatGPT](environment/chatgpt.md) |
| Learning | [Video patterns](sources/video-derived-patterns.md) · [Project lessons](lessons/project-lessons.md) · [Knowledge inbox](KNOWLEDGE-INBOX.md) |

## Project structure

```text
DevDNA/
├── README.md             # Public introduction and navigation
├── ABOUT.md              # Maintainer and development philosophy
├── START-HERE.md         # AI onboarding procedure
├── AGENTS.md             # Agent operating contract
├── KNOWLEDGE-INDEX.md    # Knowledge routing
├── MANIFEST.json         # Module inventory
├── core/                 # Principles and preferences
├── standards/            # Quality and security
├── knowledge/            # Reusable technical and design knowledge
├── environment/          # Dated capability snapshots
├── workflows/            # Development and delivery
├── learning/             # Knowledge governance
├── lessons/              # Transferable project experience
├── sources/              # Reference observations
├── templates/            # Reusable documentation
└── scripts/              # Validation
```

## Roadmap

| Status | Capability |
| --- | --- |
| Available | Modular knowledge, onboarding, design and engineering standards, learning inbox |
| Available | GitHub presentation guidance and reusable README template |
| Requires verification | Local skill activation, MCP connectivity, plugin permissions |
| Planned | Expanded verified technique library, portable knowledge exports and optional integration bundles |

## About

DevDNA is maintained under [@hamailiqbal2006](https://github.com/hamailiqbal2006). It reflects a development practice focused on meaningful products, original interfaces, practical engineering and continuous improvement. [Read more about the maintainer and philosophy](ABOUT.md).

## Governance

Distinguish core rules, preferences, optional techniques, historical lessons and unverified claims. Video observations are not transcripts; tool inventories are not guarantees of runtime availability. Never publish credentials, private logs or user data. See [Security](SECURITY.md), [Contributing](CONTRIBUTING.md) and [Changelog](CHANGELOG.md).

---

<div align="center">

**Knowledge that evolves. Products that stand apart.**

[Start onboarding](START-HERE.md) · [Browse knowledge](KNOWLEDGE-INDEX.md) · [Report an issue](https://github.com/hamailiqbal2006/DevDNA/issues)

</div>
