# Interface audit

You must audit new interfaces, redesigns, and local corrections before delivery. For a review-only request, audit the existing interface and recommend changes without editing it.

## Scope

Use the request, established behavior, and any [design brief or local note](design-brief.md) to identify expected outcomes. Resolve conflicts through [priority.md](priority.md). Keep provisional choices distinct from requirements.

Apply the [validation criteria](../rules/validation.md) across active profiles. Reuse evidence that still covers the same behavior and conditions. For every new interface or redesign, assess [anti-patterns](../rules/anti-patterns.md) in context. Where the work made consequential expressive decisions, apply the substitution, removal, and specificity diagnostics in [expression.md](../rules/expression.md#validation). For local corrections, limit review to the affected behavior and relevant regressions.

If inspection reveals an additional effect of the change, consult the [rule for that effect](classification.md#select-rules-by-what-changes) and recheck it.

## Inspect and resolve

1. When authorized tools permit, render and inspect the affected views at relevant sizes and states. Exercise the affected interactions through their outcomes. When a flow has a return path, exercise it and verify the expected state and focus. Compare observations with expectations.
2. If a check is blocked, try another authorized method where available. Review accessible code or supplied materials and identify what remains unverified. Do not claim visual inspection from code alone or infer working interactions from a screenshot.
3. For each material discrepancy, identify where and when it occurs, the observed result, and its effect on the user. Prioritize findings by impact. Separate defects from preferences.
4. When a material finding has competing corrections, follow the [comparison trigger](comparison.md#when-comparison-is-required). During implementation, fix issues within scope and rerun checks affected by each fix. Report material issues outside scope separately. For a review, pair findings with actionable recommendations.

**Hypothetical example.** Open a ticket's detail panel from a filtered queue and check that it shows the selected ticket. Close it and verify that the queue still has the same filters and keyboard focus returns to the control that opened the panel.

## Final checklist

Complete this once per audit across all active profiles.

- [ ] Does the evidence show which outcomes passed, failed, or remain unverified?
- [ ] Did you recheck fixes and disclose any blocked retests?
- [ ] Does the summary cover material findings, remaining risks, provisional decisions, and checks that could not be performed?

## Evidence, coverage, and findings

For the affected task, choose a small coverage matrix of relevant states and conditions: initial, loading, empty, error, success, keyboard/focus, narrow viewport, and return path where applicable. A local correction needs only affected behavior and plausible regressions. Record what was actually exercised, viewport and tools, observed outcome, and any blocked or inapplicable checks. Mark blocked checks unverified; do not infer interaction from a static image. Capture interaction, screenshot, or console evidence only when available and authorized; avoid sensitive data and do not install or transmit tools or data by default.

For each material finding, give the area and state, reproduction steps, observed evidence, user impact, contextual severity, confidence, recommendation, and status: confirmed (observed), suspected (reasoned but not reproduced), or unverified (a required check could not be performed). Distinguish facts from hypotheses and order by impact on access and task completion before cosmetic concerns. Severity is not a score for visual taste: an invisible focus indicator in an exercised dialog can block keyboard navigation; a dense card layout may instead be a hypothesis about hierarchy to discuss.

A review-only critique makes no edits: report what works, observed obstacles to the primary task, and opportunities with trade-offs. An audit emphasizes behavior and applicable criteria; refinement changes only authorized scope. Do not silently turn a critique or proposal into implementation.

Optional deterministic checks can flag verifiable signals, such as a control without an accessible name in the inspected state. Report location, rule, evidence, and limitations for human review. Passing is not proof of accessibility; a flag is not automatically a defect. Pills, gradients, and other visual conventions are not failures by themselves. Measure false positives before making any rule blocking.
