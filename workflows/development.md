# Adaptive development workflow [CORE]
**Small fix:** inspect → reproduce → root cause → surgical patch → regression test → verify → brief handoff.
**Medium feature:** user journey → acceptance criteria → relevant docs and skills → data/role impact → implementation slice → tests → UI evidence → handoff.
**New or high-risk product:** discovery → research → identity → system/data/threat models → alternatives/ADRs → phased roadmap → working vertical slice → integration/e2e → security/accessibility/performance review → deployment → production smoke → retrospection.

## Design checkpoints
Obtain visual direction approval before expensive rewrites if the user asked for it. Change the conceptual direction rather than randomly trying palettes. Keep rejected concepts recorded.

## Working with existing projects
Preserve modifications; inspect repo status, tests, config, deployed environment and history. Do not overwrite working code or bypass MFA/RLS merely to make demos pass. Use scoped fixes and test real user roles.

## AI assistants and GSD
GSD is an optional orchestration aid, not a substitute for engineering judgment. Use its planner/executor/verifier when available, but avoid multiplying agents and quota-heavy swarm for simple work.

## Definition of done
A feature exists in the intended environment; real authenticated and unauthenticated flows work; errors and edge cases are understandable; tests/evidence exist; known shortcomings are disclosed. See templates/HANDOVER.md.
