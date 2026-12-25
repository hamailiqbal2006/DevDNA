# UI/UX engineering standard [CORE / RECOMMENDATION]
Build around tasks and information architecture. Decide the primary job of each screen, visual hierarchy, error recovery and interaction states before ornament.

## Design system
Use three-layer tokens when complexity justifies it: primitive (base palette/type/spacing) → semantic (surface, text, border, success, focus) → component (button, field, navigation). Ensure states (default/hover/focus/active/disabled/loading/error/success) are defined. Do not import shadcn, Tailwind or a component library unless it fits the stack.

## Accessibility
Semantic HTML; programmatic labels; logical heading order; keyboard operations and visible focus; adequate contrast; screen reader feedback for asynchronous state; no hover-only information; large usable touch targets; reduced motion; content reflow and zoom; accessible modal focus management. Test, don't simply assert WCAG compliance.

## Responsive and multilingual
Recompose heroes and cards at small widths; avoid horizontal overflow; test 320–390px, tablet, laptop and large desktop. For Urdu/RTL, use `dir`, logical CSS properties, suitable fonts, localized labels, alignment and regression screenshots, not one global text-align flip.

## Motion
Set duration/easing based on purpose, avoid blocking page navigation and respect prefers-reduced-motion. Auth and transactional screens favor speed and clarity. Cinematic intros belong only where they establish genuine product identity.

## Forms and data-heavy UI
Field-level validation plus safe server validation; loading, empty, partial, success and recoverable error states; explicit destructive action confirmation; pagination/virtualization as required; visibility into filters/search; distinguish saved vs unsaved states.
