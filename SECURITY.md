# Security and responsible use
DevDNA contains process guidance and capability inventory, not production secrets or proof that every listed guard is active.

Do not commit API keys, OAuth tokens, passwords, recovery codes, local private configuration, raw logs, user data, exact location details or proprietary project assets. A **public** repository is readable by anyone. Check GitHub visibility and permissions separately; README text cannot make a repo private.

Before integrating a new tool or skill, inspect its source, permissions, external endpoints and license. Never automatically install packages or run unknown scripts based solely on a suggested skill. Use least privilege and reversible steps. Security findings and false-positive scans should be documented without exposing exploit-enabling production details or confidential data.

If a credential has been committed, revoke/rotate it immediately and assess exposure; deleting the file from the latest commit alone does not remove it from history. Treat GitHub Actions from PRs as untrusted until their permissions and triggers are reviewed.
