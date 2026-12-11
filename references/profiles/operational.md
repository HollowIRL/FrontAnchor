# Operational interfaces

## Objective

Support recurring work with clear records, predictable actions, and efficient movement between tasks. Organize the interface around what users need to find, decide, change, or verify during their work.

## Applicability

Use this profile when the dominant task is managing records, coordinating people or resources, processing requests, monitoring a queue, or completing recurring administrative work. Examples include inventory management, support desks, scheduling systems, and internal administration.

A dashboard, sidebar, or table does not establish this classification by itself. Use [classification.md](../workflow/classification.md) for mixed areas; a specialized diagnostic panel may require technical guidance. Apply [priority.md](../workflow/priority.md) throughout. The priorities below are contextual defaults unless a requirement is stated explicitly. They do not authorize additional features or changes to business rules.

## Inputs and procedure

1. Identify the recurring tasks, record types, known roles, available actions, and expected outcomes from the request and inspected implementation. Do not infer permissions, status transitions, or usage frequency from the appearance of an existing screen.
2. Determine which information users need before acting, which is only needed on demand, and which actions are frequent or consequential.
3. Inspect existing navigation, components, and terminology. Identify significant unresolved decisions and apply the trigger in [research.md](../workflow/research.md).
4. Select a structure that supports the principal workflow. Trace at least the main task from entry to completion, including relevant failure and recovery states.
5. Implement the authorized scope using applicable universal rules. Record significant structural decisions and validate the actual workflow when tools permit.

## Contextual design priorities

### Navigation and work context

Organize destinations by tasks or meaningful entities rather than by decorative categories. Use recognizable names and indicate the current location. Keep frequently used destinations within reasonable reach, but do not impose a sidebar when a short navigation bar or a simpler page structure is sufficient.

Preserve context when users move between a record list and its details. Where supported, retain the relevant filters, search terms, sort order, selection, and scroll position. Avoid returning users to an unrelated starting point after routine actions. Do not silently persist sensitive selections or data beyond the intended session.

### Records and information density

Choose representations based on the way records are used:

| Task | Candidate structure |
| --- | --- |
| Compare many records across shared attributes | Table with meaningful columns and aligned values |
| Scan a queue with a few decisive attributes | Compact list with clear state and priority |
| Inspect one record and its related information | Detail page or contextual panel |
| Move items through established workflow stages | Board or grouped list when the process supports it |
| Understand aggregate workload or outcomes | Summary or chart when the data answers a real question |

These are alternatives, not a component inventory. Do not introduce a board, chart, KPI strip, or dashboard merely because it is familiar in administrative software.

Order information by its relevance to the task. Keep repeated labels and decoration from competing with record content. Use consistent alignment and enough spacing to distinguish rows and groups. Compact layouts are useful when comparison and repeated scanning matter; they must not compromise readability, target sizes, or keyboard navigation. Follow [layout.md](../rules/layout.md), [spacing.md](../rules/spacing.md), and [components.md](../rules/components.md).

### Finding and acting on records

Offer search, sorting, filtering, and grouping only where they support known tasks and can be implemented correctly. Make active filters and the scope of results apparent. Distinguish a genuinely empty collection from a search with no matches. Do not imply that search covers fields or records that it cannot access.

Place frequent actions near the records or information they affect. Separate infrequent or destructive actions from routine ones. If bulk actions are supported, make selection scope and the number of affected records clear, especially when pagination or filtering is involved. Avoid hiding essential actions behind unexplained icons or hover-only menus.

### States and feedback

Use the system's actual state model. Distinguish loading, empty, unavailable, stale, unauthorized, and failed conditions where relevant; do not collapse them into a generic error or misleading success state. Use consistent status terminology and do not represent the same state through multiple decorative cues unless there is an identified comprehension or accessibility benefit.

