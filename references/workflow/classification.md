# Interface classification and profile selection

Classify the smallest page, screen, or workflow whose purpose affects the design. Inspect the request, project, and supplied materials for the audience, primary task, outcome, required content and interactions, and known usage conditions. Record material unknowns. Apply [priority.md](priority.md) to scope and constraints.

- **New work or redesign:** classify each materially distinct area in scope. Retain shared identity across areas. For a shared component, consider its actual uses.
- **Local correction:** reuse established context and consult affected rules. Reclassify only when the purpose changes or the decision depends on an unresolved distinction.
- **Audit:** classify the area under review and keep implementation within the authorized scope.

## Select by the primary task

Match the primary task to one line below before opening any profile.

| Profile | Select when users need to |
| --- | --- |
| [Commercial](../profiles/commercial.md) | Evaluate an offer or initiate a commercial relationship. |
| [Operational](../profiles/operational.md) | Perform recurring work, manage records, or coordinate queues and tasks. |
| [Technical](../profiles/technical.md) | Inspect, configure, model, calculate, or diagnose using specialized tools or data. |
| [Institutional](../profiles/institutional.md) | Find authoritative information or access an organization's services. |
| [E-commerce](../profiles/ecommerce.md) | Discover, compare, select, or purchase through a catalog or checkout. |
| [Editorial](../profiles/editorial.md) | Discover or read authored content. |
| [Portfolio](../profiles/portfolio.md) | Assess a person's or team's work, experience, or creative output. |
| [Documentation](../profiles/documentation.md) | Follow a procedure, consult a reference, or troubleshoot. |
| [Entertainment](../profiles/entertainment.md) | Play, watch, listen, or discover content for enjoyment. |
| [Community](../profiles/community.md) | Participate in discussions, share work, or interact with members. |

Use the task to resolve ambiguous names. A dashboard can support queue triage or technical diagnosis. An offer page can use Commercial while its checkout uses E-commerce.

## Mixed or uncertain areas

Use one primary profile per area when the dominant task is supported by evidence. Load secondary guidance only when a substantial task affects a decision. Classify separate workflows independently, or limit secondary guidance to the relevant part of a shared screen. When inseparable tasks have equal priority, record both and identify which decisions each governs.

- **Established:** the request or project establishes the dominant task.
- **Provisional:** evidence supports a tentative interpretation. State the assumption and keep choices reversible.
- **Unresolved:** the primary task is unknown and would materially change the work. Clarify as needed and continue independent work.
- **Unclassified:** the task is understood and falls outside the catalog, or classification adds no value to a narrow edit.

## Select rules by what changes

Inspect the affected area before loading topic rules. Read the modules that govern the decisions in scope. Add a module when the change can affect another aspect of the interface, including neighboring content, shared components, or supported input modes. Reuse guidance already in context.

For every new interface or redesign, you must load [anti-patterns.md](../rules/anti-patterns.md) before choosing the direction and apply it during the shared validation pass. For local corrections, consult it only for relevant warning signs.

Apply accessibility constraints throughout. Read [accessibility.md](../rules/accessibility.md) for new interfaces, redesigns, and changes affecting semantics, accessible labels, focus, keyboard use, contrast, or other access needs.

| Decision affected | Read |
| --- | --- |
| Text, labels, messages, or claims | [Copywriting](../rules/copywriting.md) |
| Control behavior or appearance, link destinations, or containers | [Components](../rules/components.md) |
| Consequential state transitions, outcome feedback, or recovery actions | [States](../rules/states.md) |
| Paths between views or steps, return behavior, or context carried between them | [Flows](../rules/flows.md) |
| Structure, navigation, or hierarchy | [Layout](../rules/layout.md) |
| Grouping, alignment, or density | [Spacing](../rules/spacing.md) |
| Wrapping, overflow, reflow, zoom, or behavior across sizes and input modes | [Responsive design](../rules/responsive.md) |
| Font choices, type scale, or legibility | [Typography](../rules/typography.md) |
| Palette, contrast, or semantic color roles | [Colors](../rules/colors.md) |
| Symbols, markers, or icon-only actions | [Iconography](../rules/iconography.md) |
| Images, illustrations, or asset permissions | [Imagery](../rules/imagery.md) |
| Animation, transitions, or hover effects | [Motion](../rules/motion.md) |
| Identity, atmosphere, or signature treatments | [Expression](../rules/expression.md) |

For a wording correction that leaves the action, meaning for assistive technology, and layout intact, copywriting covers the edit. A changed link destination calls for components. A longer label that can wrap or hide a control at a supported width also calls for responsive design. Verify affected conditions during the audit.

## Required routing

Carry out each applicable step as part of the task. Follow [priority.md](priority.md) throughout and keep the work within the requested scope.

1. Classify the affected area from the catalog. Load the selected guides and use [rule selection](#select-rules-by-what-changes). Treat profile priorities as contextual defaults unless a requirement is stated. If a selected guide is unavailable, use its task description and the available rules. Report the gap when it affects the result.
2. Identify which decisions the request, supplied references, and existing project settle. Follow the [project design guide procedure](design-brief.md#project-design-guide) when work affects identity or a shared convention. Assess how much the identity depends on the user's personal preferences and follow [consultation.md](consultation.md) when its trigger applies. Evaluate the [research trigger](research.md) for consequential decisions that remain delegated. When it applies, carry out the research before deciding or implementing the affected design. Use the profile to focus the search and follow the research fallback if access or evidence is insufficient.
3. Follow the [comparison workflow](comparison.md#when-comparison-is-required) when its trigger applies. Consolidate significant decisions in the [design brief](design-brief.md) as its scope requires. For local corrections, keep the short note described there. Revisit classification if the task, scope, or interpretation materially changes.
4. Implement authorized changes. For interface changes and review requests, you must complete the [audit](audit.md) before delivery. Report material gaps, limits, and provisional decisions.

## Validation

- [ ] Does each classification match the actual task and its supporting evidence?
- [ ] Did mixed areas receive only relevant guidance?
- [ ] Did the modules consulted match the change and its effects?
- [ ] Were applicable steps performed, with any blocked step and its fallback accounted for?
- [ ] Are missing modules, provisional decisions, and remaining questions explicit where material?
