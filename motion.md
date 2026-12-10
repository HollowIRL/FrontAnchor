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

## Mandatory rules

- Do not add animations to every element merely to convey modernity. Every animation must have a contextual reason.
- Interaction feedback must be perceptible and must not unnecessarily prevent the next action. Do not use decorative delays to simulate processing.
- Respect `prefers-reduced-motion`. Reduce or eliminate nonessential motion without removing information, feedback, or functionality.
- Avoid continuous motion, intense parallax, flashes, and unexpected position changes. Automatically moving content must meet the applicable control and safety requirements in `accessibility.md`.
- Do not display fictitious percentages, progress bars, or completion states. If the actual duration is unknown, use an appropriate indeterminate state.
- Do not introduce animation libraries unnecessarily or contrary to the existing architecture. Prefer techniques compatible with the project's performance and maintainability.
- Preserve focus and semantics when components open, close, or change state. Transitions must not conceal the only way to access an action.

## Patterns to avoid

Staggered animation on every card, mandatory fade-ins on every visit, floating elements without purpose, hover effects that shift adjacent content, slow animations in repetitive tasks, and artificial loading to appear sophisticated.

## Adaptation and exceptions

Commercial, editorial, or entertainment experiences may use expressive motion when it is part of the narrative. In operational and technical interfaces, immediate feedback and stability generally take priority. Motion essential to understanding should have an appropriate alternative when possible.

## Validation

- [ ] Does each instance of motion have a clear purpose and proportionate intensity?
- [ ] Does the task remain accessible with reduced motion?
- [ ] Are rapid or repeated interactions free from unnecessary blocking?
- [ ] Does motion avoid inventing progress or impairing focus, readability, or performance?
