# Decision framework [CORE + RECOMMENDATION]
Before selecting tools/stack/patterns, score candidate approaches qualitatively across:
1. User value and problem fit
2. Implementation complexity and time-to-value
3. Security/privacy and accessibility impact
4. Runtime performance and reliability
5. Cost and model/API quota
6. Maintainability, portability and vendor lock-in
7. Integration with existing code/deployment
8. Scalability given realistic load (not hypothetical millions of users)

Document major choices with context → options → decision → rationale → drawbacks → reversal/migration plan → validation. Use ADRs for consequential decisions. Avoid novelty for novelty's sake. No tool is globally best.

## Escalation
Higher-risk work (auth, production DB, PII, payments, security claims, irreversible changes) warrants formal testing, backups, least privilege and review. Lower-risk local design exploration can be faster and iterative.
