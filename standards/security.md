# Security standard [CORE]
Treat security as risk management and continuous verification. Never promise impossibility of vulnerabilities.

## Threat model
Identify assets, user roles, trust boundaries, untrusted inputs, likely attackers, data classifications and abuse cases. Use OWASP ASVS and relevant OWASP Top 10 categories as references, not certification claims.

## Baseline
- Enforce authentication AND object-level authorization server-side; deny by default; test horizontal and vertical privilege escalation.
- Validate/normalize inputs, parameterize SQL, encode output, defend against XSS and appropriate CSRF/session threats, set secure cookies and headers.
- Protect credential/secret lifecycle; use secret manager/environment config; never commit values or exposed client bundles; rotate compromised keys.
- Restrict SSRF-capable URL fetchers: schemes, ports, private/loopback/link-local/metadata IPs, DNS rebinding, redirects, fetch size/time limits, egress policy. Revalidate after redirects and resolution. This is essential for apps scanning arbitrary links.
- Rate limit by risk, account and action; protect login/recovery/MFA; use abuse detection and privacy-respecting audit logs.
- For uploads: content/size limits, safe filenames, independent storage, content scanning where appropriate and no executable execution.
- For databases: explicit RLS, grants, migrations and backup/restore tests; verify with different roles, not only admin.
- For AI: prompt-injection boundaries, tool permission scoping, retrieval provenance, human approval for high-impact actions, output validation and evaluation.
- Patch dependencies, lock versions, run static/dependency scans, security regression tests and deployment configuration reviews.

## Production gate
Test authorized and unauthorized paths, environment separation, error/log redaction, MFA recovery, backup restoration and smoke tests. Report vulnerabilities with severity, reproduction, fix verification and remaining risk. Do not claim 'secure' on configuration alone.
