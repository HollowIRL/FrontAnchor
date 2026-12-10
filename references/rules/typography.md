# Typography

## Objective

Establish a legible hierarchy and a typographic voice appropriate to the identity and task, rather than selecting fonts and sizes out of model habit.

## Applicability

Headings, body text, labels, tables, navigation, numerical data, code, and supporting text.

## Procedure

1. Examine existing fonts, weights, and scales. Identify the language, required characters, content length, and reading context.
2. When the choice is delegated, examine visual references: proportions between headings and body text, type families, weights, reading width, and density.
3. Define a small set of typographic roles consistent with the project (for example: page title, section heading, body, label, data, and supporting text). Reuse tokens.
4. Test with realistic content, including long strings, accented characters, numbers, and changes in screen size.

## Mandatory rules

- Preserve existing or requested typography unless a change is authorized. Do not add external fonts unnecessarily; verify availability, licensing, and loading strategy when using a new family.
- Choose size, weight, line height, and reading width together. Do not use a universal size for every interface.
- Align visual hierarchy with the semantic hierarchy of the content. Do not use headings merely to obtain a font size; preserve the appropriate HTML structure.
- Distinguish levels through the smallest sufficient variation in size, weight, position, or spacing. Avoid making every piece of information equally prominent.
- Do not shrink text until it is illegible to fit a fixed-size box. Allow wrapping, expansion, or truncation with access to the full value when necessary.
- For tabular data, consider numeric alignment and tabular figures when they improve comparison. Use a monospaced font when code, identifiers, or alignment genuinely require it.
- Ensure suitable fallbacks, language character coverage, and text enlargement without loss of information; consult `accessibility.md` and `responsive.md`.

## Patterns to avoid

Oversized headings in work tools, systematically tiny supporting text, uppercase subheadings with excessive letter spacing, gratuitous mixing of type families, very thin weights on complex backgrounds, automatic use of the same font in every project, and bolding as a substitute for hierarchy.

## Adaptation and exceptions

In commercial or editorial pages, an expressive scale may communicate identity. In tables and technical tools, prioritize repeated reading and precision. Do not impose Inter, serif fonts, monospaced fonts, or a specific mathematical ratio as a universal default.

## Validation

- [ ] Do typographic levels correspond to different functions?
- [ ] Does the font suit the language, identity, and context?
- [ ] Do long text, numbers, and zoom preserve readability and task completion?
- [ ] Does the hierarchy work without relying solely on exaggerated font sizes?
