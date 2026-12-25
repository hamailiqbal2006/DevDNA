# Architecture and engineering [RECOMMENDATION]
Map roles, user journeys, trust boundaries, domain entities and state transitions. Choose simplest architecture that meets real requirements; don't overdesign microservices prematurely.

## Core engineering
- Explicit client/server/data responsibilities; validate on the server; authorization on every protected read/write.
- Typed contracts and schemas, stable API error semantics, idempotent operations where retries occur, bounded timeouts and structured logging with redaction.
- Database migrations/versioning, constraints, indexes and transaction scopes. Document rollback when changes are destructive.
- Separate staging/production using least-privileged credentials and clearly named environment settings. Confirm live environment per deployment.
- Keep UI components cohesive and data access abstracted enough to test. Avoid unbounded dependencies and duplicate sources of truth.
- Prefer tested authentication, cryptographic primitives and payment processors to custom implementations.
- Performance: measure load and interaction latency, optimize critical path, cache with invalidation, instrument before scaling.
- Document external vendor requirements, quotas, outages and exit paths.

## Decision documentation
For major system choices use an ADR: context, alternatives, chosen pattern, security implications, cost, operations and evidence. A technology list without justification is not architecture.