Make the outcome of actions apparent. Where changes are asynchronous, distinguish an accepted request from a completed operation. Preserve recoverable input after failure when feasible. Confirm high-impact or irreversible actions when the consequences warrant it; avoid confirmations for every harmless action. Offer undo only when the underlying operation supports it.

### Visual treatment

Favor a stable hierarchy during repeated use. Keep ordinary labels direct and avoid promotional headings inside work areas unless requested. Use semantic color for meaningful states and apply [colors.md](../rules/colors.md) and [iconography.md](../rules/iconography.md). Prefer immediate feedback and meaningful transitions over repeated scroll reveals; follow [motion.md](../rules/motion.md).

Adapt layouts to actual devices and working conditions under [responsive.md](../rules/responsive.md). A dense desktop table may need an alternative presentation on a narrow screen, but required comparison and actions must remain available.

## Mandatory boundaries

- Preserve authorized workflows, actual permissions, data definitions, and state transitions. A hidden control is not a substitute for authorization enforced by the application.
- Do not invent records, statistics, notifications, roles, or actions to populate the design. Use clearly identified prototype data only when appropriate under [copywriting.md](../rules/copywriting.md).
- Do not indicate successful completion, live availability, or data freshness without corresponding system evidence.
- Maintain essential constraints and applicable accessibility requirements. Follow [accessibility.md](../rules/accessibility.md) even when a compact or specialized presentation is justified.
- Do not expand a local improvement into a product-wide redesign or alter existing business behavior without authorization.

## Reference grounding

When research is triggered, look for real interfaces that solve comparable operational problems. Search by task, such as ticket queue triage, record comparison, inventory filtering, scheduling conflicts, or bulk selection. Include the industry when domain conventions matter. Prefer evidence showing realistic records and interaction states over empty dashboard concepts.

Observe how users locate an item, distinguish its state, inspect details, execute actions, and return to their task. Record the actual evidence and its limitations under `research.md`. A screenshot of a table does not establish how its filters, permissions, or actions work. Do not copy a reference's features or data model merely to reproduce its appearance.

## Patterns to review

- Oversized greeting sections or decorative KPI cards that delay access to the work.
- Repeated icons, glowing status indicators, and nested cards that obscure the records themselves.
- Identical action placement for routine and destructive operations, or unclear bulk selection.
- Controls that reset filters or lose unsaved work without explanation.
- Artificial activity feeds, fictional metrics, or status labels disconnected from actual behavior.
- Tables that become unusable at smaller widths or layouts that hide necessary actions on hover.

Review these in context under [anti-patterns.md](../rules/anti-patterns.md). Their presence alone does not establish a defect.

## Adaptation and examples

A daily inventory screen may benefit from a compact table; a low-frequency approval workflow may need larger summaries and more explanation. A monitoring overview can legitimately use charts when trends are part of the task. A product can retain a distinctive visual identity without sacrificing the consistency of repeated operations.

Hypothetical example: a technician needs to locate a machine and initiate a remote session. A searchable record list with an unambiguous availability state and a clear access action may be more suitable than a grid of highly decorated machine cards. If diagnosing a connection is a separate specialized workflow, classify that area independently. Neither example implies permission to remove existing controls or introduce new functions.

## Validation

- [ ] Can a user identify the current area, find a relevant record, and reach the main action without unnecessary steps?
- [ ] Are information density, grouping, and component choices appropriate for the actual tasks?
- [ ] Are search, filters, selection, and navigation context understandable where supported?
- [ ] Are available actions, affected records, permissions, and outcomes represented accurately?
- [ ] Are relevant empty, loading, failure, and recovery states distinguishable?
- [ ] Are status indicators and decorative elements useful rather than redundant?
- [ ] Are keyboard, pointer, and responsive interactions usable under the applicable rules?
- [ ] Were the principal workflow and relevant failure paths exercised where possible, with untested behavior disclosed?
- [ ] Were research and priority requirements satisfied without expanding the authorized scope?
