# Portfolio interfaces

## Objective

Present a person's or team's work in a way that supports evaluation and communicates a distinctive, authentic identity. Use composition, visual language, and interaction to express the character of the work and its author when appropriate. Preserve a clear path to understanding the work, the author's contribution, and any requested next step.

## Applicability

Use this profile when the primary task is assessing someone's work, experience, creative output, or professional practice. Examples include developer, artist, photographer, designer, researcher, and studio portfolios. A gallery or personal biography alone does not establish this classification. Use [classification.md](../workflow/classification.md) for mixed sites. A studio may have a commercial service area, an editorial journal, or technical documentation alongside its portfolio.

Apply [priority.md](../workflow/priority.md) throughout. The priorities below are contextual defaults unless a requirement is stated explicitly. They do not authorize new personal claims, publication of private material, additional features, or a change of identity outside the requested scope.

## Inputs and procedure

1. Identify the intended visitors and what they need to evaluate: selected work, technical ability, creative practice, experience, or another stated purpose. Establish the available projects, actual contributions, assets, contact paths, and restrictions on disclosure. Do not invent professional goals or experience to complete a standard portfolio format.
2. Inspect the existing site and supplied work. Identify explicit aesthetic preferences, established visual conventions, interests that the author has chosen to communicate, and unresolved decisions. Distinguish the author's identity from the aesthetic preferences of the agent.
3. Determine what the work and personal material could communicate visually. Evaluate the research trigger in [research.md](../workflow/research.md) before making significant delegated design decisions. Use references that relate to the author's practice or the actual presentation problem, rather than searching for a generic portfolio template.
4. Consolidate an appropriate direction. Consider a restrained work-led presentation, a distinctive visual system, or a more expressive interactive concept according to the request. For open-ended work, compare plausible alternatives and their costs. Preserve a coherent relationship between the chosen theme, the content, and the existing identity.
5. Structure work, supporting context, personal material, and contact or navigation around actual visitor needs. Select components, assets, and interactions with meaningful roles. Distinguish creative proposals from features or assets authorized for implementation.
6. Inspect the rendered result when possible. Evaluate whether a visitor can understand the author and find the work, including through ordinary navigation, on smaller devices, and without optional interaction or motion. Report untested paths and unresolved content rather than treating visual polish as validation of the work itself.

## Contextual design priorities

### Work as evidence

Give the visitor enough information to understand what a project is, what the author contributed, and why it is relevant to the portfolio's purpose. Choose the appropriate degree of detail per work. A photograph may need context different from a software project, a research publication, or a collaborative design exercise.

Organize projects according to the supplied material and audience rather than enforcing uniform cards, thumbnails, or section counts. A small selection may benefit from substantial individual presentations; a large collection may need grouping, navigation, or filtering. An exceptional project can deserve more space than a minor one. Do not create fictional projects, clients, technologies, outcomes, employment history, or skill levels to populate empty areas.

For case studies, include the available problem, contribution, decisions, and result where useful. Distinguish individual contributions from collaborative work and concept projects from shipped products. If a result cannot be substantiated, describe the work without invented metrics. Use [copywriting.md](../rules/copywriting.md) to maintain an authentic register and accurate claims.

### Personal identity and visual language

Treat the author's actual interests, work, and stated preferences as potential sources of visual identity. A portfolio can communicate something personal through typography, spatial organization, rhythm, color, illustration, material references, or interaction. A theme need not be literal: an interest in a medium may inform a composition or interaction without requiring the whole site to imitate that medium.

Avoid assuming that every developer wants a terminal aesthetic, every photographer needs a monochrome gallery, or every creative professional wants experimental navigation. Do not infer personal characteristics or invent a biography from a genre preference, visual reference, or project title. If the author supplies little personal information, derive a reversible direction from the work and relevant evidence, and keep personal claims factual.

Create a coherent system rather than a set of unrelated novelty components. Decide where identity should be strongest, where work should take precedence, and which areas can remain visually quiet. Use [colors.md](../rules/colors.md), [typography.md](../rules/typography.md), [layout.md](../rules/layout.md), and [spacing.md](../rules/spacing.md) to support expression without sacrificing clarity. The objective is an appropriate identity, not a mandatory level of complexity or a signature FrontAnchor aesthetic.

