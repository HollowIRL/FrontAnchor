# Decision priorities and conflict resolution

Use this procedure for design decisions and conflicts. Apply it proportionately to the task and follow the host's instructions and actual permissions.

## Essential constraints

Maintain these throughout research, implementation, and review:

- Preserve authorized scope, required functionality, application behavior, and data integrity.
- Apply relevant [accessibility requirements](../rules/accessibility.md) and documented exceptions.
- Preserve factual accuracy. Distinguish actual behavior from simulation and use [copywriting](../rules/copywriting.md) and [component](../rules/components.md) rules for claims, states, and controls.
- Respect privacy, security, permissions, and [asset authorization](../rules/imagery.md).

If an explicit requirement conflicts with an essential constraint, seek a compatible solution first. If the conflict remains, explain it, propose the smallest viable change, and request authorization when needed. Continue independent work. Report material issues outside the requested scope and distinguish pre-existing from introduced issues where evidence permits.

## Priority order

| Priority | Source | Treatment |
| --- | --- | --- |
| 1 | Explicit user intent | Preserve requirements. Give stated preferences priority over delegated choices. Establish what the user wants to retain or adopt from supplied references. |
| 2 | Existing project identity | Use the current source of truth for tokens, components, typography, and behavior. Preserve conventions unless change is authorized or essential. |
| 3 | Functional context and [design profile](classification.md) | Use audience, task, and environment to identify contextual priorities. Essential functional requirements remain binding. |
| 4 | [Observed references](research.md) | Use relevant evidence to resolve significant visual gaps and adapt compatible principles. |
| 5 | [Universal design rules](../rules/) | Apply relevant procedures, defaults, warning signs, and checks. Essential constraints and mandatory procedures remain binding throughout. |
| 6 | Internal aesthetic judgment | Fill remaining gaps with coherent, reversible choices. Mark significant ungrounded choices as provisional. |

Use contextual defaults for choices that rely on internal judgment. A relevant observation can justify departing from a default when the adaptation fits the authorized scope, project identity, and user task. Essential constraints and mandatory requirements still apply.

Classify each consequential decision as explicit, established, delegated, or unresolved. Treat uncertain facts, permissions, and business rules as unknown. Missing preferences are unresolved, not delegated: only an explicit statement delegates consequential expressive decisions. Use [consultation.md](consultation.md) when they could change the direction. A broad preference such as “make it modern” leaves existing conventions and scope in force. Evaluate [warning signs](../rules/anti-patterns.md) and defaults in context.

## Resolve and verify

1. Inspect the scope, requested outcome, audience, implementation, and constraints. Identify applicable profiles and rules. Evaluate the research trigger before settling significant delegated aesthetic choices.
2. Compare options by fit, evidence, effect on behavior, and reversibility. Preserve the higher-priority decision when instructions conflict. Inspect available context when it is ambiguous.
3. At equal priority, prefer the compatible instruction most specific to the affected task or component. Apply later explicit revisions only to the decisions they change. Resolve remaining low-impact delegated choices using evidence and reversibility. Clarify consequential uncertainties.
4. Apply exceptions only under their stated conditions. Record the reason and retain other requirements. A decorative direction can justify ornamentation while accessibility and accuracy continue to apply.
5. Validate affected rules and exceptions. Report material decisions, limitations, and unresolved conflicts. For significant conflicts, keep a concise record in the working context and persist it only when authorized and appropriate.

For conflicting references or unavailable research tools, use the evidence and fallback procedures in [research.md](research.md).

## Examples

| Conflict | Resolution |
| --- | --- |
| An exclusive brand palette fails text contrast. | Try other pairings within the palette, then propose the smallest adjustment if needed. Report unverified or unresolved compliance. |
| The user requests cards and an anti-pattern flags excessive cards. | Use the requested cards and review grouping and hierarchy for unnecessary nesting. |
| A button fix exposes redundant icons elsewhere in a dashboard. | Correct the requested button within existing conventions and report broader issues separately if material. |
| The reference and requested product use different languages. | Preserve the requested language and adapt hierarchy and spacing to the real text. |

## Decision record

```text
Decision and affected scope:
Relevant requirements and essential constraints:
Conflicting sources:
Evidence and evidence level:
Resolution, rationale, and exception conditions:
Status: resolved | provisional | requires confirmation | blocked
Validation performed or pending:
```

Omit unused fields. Record observable evidence and concise rationales.
