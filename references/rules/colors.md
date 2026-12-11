# Colors and semantic roles

## Objective

Build a palette consistent with the interface's identity, context, and function, without automatically defaulting to the colors most frequently used in AI-generated designs.

## Applicability

Creating and reviewing themes, tokens, backgrounds, text, actions, states, charts, and decorative elements.

## Procedure

1. Identify explicitly requested colors, brand assets, the existing theme, and tokens. Determine whether the request is a local change or a new identity.
2. During applicable [research](../workflow/research.md), observe relationships in contrast, temperature, saturation, proportion, and accent use.
3. Define the necessary roles: background, surface, primary and secondary text, border, primary action, focus, and functional states. Use only applicable roles.
4. Verify actual combinations, including interactions, themes, and overlays. Document changes to the palette or tokens.

## Mandatory rules

- Preserve color codes, branding, and palette restrictions supplied by the user. Do not introduce an accent color based on personal preference.
- If essential colors are missing and the palette is not exclusive, supplement it with compatible neutrals and disclose the decision. If the user requires only specific colors, try recombining them; do not silently expand the palette.
- If legibility is compromised, try adjusting how colors are applied within the restrictions. If no solution exists, identify the problematic combination and propose an adjustment without claiming compliance that has not been achieved.
- Ground delegated palettes in the project and relevant evidence. Industry stereotypes and habitual blue or purple accents are weak grounds for a choice.
- Use the same semantic color for the same meaning, unless the context explicitly differs. Do not communicate status, errors, or selection through color alone.
- Use semantic tokens when the architecture permits; retain the existing source of truth. Avoid arbitrary values scattered across components.
- Apply the contrast criteria in `accessibility.md`. Verify contrast against the effective background, including gradients and transparency.
- Briefly explain the palette direction and its rationale when the decision was delegated to the agent.

## Patterns to avoid

Accent on every surface, faint secondary text, purposeless colored shadows, unjustified dark mode, and indiscriminate use of brand colors for text and backgrounds.

## Adaptation and exceptions

A bakery may use cream and terracotta if its identity and references support that choice; this is not a formula for every bakery. A technical product may need a wider palette of status colors; an editorial product may use a nearly monochromatic palette. Gradients, vibrant colors, and restricted palettes are valid when intentional and compatible with the task.

## Validation

- [ ] Were explicit colors and the existing identity respected?
- [ ] Do delegated color choices have an observable rationale and coherent roles?
- [ ] Are states understandable without relying on color alone?
- [ ] Were contrast and focus verified or identified as unverified?
- [ ] Were unnecessary additional colors avoided?
