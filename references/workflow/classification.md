# Interface classification and profile selection

Classify the smallest page, screen, or workflow whose purpose affects the design. Inspect the request, project, and supplied materials for the audience, primary task, outcome, required content and interactions, and known usage conditions. Record material unknowns. Apply [priority.md](priority.md) to scope and constraints.

- **New work or redesign:** classify each materially distinct area in scope. Retain shared identity across areas. For a shared component, consider its actual uses.
- **Local correction:** reuse established context and consult affected rules. Reclassify only when the purpose changes or the decision depends on an unresolved distinction.
- **Audit:** classify the area under review and keep implementation within the authorized scope.

## Select by the primary task

| Profile | Select when users need to | Design emphasis |
| --- | --- | --- |
| [Commercial](../profiles/commercial.md) | Evaluate an offer or initiate a commercial relationship | Proposition, proof, product presentation, next action |
| [Operational](../profiles/operational.md) | Perform recurring work, manage records, or coordinate queues and tasks | Scannability, workflow continuity, reliable actions |
| [Technical](../profiles/technical.md) | Inspect, configure, model, calculate, or diagnose using specialized tools or data | Precision, units, predictable controls, accurate visualization |
| [Institutional](../profiles/institutional.md) | Find authoritative information or access an organization's services | Information architecture, authority, clear service paths |
| [E-commerce](../profiles/ecommerce.md) | Discover, compare, select, and purchase through a transactional catalog or buying flow | Product information, transparent costs, purchase states |
| [Editorial](../profiles/editorial.md) | Read or discover authored content | Reading hierarchy, attribution, discovery |
| [Portfolio](../profiles/portfolio.md) | Assess a person's or team's work, experience, or creative output | Authorship, evidence of work, individual identity |
| [Documentation](../profiles/documentation.md) | Learn a procedure, look up a specification, or troubleshoot | Findability, terminology, examples, stable reference structure |
| [Entertainment](../profiles/entertainment.md) | Play, watch, listen, or discover content for enjoyment | Entry, playback or play controls, continuity |
| [Community](../profiles/community.md) | Participate in discussions, share work, or interact with members | Conversation, audience, roles, moderation |

Choose by the task rather than the route name, industry, device, framework, or component. A dashboard may support queue triage or technical diagnosis. A pricing page may explain an offer while checkout serves a separate purchasing task. A studio can present its work alongside a distinct service offer.

A magazine's article uses editorial guidance, while a section dedicated to completing a documented procedure may use documentation guidance. A streaming player uses entertainment guidance, while member discussions around it may use community guidance.

## Mixed or uncertain areas

Use one primary profile per area when the dominant task is supported by evidence. Load secondary guidance only when a substantial task affects a decision. Classify separate workflows independently, or limit secondary guidance to the relevant part of a shared screen. When inseparable tasks have equal priority, record both and identify which decisions each governs.

- **Established:** the request or project establishes the dominant task.
- **Provisional:** evidence supports a tentative interpretation. State the assumption and keep choices reversible.
- **Unresolved:** the primary task is unknown and would materially change the work. Clarify as needed and continue independent work.
- **Unclassified:** the task is understood and falls outside the catalog, or classification adds no value to a narrow edit.

## Required routing

Carry out each applicable step as part of the task. Follow [priority.md](priority.md) throughout and keep the work within the requested scope.

For every new interface or redesign, you must load [anti-patterns.md](../rules/anti-patterns.md) before choosing the direction and apply it during the shared validation pass. For local corrections, consult it only for relevant warning signs.

1. Classify the affected area as described above and load the applicable profiles and [universal rules](../rules/). Treat profile priorities as contextual defaults unless a requirement is stated. If a profile is unavailable, use the table's design emphasis and the available rules. Report the gap when it affects the result.
2. Identify which decisions the request, supplied references, and existing project settle. Assess how much the identity depends on the user's personal preferences and follow [consultation.md](consultation.md) when its trigger applies. Evaluate the [research trigger](research.md) for consequential decisions that remain delegated. When it applies, carry out the research before deciding or implementing the affected design. Use the profile to focus the search and follow the research fallback if access or evidence is insufficient.
3. Consolidate significant decisions in the [design brief](design-brief.md) as its scope requires. For local corrections, keep the short note described there. Revisit classification if the task, scope, or interpretation materially changes.
4. Implement authorized changes. For interface changes and review requests, you must complete the [audit](audit.md) before delivery. Report material gaps, limits, and provisional decisions.

## Validation

- [ ] Does each classification match the actual task and its supporting evidence?
- [ ] Did mixed areas receive only relevant guidance?
- [ ] Were applicable steps performed, with any blocked step and its fallback accounted for?
- [ ] Are missing modules, provisional decisions, and remaining questions explicit where material?
