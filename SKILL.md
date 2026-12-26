---
name: frontanchor
description: Design, implement, redesign, or audit web interfaces using project conventions, task-specific guidance, and real references. Use for websites, application screens, user flows, components, targeted UI fixes, and the /anchor-brainstorm design exploration command. Apply to the interface portion of mixed requests, including requests that describe only functionality. Do not apply to purely backend or non-interface work.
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

Select each area's profile by its task using the [one-line catalog](references/workflow/classification.md#select-by-the-primary-task), including local additions. Open only the selected guides. Reuse established context for narrow edits.

Use [rule selection](references/workflow/classification.md#select-rules-by-what-changes) to load the rules for the decisions in scope and their affected behavior. Open further rules when inspection or the audit reveals a relevant effect. Follow the required reading for new interfaces and redesigns.

## 3. Ground the direction

Follow the [project design guide procedure](references/workflow/design-brief.md#project-design-guide) when work affects visual identity or a shared interface convention.

Evaluate the [research trigger](references/workflow/research.md) independently of the profile. For a new interface or substantial redesign, research is mandatory when a significant visual or interaction decision remains open. For a local edit, limit research to significant gaps affecting it or explicit requests.

Complete required or requested research **before** settling or implementing the affected choices. Inspect real references with authorized tools. Apply the evidence and reuse rules to supplied references too. Do not invent observations. If evidence is insufficient, follow the research fallback and mark unsupported choices provisional.

List the open decisions that research can inform and use the [stop condition](references/workflow/research.md#when-to-stop) to close them as evidence supports the requested deliverable. Use the [adaptation guidance](references/workflow/research.md#select-and-adapt-references) to judge observed treatments in the target project.

Use [comparison](references/workflow/comparison.md) when alternatives are requested or viable options could materially change an open decision's outcome.

Before implementation, prepare or update the [design brief](references/workflow/design-brief.md) for new interfaces, substantial redesigns, and changes to shared conventions. Use a short note for local corrections within established conventions. Keep the record in working context unless saving is authorized and useful.

## 4. Act within scope

For **implementation**, carry the brief or local note through to working changes using the project's conventions and language. Revisit classification if the scope changes.

For **review only**, assess the existing direction and recommend changes without editing. For **a proposal only**, deliver the requested direction without claiming implementation or verification.

## 5. Verify and report

Before delivering changes or a review, you must run the [audit](references/workflow/audit.md) with the [validation criteria](references/rules/validation.md). Combine checks across profiles in one pass.

Check which authorized tools are available. When they permit, you must render and inspect the affected views and exercise the relevant interactions. For standalone snippets, use a safe, representative preview in isolation when feasible. Limit conclusions to the conditions tested. If blocked, follow the audit fallback and identify unverified outcomes.

During implementation, fix issues within scope and recheck affected behavior. Complete the final checklist once per audit.

Report the outcome, material decisions, consulted sources and their influence, remaining issues, and verification limits as applicable. Distinguish observed results from expectations.
