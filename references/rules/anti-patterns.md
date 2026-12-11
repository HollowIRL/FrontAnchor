# Generic patterns and anti-slop review

## Objective

Detect repetitive, ungrounded decisions that make interfaces indistinguishable. The goal is not to determine whether a page was created by AI, impose minimalism, or prohibit legitimate visual techniques.

## Applicability

Review of visual direction, implementation, and rendered results. This file is a cross-cutting index of warning signs; specific rules belong in their respective modules.

## Procedure

1. Identify the elements that dominate the composition and recurring patterns. Examine the entire page, not isolated components.
2. Ask what functional, communicative, or aesthetic purpose each pattern serves and what project evidence supports that choice.
3. When a pattern raises concerns, consult the corresponding rule and seek a solution better suited to the context. Do not automatically replace one cliché with another.
4. Compare the revised result against the visual direction and, when available, the rendered interface. Preserve explicit decisions and existing patterns outside the scope.

## Catalog of warning signs

| Sign | Review question | Responsible rule |
| --- | --- | --- |
| Automatic blue/purple gradient, glow, or dark mode | Does the identity or a reference support the choice? | [Colors](colors.md) |
| Glassmorphism, shadows, or borders on every surface | Does the separation improve readability, depth, or interaction? | [Components](components.md) |
| Cards for every piece of information, nested cards | Is there functional independence or a genuine grouping need? | [Components](components.md) |
| Three cards, three benefits, and three icons in every section | Does the quantity follow from the content or from a formula? | [Layout](layout.md), [Copywriting](copywriting.md) |
| Hero, slogan, and uppercase subheading in an operational tool | Does the composition support the primary task? | [Layout](layout.md), [Typography](typography.md) |
| Oversized headings, trendy font, and tiny supporting text | Is the hierarchy legible and appropriate to the task? | [Typography](typography.md) |
| Pills and badges on every piece of information | Is there a relevant state or category to communicate? | [Components](components.md) |
| Icons attached to nearly every heading, label, button, or card | Does each icon improve recognition or interaction, and would the page remain equally clear without it? | [Iconography](iconography.md) |
| Repeated glowing dots, accent markers, and icons inside colored squares | Do these markers communicate a real state or support the project identity, or are they a decorative formula? | [Iconography](iconography.md), [Colors](colors.md) |
| Multiple visual cues repeating the same status | Can the state be communicated clearly and accessibly with fewer competing cues? | [Iconography](iconography.md), [Components](components.md) |
| Enormous empty areas or excessively padded boxes | Does the density suit the frequency of use and the content? | [Spacing](spacing.md) |
| Generic illustration, fictitious mockup, or unrelated image | Is the asset authorized, truthful, and useful? | [Imagery](imagery.md) |
| Fade, blur, and staggered animation everywhere | Does motion explain something or merely delay the task? | [Motion](motion.md) |
| Scroll-triggered fade-ins on most text and images, repeated fade-outs when leaving the viewport | Does ordinary reading remain visually stable, or does scrolling repeatedly conceal and reveal content without a meaningful purpose? | [Motion](motion.md) |
| Replacing excessive fades with arbitrary slides, scaling, or other effects | Does each effect communicate a distinct purpose, or has the same problem been redistributed across different animation types? | [Motion](motion.md) |
| Vague promises, fabricated testimonials, and false metrics | Is the content factually grounded and purposeful? | [Copywriting](copywriting.md) |
| Attractive desktop, clipped mobile layout, invisible focus | Does the interface remain usable outside the ideal scenario? | [Responsive design](responsive.md), [Accessibility](accessibility.md) |

## Mandatory rules

- Do not use this catalog as a list of absolute prohibitions. A choice explicitly requested or supported by context may be valid; functionality, asset authorization, and accessibility requirements still apply.
- Do not create a universal “anti-slop” aesthetic. Monochromatic minimalism, serif typography, square corners, and editorial layouts also become generic when used indiscriminately.
- Do not use arbitrary counts of cards, colors, radii, or animations as measures of quality. Judge function, coherence, evidence, and the result.
- Do not copy a reference's identity to escape an internal model pattern. When visual grounding is missing, consult `../workflow/research.md`.
- Correct identified issues within the scope; report conflicts or limitations that prevent a solution.

## Validation

- [ ] Are dominant decisions grounded in the project, the request, or observed references?
- [ ] Is the composition free from repeated formulas without purpose?
- [ ] Were identified warning signs evaluated individually and corrected where appropriate?
- [ ] Did the review avoid imposing a new aesthetic template?
- [ ] Where motion is present, was its cumulative effect across the page evaluated using the procedure in `motion.md`, with any limits of observation recorded?