### Presentation of projects and personal material

Use the medium that best communicates the actual work. Authorized photographs, screenshots, code examples, writing samples, recordings, and functional previews may each be appropriate. Follow [imagery.md](../rules/imagery.md) for asset authorization, accuracy, and alternatives. Do not invent screenshots or visual results for an existing project, or expose private client materials because they would improve the composition.

Personal sections may be concise, editorial, thematic, interactive, or omitted if not relevant to the request. Where the author supplies hobbies or motivations, consider how they can inform the design rather than automatically placing them in identical icon cards. A reading list, marginal notes, or a small themed component may fit the content; none is a required portfolio convention. Keep the actual facts distinguishable from the fictional framing of any creative presentation.

Use [components.md](../rules/components.md) and [iconography.md](../rules/iconography.md) to choose controls and content structures. Avoid default skill percentage meters, generic technology badges, repeated icons for every interest, or a stock timeline when they contribute little or imply unsupported measurements.

### Expressive interaction and motion

A portfolio may use interaction as a demonstration of the author's practice or as part of its atmosphere. Possible approaches include a small working software preview, a controlled exploration of a piece of work, a thematic collection, an interactive illustration when authorized, or a spatial transition that helps visitors understand relationships. A deliberate static composition is equally valid where interaction adds little.

Select the role of each major interaction: revealing relevant detail, showing a real capability, organizing exploration, or expressing a justified identity. A decorative effect can be valid when it contributes to that identity, but should not be introduced reflexively. Do not make essential content depend on discovering a hidden hotspot, completing a game, hovering with a mouse, or waiting for a sequence to finish. Provide an understandable direct path to projects and necessary information.

Follow [motion.md](../rules/motion.md) for scroll-driven reveals, resting states, reduced motion, and failure behavior. Reserve attention for meaningful visual moments and let ordinary text and images remain stable. Do not apply fade-ins to every item, substitute an arbitrary mixture of other effects, or add custom scrolling and cursor behavior merely because experimental portfolios often use them. If a requested experience is immersive, preserve usable navigation and alternative access appropriate to its scope.

Distinguish a functional demonstration from a mockup or proposed feature. Do not present a decorative interaction as evidence of skills, functionality, or project outcomes that are not established. Avoid introducing libraries, network requests, or complex features without an appropriate reason and authorization.

### Navigation and evaluation

Make it possible to find representative work and understand the author's role without navigating the entire experience. Select navigation according to the amount and structure of content. A single-page portfolio may need only a few clear links; a collection of substantial case studies may require a deeper structure and direct links. An unconventional navigation system should remain recognizable enough to use or have an ordinary alternative.

Provide contact, resume, source, or project links when they are supplied and relevant to the user's objective. Do not invent links, availability, contact details, downloads, or calls to action. A portfolio designed for artistic exploration need not be optimized for recruitment or sales. If commercial evaluation is a substantial secondary purpose, apply the relevant part of [commercial.md](commercial.md) without replacing the author's identity with marketing formulas.

### Responsive identity and accessibility

Preserve the expressive direction and the work's legibility across supported devices. Adapt compositions, visual scales, controls, and media rather than compressing a desktop experience into a narrow screen. Consider touch, keyboard navigation, zoom, reduced motion, focus, and loading behavior under [responsive.md](../rules/responsive.md) and [accessibility.md](../rules/accessibility.md). Ensure that a visitor can still evaluate the work when an optional effect, asset, or script is unavailable.

A portfolio's interface is itself a presentation of work, but visual novelty does not establish usability or implementation quality. Inspect both ordinary and expressive paths; do not claim that a visually successful page has improved hiring prospects, engagement, or perceived originality without evidence.

## Mandatory boundaries

- Preserve essential constraints, explicit author intent, existing identity, and authorized scope under `priority.md`. A personal theme does not authorize a whole-site redesign or disclosure of personal information.
- Do not fabricate work, credentials, contributions, personal interests, testimonials, metrics, links, or implementation claims. Distinguish fiction used as visual framing from factual statements about the author.
- Respect authorization and privacy restrictions for client work, photographs, personal details, code, and other assets. Research material is not permission to reproduce or publish it.
- Keep essential content and interactions accessible. Creative navigation, motion, and experimental interfaces must not eliminate a usable path to the work and information.
- Follow the research trigger and evidence requirements. Do not replace the author's identity with a reproduction of another person's portfolio or a recognizable brand.

