# Generic patterns and anti-slop review

## Objective

Use this index to review visual direction, implementation, and rendered results for repeated choices without a clear purpose. Follow each linked module for the applicable rule.

## Procedure

1. Identify the elements that dominate the composition and recurring patterns. Examine the entire page, not isolated components.
2. Ask what functional, communicative, or aesthetic purpose each pattern serves and what project evidence supports that choice.
3. Correct genuine problems within scope using the linked rules. Compare the result with the visual direction and inspect the rendered page when available.

## Catalog of warning signs

| Sign | Review question | Responsible rule |
| --- | --- | --- |
| Automatic blue/purple gradient, glow, or dark mode | Does the identity or a reference support the choice? | [Colors](colors.md) |
| Glassmorphism, shadows, or borders on every surface | Does the separation improve readability, depth, or interaction? | [Components](components.md) |
| Translucent header that becomes hard to read over photos or text while scrolling | Does navigation stay legible over the backgrounds that actually pass beneath it? | [Colors](colors.md), [Responsive design](responsive.md) |
| Cards for every piece of information, nested cards | Is there functional independence or a genuine grouping need? | [Components](components.md) |
| Equivalent buttons or cards with inconsistent corner radii | Does the change in shape convey a different role or follow an established convention? | [Components](components.md) |
| Three cards, three benefits, and three icons in every section | Does the quantity follow from the content or from a formula? | [Layout](layout.md), [Copywriting](copywriting.md) |
| Automatic `1, 2, 3`, `01, 02, 03`, or `A, B, C` labels on steps, headings, or cards | Would removing the markers obscure a required order, progress, or a useful reference? | [Layout](layout.md#sequence-markers) |
| Hero, slogan, and uppercase subheading in an operational tool | Does the composition support the primary task? | [Layout](layout.md), [Typography](typography.md) |
| Hero with several equally prominent calls to action and competing visual effects | Can visitors identify the offer and primary action at a glance? | [Layout](layout.md), [Components](components.md) |
| Oversized headings, trendy font, and tiny supporting text | Is the hierarchy legible and appropriate to the task? | [Typography](typography.md) |
| Pills and badges on every piece of information | Is there a relevant state or category to communicate? | [Components](components.md) |
| Icons attached to nearly every heading, label, button, or card | Does each icon improve recognition or interaction, and would the page remain equally clear without it? | [Iconography](iconography.md) |
| Repeated sparkles, glowing dots, accent markers, and icons inside colored squares | Do these markers communicate a real state or support the project identity, or are they a decorative formula? | [Iconography](iconography.md), [Colors](colors.md) |
| Large icon paired with a tiny, hard-to-read action label | Does the visual emphasis help users identify the action and read its label? | [Iconography](iconography.md), [Typography](typography.md) |
| Multiple visual cues repeating the same status | Can the state be communicated clearly and accessibly with fewer competing cues? | [Iconography](iconography.md), [Components](components.md) |
| Enormous empty areas or excessively padded boxes | Does the density suit the frequency of use and the content? | [Spacing](spacing.md) |
| Generic illustration, fictitious mockup, or unrelated image | Is the asset authorized, truthful, and useful? | [Imagery](imagery.md) |
| Blanket scroll reveals, exit fades, or arbitrary variation of effects | Does each effect serve a distinct purpose and keep ordinary reading stable? | [Motion](motion.md) |
| Cards that bounce or tilt on every hover, or hover borders that shift neighboring items | Does the effect clarify interaction and keep the surrounding layout stable? | [Motion](motion.md) |
| Vague promises, fabricated testimonials, and false metrics | Is the content factually grounded and purposeful? | [Copywriting](copywriting.md) |
| Social icon that points to `#`, a platform homepage, or a missing profile | Does the link reach the specific account it represents? | [Components](components.md) |
| Generic browser title, starter favicon, missing share preview, or placeholder brand name in a footer | Do the page's identity and public metadata match the actual product? | [Copywriting](copywriting.md), [Validation](validation.md) |
| "Bolder" or "more personal" answered with larger type, more saturation, more animation, or more decoration | Did the concept change, or only the intensity of the same patterns? | [Expression](expression.md) |
| Identity that would fit any author or subject, justified after the fact | Can the direction be traced to this project's subject, audience, authorship, or stated preferences? | [Expression](expression.md) |
| Attractive desktop, clipped mobile layout, invisible focus | Does the interface remain usable outside the ideal scenario? | [Responsive design](responsive.md), [Accessibility](accessibility.md) |

## Mandatory rules

Treat these signs as prompts for review under [priority.md](../workflow/priority.md). Judge the result by purpose, coherence, and evidence. Arbitrary counts and prescribed styles, including minimalism or editorial layouts, can turn the review itself into a formula.

Apply this catalog to the proposed or delivered interface. During [research](../workflow/research.md#select-and-adapt-references), assess a source's relevance and retain observations that can inform the project.

## Validation

Review dominant choices against the project, request, or observed references. Resolve warning signs in context. For cumulative motion, use [motion.md](motion.md).

## Reference

- [Aftermark AI, Vibe Coded Websites Report](https://docs.google.com/document/d/e/2PACX-1vTnLEdwSF1HPkuwOkuNneXGCaQAw5N2nnRf7cX_B4zuBLf2VTMi4Yh59gqS-eeVqYpa11iFQYmRjVBW/pub) collected examples of visual, interaction, and content patterns.
