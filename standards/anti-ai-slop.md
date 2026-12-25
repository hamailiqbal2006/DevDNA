# Anti-AI-slop quality standard [CORE]
AI slop is repetitive, superficial or untrustworthy work that looks plausible but lacks project-specific intent, usable interaction, clear semantics or engineering depth. A premium dark theme is not an identity. An animation library is not a design direction.

## Visual symptoms — investigate, do not universally ban
Generic enormous gradient headline; predictable purple/blue glows; indiscriminate glass cards; repetitive bento grids; generic multi-pill badge headers; stock people/photos unrelated to audience; stray decorative icons; cramped mobile text; endless floating cards; arbitrary gradients; identical landing-page sections across products; low-contrast captions; inconsistent radii/shadows; weak typographic character; unlicensed imagery.
Use a gradient, glass, bento layout or dark mode **when the brand and function warrant it**, not by default or by categorical prohibition.

## Design standards
- Define product purpose, reference mood, visual metaphor, target audience, hierarchy and a distinct design thesis before implementing a major interface.
- Commit to a disciplined palette and typography system; avoid arbitrary styling. Show clear primary/secondary action hierarchy and intentional whitespace.
- Each section should reveal something useful; remove redundant sections instead of embellishing them.
- Use substantive copy about what the user can actually do. Avoid 'revolutionize', fake testimonials, unsupported stats and invented trust logos.
- Respect touch, keyboard, screen readers, reduced motion, focus states, contrast and text expansion.
- Mobile is separately composed, not a shrunk desktop screenshot. Validate at realistic content lengths and loading/error states.
- Motion communicates change, hierarchy or identity. Ensure skip/reduced-motion and no artificial delay.
- Use original/license-cleared visuals. Patterns are inspiration, never instructions to reproduce another website.

## Functional and technical slop
Dead links, fake form submission, auth bypass through client-side roles, demo data presented as live, broad RLS policies, silently failing APIs, missing loading/errors/empty states, no tests, brittle one-file components, no data migrations, fabricated 'deployed' claims, magic hardcoded prices, insecure localStorage token use, and unnecessary dependency piles all fail this gate.

## Review rubric (0–3 each)
Originality, relevance to product, typographic clarity, layout/hierarchy, semantic copy, responsive usability, accessibility, genuine functionality, performance, maintainability, security. Scores are diagnostic; **a critical security flaw, broken core flow or fabricated claim blocks release regardless of total**.

## Review procedure
Compare against project's design thesis and known rejections. Critique wireframe before polish. Inspect real screens at mobile/tablet/desktop, extreme copy lengths and RTL where relevant. Test every CTA. Review with users when possible. Maintain decision log of rejected directions and why.
