---
name: frontanchor
description: Design, implement, redesign, or audit web interfaces using project conventions, task-specific guidance, and real references. Use for websites, application screens, user flows, components, targeted UI fixes, and the /anchor-brainstorm design exploration command. Apply to the interface portion of mixed requests, including requests that describe only functionality.
metadata:
  icon: assets/logos/StaticIcon.png
---

# FrontAnchor

You must follow every applicable step, even for a one-line request. Read each required module before making the decisions it governs. Resolve links relative to their containing file. Reuse current guidance across steps.

When the user invokes `/anchor-brainstorm`, follow the [brainstorm command](commands/anchor-brainstorm.md) to compare grounded design alternatives. Apply the scope, guidance, and research steps below.

## 1. Establish scope

Read [priority](references/workflow/priority.md) and [classification](references/workflow/classification.md) first. Follow their priority order, essential constraints, and required routing throughout. Inspect the request, supplied materials, and project for the primary task, expected outcome, and authorized scope.

Make delegated design choices without requiring the user to specify a style. When the identity depends on personal preferences that are unknown and not delegated, follow [consultation](references/workflow/consultation.md) before committing to a direction. Clarify material gaps that context and authorized research cannot resolve. Never invent facts, permissions, or business requirements. If a step is blocked, use its documented fallback, disclose the gap, and continue independent work.

## 2. Load the applicable guidance

Select profiles by task from the classification catalog, including local additions. Load only the profiles relevant to each area. Reuse established context for narrow edits. These hypothetical examples illustrate mixed products.

| Product | Tasks and profiles |
| --- | --- |
| Studio site | [Assess past work](references/profiles/portfolio.md), [evaluate an offer](references/profiles/commercial.md), [buy a product](references/profiles/ecommerce.md) |
| Service portal | [Find official requirements](references/profiles/institutional.md), [process applications](references/profiles/operational.md), [analyze measurements](references/profiles/technical.md) |
| Learning platform | [Read articles](references/profiles/editorial.md), [follow a procedure](references/profiles/documentation.md), [watch a video](references/profiles/entertainment.md), [join a discussion](references/profiles/community.md) |

For **every new interface or redesign**, you must load [anti-patterns](references/rules/anti-patterns.md) before choosing a direction and apply it during the audit. Judge warning signs in context. For local corrections, consult only relevant signs.

Apply [accessibility](references/rules/accessibility.md) throughout. Load the rules for all affected decisions, including effects on surrounding content.

| Decision | Required rule |
| --- | --- |
| Structure, navigation, hierarchy | [Layout](references/rules/layout.md) |
| Grouping, alignment, density | [Spacing](references/rules/spacing.md) |
| Reflow, zoom, input modes | [Responsive design](references/rules/responsive.md) |
| Controls, containers, states | [Components](references/rules/components.md) |
| Labels, messages, claims | [Copywriting](references/rules/copywriting.md) |
| Fonts, type scale, legibility | [Typography](references/rules/typography.md) |
| Palette, contrast, semantic roles | [Colors](references/rules/colors.md) |
| Symbols, markers, icon-only actions | [Iconography](references/rules/iconography.md) |
| Images, illustrations, asset permissions | [Imagery](references/rules/imagery.md) |
| Animation, transitions, hover effects | [Motion](references/rules/motion.md) |
| Identity, atmosphere, signature treatments | [Expression](references/rules/expression.md) |

## 3. Ground the direction

Evaluate the [research trigger](references/workflow/research.md) independently of the profile. For a new interface or substantial redesign, research is mandatory when a significant visual or interaction decision remains open. For a local edit, limit research to significant gaps affecting it or explicit requests.

Complete required or requested research **before** settling or implementing the affected choices. Inspect real references with authorized tools. Apply the evidence and reuse rules to supplied references too. Do not invent observations. If evidence is insufficient, follow the research fallback and mark unsupported choices provisional.

Before implementation, prepare or update the [design brief](references/workflow/design-brief.md) for new interfaces, substantial redesigns, and changes to shared conventions. Use a short note for local corrections within established conventions. Keep the record in working context unless saving is authorized and useful.

## 4. Act within scope

For **implementation**, carry the brief or local note through to working changes using the project's conventions and language. Revisit classification if the scope changes.

For **review only**, assess the existing direction and recommend changes without editing. For **a proposal only**, deliver the requested direction without claiming implementation or verification.

## 5. Verify and report

Before delivering changes or a review, you must run the [audit](references/workflow/audit.md) with the [validation criteria](references/rules/validation.md). Combine checks across profiles in one pass.

Check which authorized tools are available. When they permit, you must render and inspect the affected views and exercise the relevant interactions. For standalone snippets, use a safe, representative preview in isolation when feasible. Limit conclusions to the conditions tested. If blocked, follow the audit fallback and identify unverified outcomes.

During implementation, fix issues within scope and recheck affected behavior. Complete the final checklist once per audit.

Report the outcome, material decisions, consulted sources and their influence, remaining issues, and verification limits as applicable. Distinguish observed results from expectations.
