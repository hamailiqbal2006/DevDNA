# Data architecture [RECOMMENDATION]
Start with data entities and consistency requirements, not the number of databases in an architecture diagram.

- **Postgres/relational:** transactional core, relationships, constraints, joins, permissions, audit. Suitable starting point for most marketplace, civic and learning platforms.
- **Redis/cache:** high-read or ephemeral data, rate limits, short-lived tokens where deployment supports it. Define TTL, key design and invalidation. Cache is not authoritative truth.
- **Search index (e.g., Elasticsearch):** high-quality full-text and typo-tolerant discovery for justified workloads; plan synchronization and ranking.
- **Document stores:** flexible nested or variably structured objects; avoid choosing one merely because JSON is available.
- **High-write distributed stores:** use only when measured workload and operations demand them.
- **Vectors:** semantic retrieval/recommendations; note embedding freshness, filtering, permissions and evals.

Video V07 illustrates these roles through a food ordering journey, **not verified architecture of the named delivery company**. A single PostgreSQL service may cover transactions, text search and vector search for an MVP.

## Invariants
Separate authoritative data, cache and search; apply RLS/grants; transactions for atomic DB changes; idempotency for external effects; version migrations; recovery tests; role-based query tests; observability for freshness and lag.
