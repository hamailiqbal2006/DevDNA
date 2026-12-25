# Testing and verification [CORE]
Use a risk-based test pyramid:
1. Typecheck, lint, formatting, schema validation.
2. Unit tests for pure logic, security checks and state transitions.
3. Integration tests for API, persistence, permissions, idempotency and migrations.
4. E2E browser tests for actual critical user paths including login, navigation, forms, role redirects, failures and recovery.
5. Visual audits at narrow mobile, typical mobile, tablet, laptop and desktop; include RTL/locales if applicable.
6. Accessibility checks (keyboard, screen reader semantics, focus, contrast, reduced motion).
7. Performance and resilience under realistic data sizes and network conditions.

For AI/RAG add retrieval gold sets, relevance/grounding, citation validation, prompt-injection, cost/latency and model outage tests.

Never call a test 'passed' unless executed or trustworthy CI evidence has been inspected. Mark skipped/inaccessible tests **NOT RUN**. Screenshots alone do not prove functionality. Maintain reproducible commands and logs with secrets redacted.