## Reference grounding

Search for references by creative practice, presentation problem, and visual language. A developer's portfolio may benefit from studying software demonstrations, technical case studies, independent publications, or other relevant media, rather than only other developer portfolios. An author's stated interests can suggest references from games, print, film, typography, photography, or physical design. Do not assume that a particular source is appropriate merely because it shares a theme.

Non-web references can supplement interface research for composition, atmosphere, visual motifs, and information treatment when actually inspected. Record the material and what was observed according to `research.md`; a book cover or game still cannot establish web usability or the behavior of an interaction. For interactive ideas, seek relevant navigable references when available and identify which behaviors were actually examined. Use private details only within the authorized working context, not in external search queries.

Extract principles that can be adapted to the author's own work. Avoid copying distinctive artwork, fictional assets, proprietary interfaces, text, branding, or entire compositions. A theme inspired by another medium should remain an interpretation, not a replica. Consider alternatives that differ meaningfully in presentation and intervention size when exploration is requested; do not manufacture radical options simply to fill a list. Record important trade-offs and evidence limitations.

## Patterns to review

Use [anti-patterns.md](../rules/anti-patterns.md) to evaluate the whole page. Common candidates for review include interchangeable developer heroes, generic “passionate about technology” copy, ornamental terminal windows, unsubstantiated skill bars, identical project cards for unrelated work, excessive hover effects, repeated scroll reveals, decorative icon rows, and elaborate navigation that conceals projects. Also inspect whether rigid avoidance of visual expression has made the portfolio interchangeable. Judge the purpose and appropriateness of each pattern, not its presumed origin.

## Adaptation and examples

These hypothetical alternatives illustrate different degrees of expression. They are neither required components nor findings from reference research.

| Context | Possible direction |
| --- | --- |
| Developer with a few substantial projects | Selective project presentations with real interface images if authorized, explicit contributions, and direct source or demo links where available. |
| Photographer with extensive work | Image-led organization, considered sequencing and grouping, and clear access to individual collections; avoid a gallery structure that obscures the images. |
| Researcher | A publication-led or editorial composition with accurate project context and accessible links; visual personality can be communicated through typography and organization. |
| Personal section about horror media, coffee, and solving problems through software | Consider a subtle set of editorial notes, a collection arranged around real interests, or an expressive inventory-inspired interaction. Preserve the facts, avoid copying game artwork, and keep the content accessible without interaction. |
| Existing portfolio with an established experimental identity | Refine the requested area within that identity; do not normalize the whole site to a conventional layout unless authorized. |

When asked to explore a particular component, propose changes only within that scope and respect the requested degree of creative intervention. A radical local idea need not alter the rest of the page. Explain how the idea supports the author's identity, what it would replace or add, and its implementation and accessibility implications. Brainstorming does not authorize implementation. When the user requests a concrete change, apply the ordinary priority and research procedures at the appropriate scope.

## Validation

- [ ] Can the intended visitor locate representative work, understand the author's contribution, and find relevant next steps?
- [ ] Does the visual direction express the actual author or work rather than an assumed professional stereotype or generic portfolio template?
- [ ] Do project presentation and personal sections suit the content, with accurate facts and no fabricated achievements or interests?
- [ ] Were assets and disclosures authorized, with concepts, prototypes, and missing materials distinguished from existing work?
- [ ] Do expressive elements have coherent roles, and is essential content accessible without discovering or completing optional interactions?
- [ ] Are navigation, direct links, demonstrations, and other controls understandable and functional where tested?
- [ ] Were responsive layouts, keyboard and touch access, motion, and loading or fallback behavior checked where possible?
- [ ] Were scope, existing identity, research, and priority requirements respected, including in narrowly targeted creative work?
- [ ] Were unresolved content, unverified interactions, and limits of the visual review disclosed without claiming unsupported outcomes?
