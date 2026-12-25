# Deployment and release [CORE]
1. Confirm target repository, branch, environment, provider, database project, expected SHA and change scope.
2. Back up data before risky migrations; plan rollback and compatibility. Check environment variables by name only.
3. Run build, tests, security/config checks, migrations in correct order and staged smoke tests.
4. Deploy using authorized provider actions. Record deploy ID, SHA, target URL, configuration and environment labels.
5. Verify live HTTP response, content fingerprint/SHA if possible, auth flows, roles, DB writes, error monitoring and critical UI.
6. If change is not visible, investigate deploy status, Pages/hosting branch mapping, caching, build failures, wrong project or stale environment; never claim success just because a push happened.
7. Post-release monitor, incident path and rollback plan.

Never accidentally connect production frontend to staging database or vice versa. Production credential changes, irreversible migrations and destructive actions require explicit authorization.
