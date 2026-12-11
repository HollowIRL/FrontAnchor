# Documentation interfaces

## Objective

Help readers find reliable instructions, specifications, examples, and answers with minimal unnecessary navigation. Organize content so that readers can learn a task, perform it, or return to a precise reference later.

## Applicability

Use this profile when the primary task is consulting instructions, learning procedures, resolving questions, or looking up reference material. Examples include product manuals, developer documentation, API references, knowledge bases, and help centers.

A technical subject does not make a documentation page a technical tool. An interactive configuration or diagnostic tool embedded in documentation may warrant technical guidance for that area. Use [classification.md](../workflow/classification.md) and [priority.md](../workflow/priority.md). These priorities govern presentation and navigation; they do not authorize writing new product specifications or inventing examples of unsupported behavior.

## Inputs and procedure

1. Identify the intended readers, available source material, supported product versions, and principal documentation tasks. Determine whether readers need a procedure, conceptual explanation, troubleshooting guidance, or a precise lookup.
2. Inspect the actual content, existing terminology, page hierarchy, links, examples, and documentation conventions. Record material gaps or conflicting source information rather than guessing.
3. Choose a content structure suited to the amount and nature of the material. Apply [research.md](../workflow/research.md) when significant decisions about navigation, reading layout, or interaction remain unresolved.
4. Implement the reading and navigation experience using relevant universal rules. Preserve source meaning, identifiers, code examples, and official terminology unless a change is authorized.
5. Verify representative reading and lookup tasks, links, and interactive features where possible. Distinguish presentation checks from verification of technical content or executable examples.

## Contextual design priorities

### Structure by reader intent

Different documentation tasks benefit from different content organization:

| Reader's task | Candidate organization |
| --- | --- |
| Complete a task for the first time | Ordered steps with prerequisites and an expected outcome |
| Learn a concept | Explanation organized by dependency or conceptual relationship |
| Look up a field, command, or API | Consistent reference entries and stable identifiers |
| Resolve a problem | Symptoms, known causes, diagnostic steps, and supported remedies |
| Find an appropriate guide | Topic navigation, search, or a concise index |

Use these distinctions when they fit the available content. Do not invent separate sections, tutorials, or reference entries just to reproduce another documentation site's structure. If the documentation is short, a single well-organized page may be sufficient.

### Navigation and findability

Organize destinations around recognizable topics and tasks. Maintain a meaningful heading hierarchy and clear page titles. Avoid deep nesting and category duplication that make related material difficult to locate.

A large documentation collection may benefit from persistent topic navigation, search, breadcrumbs, and an on-page contents list. Choose the mechanisms that serve the actual scale and structure. Keep the current page and relevant section identifiable. A short manual does not need multiple navigation columns or search infrastructure.

Use stable, descriptive links and heading anchors when the platform supports them. Preserve existing URLs and anchor identifiers where feasible; if authorized changes require migration, identify affected links and use supported redirects or compatibility measures. Do not present a search field or version switcher that cannot perform its stated function. Distinguish a search with no results from a failed or unavailable search.

### Reading and reference layout

Use a readable text hierarchy and a line length appropriate for sustained reading. Allow code, wide reference tables, and diagrams the space their content requires. Avoid wrapping code or truncating identifiers in a way that changes their meaning. Provide controlled horizontal overflow or another usable presentation where necessary under [responsive.md](../rules/responsive.md).

Keep related examples, explanations, and warnings near the material to which they apply. Use semantic headings, lists, tables, and code blocks. Reserve callouts for distinct, consequential information such as an important limitation or prerequisite; do not convert every paragraph into a colored card or badge.

Differentiate inline code, commands, paths, parameters, and literal output from ordinary prose. Use consistent formatting and preserve meaningful whitespace. Follow [typography.md](../rules/typography.md), [layout.md](../rules/layout.md), and [components.md](../rules/components.md).

### Examples, procedures, and accuracy

Preserve the relationship between prerequisites, steps, and outcomes. If examples are supplied, retain their intended meaning and syntax. Do not invent API endpoints, flags, response fields, commands, installation requirements, or output values. When authorized to create an illustrative example, identify it as such if it is not verified and ground it in the available specification.

Distinguish supported functionality from planned, deprecated, or experimental functionality when the source establishes those states. Keep examples tied to the applicable version if known. Do not add a version label, update date, or compatibility claim merely to make a page look maintained.

