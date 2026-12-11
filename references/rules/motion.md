# Motion and transitions

## Objective

Use motion to explain changes, provide feedback, and preserve spatial orientation without creating unnecessary delays or distractions.

## Applicability

CSS transitions, entrance and exit animations, state changes, loading, navigation, scroll effects, and animated interactions.

## Procedure

1. Identify the purpose of each instance of motion: feedback, spatial continuity, progression, narrative, or authorized visual expression.
2. Reuse existing motion patterns and tokens. When decisions are delegated, observe reference behavior if a navigable interface is accessible.
3. Choose duration and intensity in proportion to the change, frequency, and context of use. Do not invent a mandatory scale for every project.
4. Test interaction during transitions, repetition, interruption, reduced-motion preferences, and performance.
5. For scroll-driven or entrance effects, review the sequence of sections as a whole. Identify which elements need to move, which should remain still, and whether simultaneous or repeated effects compete with reading.

## Mandatory rules

- Do not add animations to every element merely to convey modernity. Every animation must have a contextual reason.
- Keep ordinary text, images, and structural elements visible by default when no meaningful animation is needed. Do not apply a viewport-triggered reveal indiscriminately to every component or section.
- Do not make already displayed content fade out merely because the user scrolls away from it, or replay an entrance every time it re-enters the viewport, unless the interaction explicitly depends on that behavior. Scrolling and reading should not require waiting for decorative effects.
- Select effects according to their purpose: a fade may soften a meaningful reveal, a slide may communicate direction or spatial continuity, and a static element may be the most appropriate choice. Do not introduce additional animation types solely to avoid repeating a fade; use a coherent motion language.
- Interaction feedback must be perceptible and must not unnecessarily prevent the next action. Do not use decorative delays to simulate processing.
- Respect `prefers-reduced-motion`. Reduce or eliminate nonessential motion without removing information, feedback, or functionality.
- Avoid continuous motion, intense parallax, flashes, and unexpected position changes. Automatically moving content must meet the applicable control and safety requirements in `accessibility.md`.
- Do not display fictitious percentages, progress bars, or completion states. If the actual duration is unknown, use an appropriate indeterminate state.
- Do not introduce animation libraries unnecessarily or contrary to the existing architecture. Prefer techniques compatible with the project's performance and maintainability.
- Preserve focus and semantics when components open, close, or change state. Transitions must not conceal the only way to access an action.

## Scroll-driven reveals and visual stability

Excessive scroll-triggered fades can make a page feel restless: as one paragraph or image disappears, the next appears, even though the user is simply reading. Inspect motion across the full page rather than judging an individual transition in isolation.

For new or redesigned work:

1. Identify moments that benefit from animation, such as a product demonstration, a change of state, or an intentional narrative transition. Keep surrounding reading content stable unless movement serves that same purpose.
2. Remove generic reveal effects from ordinary headings, paragraphs, images, cards, and controls when their absence does not weaken the intended experience. Avoid wrapping entire component collections in an entrance-animation helper by default.
3. Where a reveal is justified, prefer a stable resting state after it completes. Use one-time entrances rather than repeated entrance and exit cycles unless the interaction requires replay. Content must remain available if animation is disabled or fails to initialize.
4. Use different effects only when they serve different roles. A promotional page may contain a static introduction, a sliding product demonstration, and a restrained fade for supporting content; it does not need all three, and a consistent single effect may be appropriate when applied selectively.
5. When a rendered interface is available, scroll slowly, quickly, and in both directions. Revisit previously viewed sections, interrupt animations, and test reduced motion. Check that content remains readable and actions usable without waiting. If only code or static images are available, report that the actual motion sequence was not visually verified.

In a local modification, apply these rules within the authorized scope. Do not remove established animations across unrelated sections without permission; report broader issues separately.

## Patterns to avoid

Staggered animation on every card, mandatory fade-ins on every visit, floating elements without purpose, hover effects that shift adjacent content, slow animations in repetitive tasks, and artificial loading to appear sophisticated.

A page where nearly every text block and image fades in on entry and fades out on exit; repeated scroll-triggered reveals that make revisiting content feel like loading it again; alternating fades, slides, and scale effects solely for variety; content left invisible when a reveal script fails.

## Adaptation and exceptions

Commercial, editorial, or entertainment experiences may use expressive motion when it is part of the narrative. Promotional pages, product demonstrations, and graphical visualizations may use selective reveals, animated sequences, or scroll-linked motion when these help present the subject. A visualization whose movement conveys data or progression is distinct from decorative animation applied to its surrounding labels and controls. A commercial profile alone is not a reason to animate most of the page. In operational and technical interfaces, immediate feedback and stability generally take priority. Motion essential to understanding should have an appropriate alternative when possible.

## Validation

- [ ] Does each instance of motion have a clear purpose and proportionate intensity?
- [ ] Does the task remain accessible with reduced motion?
- [ ] Are rapid or repeated interactions free from unnecessary blocking?
- [ ] Does motion avoid inventing progress or impairing focus, readability, or performance?
- [ ] Does the page retain visually stable content between meaningful animated moments, rather than repeatedly revealing and hiding ordinary elements?
- [ ] Are fades, slides, and other effects chosen for their role, with no unnecessary repetition or variation?
- [ ] Does content remain visible and usable when nonessential motion is disabled or fails?
- [ ] Were scrolling and revisiting sections tested in a rendered interface, or was the limitation of a static review recorded?
