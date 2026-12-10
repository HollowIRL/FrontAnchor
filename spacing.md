# Spacing and density

## Objective

Use space to express relationships, guide reading, and accommodate interactions, without imposing a fixed density or scale on every project.

## Applicability

Margins, padding, gaps, vertical rhythm, alignment, line and control heights, touch targets, and region widths.

## Procedure

1. Identify current or desired density, frequency of use, amount of content, devices, and interaction requirements.
2. Observe proximity relationships and proportions in references, not just pixel values.
3. Reuse an existing scale; if none exists, define a small set of reusable values for recurring relationships.
4. Review the whole composition at different screen sizes and content states.

## Mandatory rules

- Use proximity to indicate relationships: items in the same group are generally closer to each other than to items in other groups.
- Maintain consistent spacing and alignment between equivalent elements. Variations should accompany changes in function or hierarchy.
- Use the scale as a tool for consistency, not an obligation to apply exact multiples to every detail. Justified optical adjustments are permitted.
- Avoid accumulating padding across multiple containers unnecessarily; examine the resulting spacing, not just individual values.
- Do not reduce interactive target sizes or legibility to increase density. Consult the target criteria in `accessibility.md`.
- Do not create large empty areas to simulate sophistication when they push frequent actions away or require unnecessary scrolling.
- Do not compress content to satisfy a fixed height; allow regions to grow, wrap, or reorganize content predictably.

## Patterns to avoid

Random gaps, equal spacing between all elements regardless of their relationship, enormous empty areas in operational systems, excessively cramped rows, duplicated padding in cards, and fixed heights incompatible with long text.

## Adaptation and exceptions

An editorial composition may have a spacious and variable rhythm. An operational table may use high density for comparison. A touch interface may require larger targets and different spacing. Negative space can serve a legitimate aesthetic purpose if it does not impair the task.

## Validation

- [ ] Are groupings perceptible without additional borders?
- [ ] Do equivalent elements maintain consistent rhythm and alignment?
- [ ] Is density appropriate for the task and devices?
- [ ] Do interactive targets and text remain usable?