When copy buttons, tabs for language variants, or runnable examples are appropriate, implement their actual behavior and use clear labels. Copy exactly the intended text, including meaningful whitespace, and report feedback based on the real outcome. Do not offer unimplemented interactive demonstrations or claim that an example has been executed when it has only been rendered.

### Visual stability and accessibility

Keep reading surfaces stable. Avoid scroll-triggered disappearance of paragraphs, shifting navigation, and unnecessary animations during lookup. Make sticky navigation and headers compatible with heading anchors, keyboard focus, and small screens. Use accessible expand/collapse controls if hiding optional detail is useful; do not conceal essential steps by default without a reason.

Provide text alternatives or equivalent explanations for necessary diagrams and screenshots. Avoid screenshots of text or code as a substitute for selectable content unless the visual itself is the subject. Apply [imagery.md](../rules/imagery.md), [accessibility.md](../rules/accessibility.md), [motion.md](../rules/motion.md), and [iconography.md](../rules/iconography.md). Preserve the project's identity without introducing a mandatory documentation theme.

## Mandatory boundaries

- Do not alter source facts, technical identifiers, version compatibility, commands, or documented behavior without authorization and supporting evidence.
- Do not fabricate missing instructions, examples, results, links, or release information. Mark missing or illustrative content appropriately under [copywriting.md](../rules/copywriting.md).
- Do not expose credentials, confidential configuration, or private project information in examples or research. Use safe, clearly identified placeholders where appropriate.
- Ensure navigation and interactive controls perform their stated functions. Do not imply that a search, copy action, version switch, or interactive example succeeded without evidence.
- Preserve applicable accessibility and existing functional behavior. Do not claim that code samples, technical procedures, or all links were verified unless the corresponding checks were performed.

## Reference grounding

Research documentation with comparable reader tasks and content scale: API lookup, installation guides, troubleshooting, component references, or user manuals. Inspect real documentation and official design-system guidance where relevant. A small guide should not inherit the complexity of an extensive developer portal just because the latter is visually polished.

Observe navigation depth, heading structure, reading width, placement of examples, treatment of long code and tables, and the way readers move between related topics. If tools permit, inspect actual navigation, anchor behavior, search, and responsive layouts. Record the evidence under `research.md`. A reference's technical instructions are not automatically valid for the target product; adapt structural principles only where compatible.

## Patterns to review

- Marketing-style headings and slogans that obscure a precise topic or task.
- Card grids for ordinary reference entries when a list, table, or heading hierarchy is more useful.
- Multiple competing navigation columns on short pages or repeated categories with unclear distinctions.
- Excessive icons, callouts, badges, and decorative highlights that weaken the meaning of important notices.
- Fake search, version selectors, copy buttons, or examples presented as verified when they are not.
- Code and tables that clip essential content, and sticky elements that obscure anchors or keyboard focus.

Evaluate these with [anti-patterns.md](../rules/anti-patterns.md). Retain appropriate conventions when they support the actual reader task.

## Adaptation and examples

A short installation guide may work as a single page with sequential steps. An API reference may require stable identifiers, a topic index, parameter tables, and examples. A troubleshooting knowledge base may prioritize symptom-based navigation. The format should follow the material, not the agent's preferred documentation framework.

Hypothetical example: a project has a small guide containing installation steps, configuration options, and known errors. Present installation in order, configuration in a reference section, and errors in a clearly linked troubleshooting section. Do not create an API explorer or version selector unless the project actually supports them. Preserve supplied commands and disclose whether they were tested.

## Validation

- [ ] Can a reader find a relevant topic, understand its purpose, and return to a specific section where applicable?
- [ ] Does the structure fit the type and amount of source material rather than a generic documentation template?
- [ ] Are headings, identifiers, links, and navigation labels meaningful and consistent?
- [ ] Are code, tables, examples, and warnings readable and appropriately positioned across supported sizes?
- [ ] Are source facts, commands, versions, and applicability preserved without fabricated content?
- [ ] Do search, navigation, anchors, copy controls, and other interactions work where implemented and tested?
- [ ] Can readers access essential content with keyboard navigation, zoom, and reduced motion where applicable?
- [ ] Were technical verification and visual validation distinguished, with untested content and interactions disclosed?
- [ ] Were research, identity, scope, and priority requirements respected?
