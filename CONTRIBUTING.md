# Contributing to DevDNA

DevDNA is a living knowledge base, not a runtime dependency. Keep each contribution focused, evidence-based and useful across projects.

## Contribution workflow

1. Check the existing [knowledge index](KNOWLEDGE-INDEX.md), [open issues](https://github.com/hamailiqbal2006/DevDNA/issues) and related modules to avoid duplicates or contradictions.
2. For new reusable knowledge, use [the entry template](templates/KNOWLEDGE-ENTRY.md). Explain provenance, applicability, limitations, verification and alternatives. Unverified ideas belong in the [knowledge inbox](KNOWLEDGE-INBOX.md) rather than active guidance.
3. Create a focused branch, make the smallest useful change, and review the diff. Update the index and manifest when module inventory or routing changes; do not edit them merely because an existing document was corrected. Record material changes in the changelog.
4. From the repository root, run:

   ```bash
   python scripts/validate.py
   ```

   This checks manifest paths, relative links and basic credential patterns. It does not prove factual accuracy or security; review sources and sensitive content separately.
5. Open a pull request describing the motivation, changes, verification and remaining limitations. Link an existing issue when relevant, and respect required reviews and checks before merging.

Never include secrets, private logs or copyrighted assets without permission. See [learning process](learning/PROCESS.md), [GitHub workflow](workflows/github.md) and [security policy](SECURITY.md).
