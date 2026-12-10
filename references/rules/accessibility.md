# Accessibility and inclusion

## Objective

Keep the interface perceivable, operable, and understandable for different users and interaction methods. Accessibility is a cross-cutting requirement, not an aesthetic style.

## Applicability

All web interfaces, components, and visual changes. Adopt WCAG 2.2 Level AA as a general technical reference, subject to additional applicable project requirements. This rule is not a certification and does not replace a full conformance audit.

## Procedure

1. Identify the content, interaction methods, and project accessibility requirements. Preserve existing accessible behavior.
2. Implement semantics, keyboard interaction, focus, contrast, labels, and states alongside the design, not just at the end.
3. Verify applicable criteria with manual tests and available tools. Automated tests do not cover every issue.
4. Record limitations and conflicts. Do not claim full conformance when only a subset of criteria has been examined.

## Mandatory rules

### Perception and readability

- For normal text, use a minimum contrast ratio of 4.5:1; for large text as defined by WCAG, 3:1 (criterion 1.4.3, subject to the standard's exceptions).
- Visual information necessary to identify controls, states, and graphical objects must achieve 3:1 against adjacent colors when criterion 1.4.11 applies. Check the standard's exceptions.
- Do not rely solely on color to convey meaning. Provide suitable text alternatives for informative images and exclude purely decorative images from the assistive technology experience.
- Allow text enlargement to 200% without loss of content or functionality where applicable (1.4.4). Consider reflow at a width of 320 CSS px for vertically scrolling content, with exceptions for essential two-dimensional layouts (1.4.10).

### Interaction and semantics

- Use semantic HTML and native controls where appropriate. Implement accessible names, roles, and states; ARIA does not replace keyboard behavior.
- Make functionality operable by keyboard, with logical focus order, visible focus, and focus not entirely obscured by author-created content (2.1.1, 2.4.3, 2.4.7, 2.4.11). Avoid keyboard traps.
- Manage focus in dialogs and relevant changes. Use appropriate keyboard patterns for complex components and restore focus when appropriate.
- Ensure pointer targets are at least 24 × 24 CSS px or meet a valid spacing alternative or exception under criterion 2.5.8. Larger targets may be necessary depending on context.
- Provide understandable labels, instructions, and errors associated with fields. Announce relevant status messages through appropriate mechanisms when focus does not change.
- Respect reduced-motion preferences and applicable criteria for flashes, automatically moving content, and playback control. Avoid content that may cause discomfort or risk.

## Patterns to avoid

Removing outlines without a visible replacement; fields identified only by placeholders; low-contrast text intended to appear sophisticated; hover-only controls; clickable divs without semantics or keyboard support; dialogs that lose focus; states distinguished only by red and green.

## Adaptation and exceptions

Technical layouts may require tables, maps, or two-dimensional visualizations with their own scrolling. This does not exempt other elements from accessibility requirements. Logos and incidental content have specific contrast exceptions, not a general exemption for the entire identity. If an explicit preference conflicts with accessibility, try resolving it within the restrictions and communicate the conflict without claiming conformance.

## Validation

- [ ] Was contrast verified for relevant pairs and states?
- [ ] Were keyboard interaction, focus order, visible focus, and dialogs tested?
- [ ] Are names, labels, semantics, errors, and states accessible?
- [ ] Were zoom, reflow, targets, and reduced motion evaluated?
- [ ] Does content avoid relying exclusively on color, images, or hover?
- [ ] Were testing limitations recorded without claiming unverified conformance?

## Technical references

- [WCAG 2.2 — W3C](https://www.w3.org/TR/WCAG22/)
- [ARIA Authoring Practices Guide — component patterns](https://www.w3.org/WAI/ARIA/apg/patterns/)
- [ARIA Authoring Practices Guide — keyboard interface](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/)
