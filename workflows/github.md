# Git and GitHub [RECOMMENDATION]
Use descriptive README, meaningful directory structure, scoped commits, a .gitignore, license decisions, issue/PR templates, appropriate CODEOWNERS and workflows where useful. Avoid force pushes and secret-bearing commits.

For feature work: inspect status → branch if appropriate → implement and test → review diff → commit clear message → PR/review where risk warrants → deploy authorized environment → verify and record SHA.

For this knowledge base: source-of-truth is Markdown; provenance and status metadata matter. Keep snapshots honest. Update KNOWLEDGE-INDEX.md and MANIFEST.json when new active modules are introduced. Changelog material changes. Never make every project inherit DevDNA as a runtime dependency: it is documentation and process guidance, not an application library.

## Professional repository presentation [CORE quality gate for substantial projects]
Reference: [Rozi Roti README](https://github.com/hamailiqbal2006/RoziRoti/blob/main/README.md), inspected 2026-12-26. Adapt its editorial structure, not its logo, colors, copy or stack.

1. Inspect the actual repository, package manifests, scripts, deployment configuration, docs, assets, tests and known limitations. Verify owner, default branch and access.
2. Create a centered branded opening with an original local logo if available, product name, concise tagline, purpose, a few meaningful badges and anchor navigation. Use real links and accurate badge claims; never invent a live site or passing test.
3. Explain the problem, audience, differentiation and current product scope. Use feature tables when roles differ.
4. Show actual user flow and architecture using Mermaid when useful; diagrams must match implementation. Explain the stack by layer and rationale.
5. Include brand identity and screenshots only when appropriate and authentic. Do not use placeholder images as product proof.
6. Provide reproducible clone/setup/run commands, supported runtimes, safe environment variable names, migration order and demo versus production distinctions. Verify commands against scripts.
7. Document tests, deployment, project structure, roadmap with implemented/configuration-required/planned states, limitations, team or maintainer and contribution/security links.
8. Add appropriate .gitignore, safe .env.example, CONTRIBUTING, SECURITY, issue/PR templates, CI and license only when authorized. Keep README readable; move deep detail into docs.
9. Review relative links, headings, badge URLs, diagram syntax, secret exposure, mobile readability and factual claims. Commit and verify remote branch.
10. For GitHub About metadata, propose a concise description, verified website and relevant topics; set them only if authorized and supported. For profile README and pinned repos, confirm exact account and permissions. Never fabricate achievements or disclose personal details.

Use [repository README template](../templates/REPOSITORY-README.md) as a flexible starting point. A library, API, research project and knowledge base require different sections.
