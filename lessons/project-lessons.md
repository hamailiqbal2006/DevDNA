# Transferable historical project lessons [PROJECT-LESSON; not current audits]
## Civic complaint platform (Awaaz-e-Awam)
- Complaint routing and tracking must display the actual classified department; only use a generic 'responsible department' fallback when classification genuinely fails. Avoid contradictory status labels.
- Role-based HOD access needs proper credentials, verified enrollment and MFA recovery; distinguish authentication failure from MFA challenge failure.
- Prevent duplicate signups and verify address ownership through supported auth flows.
- A geofence can create operational breakage and privacy/correctness issues; use deliberate business rules, permission handling and tests rather than brittle client-only location restriction.
- Urdu/RTL needs tested components, typography, logical CSS and translated status semantics.
- Production/staging miswiring can make a successful deploy appear broken. Check actual environment bindings and live SHA before claiming success.
## IELTS preparation (Engrade)
- Domain scope matters: preparing learners for IELTS Listening/Reading/Writing/Speaking is different from teaching English basics.
- Accessibility, realistic test tasks, feedback and learning adaptation beat ornamental gamification. Review onboarding, exam accuracy and responsive states.
- Automated QA must check realistic viewport breadth and guided correction, not just a landing screenshot.
## Local-services marketplace (Rozi Roti)
- Product differentiator is trustworthy local worker discovery and hiring flow, not only a bold logo or cinematic intro.
- Guest browse versus login-to-hire, customer/worker role separation, messaging, bookings and admin authorization must all work end-to-end.
- Brand identity needs original visual language and coherent motion; design feedback can reject a concept, not just a color.
- Database RLS and real-location results matter more than demo UI polish.
## Lesson format
Problem → observed symptom → diagnosis (if verified) → resolution → test evidence → preventive rule → applicability. Historical anecdotes are prompts for testing, not proof the current codebase has been fixed.
## Explicit exclusion
Do not add the RoziRoti-Film project or project-specific video production/Remotion materials to DevDNA.
