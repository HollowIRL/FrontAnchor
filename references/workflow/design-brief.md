# Design brief

For a new interface, substantial redesign, or change that sets a shared design convention, prepare or update a brief before implementing the affected decisions. For a local correction within established conventions, a short note on the affected behavior and rules suffices. For an audit, use the existing direction to assess the work and label proposed changes as recommendations.

## Project design guide

When work affects visual identity or a shared interface convention, consult the relevant sections of the target project's `DESIGN.md` or equivalent before evaluating the research trigger. Check the tokens, styles, or components that govern the affected area. If the guide is absent, use conventions supported by the implementation. If the guide and implementation differ, check the project's designated source of truth, apply [priority.md](priority.md), and report material unresolved conflicts. Treat third-party guides that the project has yet to adopt as [research references](research.md).

When authorized to record an approved shared convention, update the existing guide. If the project needs a new guide and its creation is in scope, use the [DESIGN.md template](../../templates/DESIGN.md) and follow the project's documentation conventions. Record the convention once with its scope and links to the relevant implementation. Keep task-specific research and provisional choices in the brief or local note.

## Build one record

Start with the [classification](classification.md) for the area. Complete any required [research](research.md) or its fallback before settling the direction. Reuse existing records and omit irrelevant fields. Record shared decisions once and add only the differences for each area.

| Field | What to retain |
| --- | --- |
| Scope | Affected area, audience, primary task, outcome, and applicable profiles. Flag tentative classifications. |
| Constraints | Explicit requirements, established conventions, and relevant rules or exceptions. Point to their sources, including applicable project guide sections. |
| Preferences | Stated preferences, explicitly delegated decisions, and assumptions made where preferences remain unknown. See [consultation.md](consultation.md). |
| Direction | Consequential choices about structure, identity, or interaction. Give a short reason and an observable result for each. For expressive choices, record the grounds they derive from under [expression.md](../rules/expression.md). |
| Evidence | Research trigger outcome and the basis for each delegated choice. Reuse the research record by linking to the observation, evidence level, and influence. Include those details here when they have no existing record. |
| Open decisions | Mark provisional choices and what would resolve them. Identify blocked decisions and the work that depends on them. |

Use [priority.md](priority.md) to resolve conflicts. Continue independent work while a decision is blocked. Apply the direction within scope and compare the result with the intended outcomes during the [interface audit](audit.md). Keep expected outcomes distinct from observed results.

## Reuse and updates

Keep the brief in working context by default. Save it in the target project only when authorized and useful. Follow the project's documentation conventions, update an existing brief in place, and exclude sensitive details.

On resuming work, compare relevant entries with the current request, implementation, and available evidence. Retain applicable decisions, revise superseded entries, and revisit research or checks only where their basis has changed or coverage is missing. A provisional choice stays provisional until the gap is resolved.

## Hypothetical example

A support team needs to return from a ticket to its filtered queue. The operational profile applies. The existing list already stores filters in the URL, so reuse that convention for the return link. The expected result is the same filtered list after viewing a ticket. Scroll restoration remains open pending confirmation of router support.

## Presenting a broad decision

For a broad change, present short blocks for the problem and evidence, open decision, viable alternatives and consequences, and any choice still needed. Scale to the task: do not add approval gates or a full specification to a local correction. An explicit user choice prevails; distinguish proposed from approved and observed from expected. Resolve conflicts through priority.md.
