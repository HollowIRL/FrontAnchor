# Motion and transitions

Reuse existing motion patterns and tokens. Observe reference behavior during applicable [research](../workflow/research.md) when a navigable reference is available. Set duration and intensity to suit the change and frequency of use.

## Mandatory rules

- Every animation must have a contextual reason. Examples include feedback, spatial continuity, progression, narrative, and authorized visual expression.
- Do not introduce hover effects that shift adjacent content. Reserve space for any change in border width or control size.
- Keep feedback perceptible and actions usable during transitions. Preserve semantics and focus as components change. Use an indeterminate state when actual progress is unknown.
- Respect `prefers-reduced-motion`. Remove or reduce nonessential motion while preserving information, feedback, and functionality. Provide an appropriate alternative for motion essential to understanding where possible.
- Avoid intense parallax, flashes, continuous motion, and unexpected position changes. Check [accessibility.md](accessibility.md) for safety and playback controls on automatic motion.
- Use techniques compatible with the project's performance and maintainability. Add a library only when the interaction warrants it.

## Scroll-driven reveals and visual stability

1. Review the full sequence. Reserve motion for meaningful moments and keep ordinary headings, text, images, and controls visible by default. Apply reveals selectively and keep content available if animation is disabled or fails to initialize.
2. Prefer one-time entrances with stable resting states. Repeat or hide content on viewport exit only when the interaction explicitly depends on it. Keep reading and scrolling usable without decorative delays.
3. Choose effects by role. A fade can soften a reveal and a slide can show direction. Variation needs a purpose. A static section can provide a stable interval.
4. When rendering is available, scroll slowly and quickly in both directions, revisit earlier sections, and interrupt transitions. Check whether effects compete with reading or actions. Report if a code or screenshot review could not verify the actual sequence.

## Adaptation and exceptions

Expressive experiences can use motion where it serves the narrative. Animation within a visualization can convey data or progression while labels and controls remain stable. Prioritize stability and immediate feedback in repeated work.

## Validation

Test rapid and repeated interactions, reduced motion, and disabled or failed effects. Check cumulative motion and performance on the rendered page where possible.
