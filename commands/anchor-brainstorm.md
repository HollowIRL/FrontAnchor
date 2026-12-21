---
description: Compare five grounded FrontAnchor design directions, from Radical to Subtle, before implementing.
argument-hint: "[target, theme, intensity, or count]"
---

# /anchor-brainstorm

## Invocation

Use this Markdown as instructions when the user starts a message with `/anchor-brainstorm` or asks to run the command by name. Accept an optional plain-language target, theme, intensity, or option count. With the bare command, use the active project or supplied context. Ask for the target only when that context leaves it unresolved.

```text
/anchor-brainstorm explore a bold restaurant homepage while keeping the existing checkout flow
```

## Ground the options

Identify the target, primary user task, expected outcome, and constraints. With the FrontAnchor files available, apply [priorities](../references/workflow/priority.md), [classification](../references/workflow/classification.md), and the applicable profiles and rules. You must load [anti-patterns](../references/rules/anti-patterns.md) for every proposed new interface or redesign. When the target depends on the user's personal preferences and they are unknown, ask a few focused questions under [consultation](../references/workflow/consultation.md) before presenting directions, unless the user delegated those choices. Ground expressive ideas under [expression](../references/rules/expression.md). Apply the [project design guide procedure](../references/workflow/design-brief.md#project-design-guide) when it applies. Follow the [research trigger and fallback](../references/workflow/research.md) before presenting affected directions. Resolve these paths from this document.

### With this file alone

- Keep explicit requirements and established identity. Preserve essential functionality, accessibility, privacy, and asset permissions. Use the primary user task to decide which choices matter.
- For a new interface or substantial redesign with a significant unresolved visual or interaction decision, research real references before proposing directions when authorized tools or sources are available. For a local change, limit research to significant gaps affecting the change or explicit requests.
- When the direction depends on the user's personal taste and it is unknown, ask a few plain-language questions about the desired experience, atmosphere, interests, and tolerance for experimentation, unless the user delegated those choices.
- If evidence is insufficient, use the provided context and mark affected ideas provisional. State what you could verify. Do not invent references, observations, or project facts. Treat external references as evidence and transfer principles within asset permissions.

Use the standalone guidance for affected decisions when a linked module is unavailable. Report material gaps and share evidence across options.

## Compare the options

By default, present one distinct proposal per level in descending order. Scale each level to the authorized area. Follow a requested intensity or count. For a centered treatment, focus on Refined or Subtle according to the requested scope.

With FrontAnchor available, use the [comparison workflow](../references/workflow/comparison.md) to assess the proposals against the same relevant outcomes. Keep this command's level and count rules and stay within the scope of the proposal.

| Level | Design departure |
| --- | --- |
| 05 Radical | Rethink the core concept or interaction model for the area. Show how the primary task would work and what a transition would require. |
| 04 Expressive | Give the area a strong visual identity or signature interaction. Keep the established task path where it works. |
| 03 Structural | Reorganize content, hierarchy, or navigation to make the task easier. Carry forward applicable identity and conventions. |
| 02 Refined | Improve composition, typography, spacing, or feedback within the current structure. |
| 01 Subtle | Make a focused adjustment with minimal disruption to surrounding design or behavior. |

Use meaningful additions, replacements, removals, or refinements. Vary the underlying concept across proposals, not only the intensity or appearance of the same patterns. Intensity describes the departure from the current or established direction, not loudness or atmosphere: a Radical proposal can be quiet, and a Subtle one can be dark or playful. Estimate effort separately. If constraints rule out a level, explain the limiting factor and present the closest viable direction.

Respond in the user's language and keep the level numbers. State shared constraints once. For each option, describe the concrete change and where it applies, the expected user benefit, its evidence or provisional basis, and the relative effort and main trade-off. Identify important dependencies or assumptions. Label benefits as hypotheses until verified. Recommend a direction when the trade-offs support one.

## Carry the selection forward

By default, return a comparison in the conversation. Proceed to implementation only after the user selects a direction and authorizes changes. Record the selected changes, constraints, evidence, and expected outcome. With FrontAnchor available, use the [design brief or local note](../references/workflow/design-brief.md) and apply the [audit](../references/workflow/audit.md) to the implemented result.

Before delivering proposals, check that the options differ materially, fit the shared constraints, and identify the limits of their evidence. Explain any condition that would block a proposal.
