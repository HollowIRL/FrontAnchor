# Technical interfaces

## Objective

Support precise inspection, configuration, calculation, modeling, diagnosis, and manipulation of specialized information. Make the relationship between inputs, operations, and results understandable and predictable.

## Applicability

Use this profile when the dominant task depends on specialized tools, measurements, parameters, or representations. Examples include graphing applications, engineering tools, scientific software, diagnostic consoles, and configuration editors. A technology-themed site or an interface containing charts does not automatically qualify. A queue of devices may be operational, while a tool used to diagnose one device may be technical.

Use [classification.md](../workflow/classification.md) to determine scope and [priority.md](../workflow/priority.md) to resolve conflicts. These priorities guide design choices; they do not define domain algorithms, acceptable measurement tolerances, engineering requirements, or additional functionality.

## Inputs and procedure

1. Identify the user's technical task, available inputs, outputs, control relationships, and known domain conventions. Inspect the implementation, supplied specifications, and actual data model where accessible.
2. Separate confirmed units, valid ranges, precision, defaults, and constraints from unresolved domain details. Do not choose them for aesthetic convenience.
3. Identify the primary working surface or task sequence, supporting controls, and information needed to interpret the output. Determine which changes are immediate, staged, or expensive to compute, based on actual behavior.
4. Apply [research.md](../workflow/research.md) when significant design direction is missing. Look for interfaces addressing similar technical interactions, not just software in the same industry.
5. Implement a coherent arrangement of controls and outputs within the authorized scope. Verify representative inputs, boundary conditions, and recovery behavior where the underlying implementation and tools allow it.

## Contextual design priorities

### Working surface and controls

Allocate space according to the task. If manipulating a plot, map, canvas, model, or signal is central, give that surface adequate working area and place relevant controls and results within reach. A configuration form with no visual workspace may instead need a simple structured sequence. Do not impose a multi-panel IDE layout on every technical tool.

Group controls by the operation or parameter relationship they affect. Distinguish editing, inspection, selection, and execution modes where they exist. Keep the active mode, selected object, and affected scope identifiable. Use persistent labels and place contextual information near the relevant controls. Make toolbars, expandable groups, and adjustable panels available only when they solve an identified need.

Use controls suited to the required precision. A slider can support exploration across a bounded range, while a numeric field may be needed for exact values. Combine them only when both functions are useful and values stay synchronized. Use native or established control patterns where possible; see [components.md](../rules/components.md).

### Units, values, and terminology

Display units alongside inputs, outputs, and axes when relevant. Use terminology consistent with the domain and the product language. Do not change a unit label without converting the underlying value correctly. Do not change accepted ranges, increments, defaults, or the meaning of a parameter without an established requirement.

Distinguish display precision from computational precision. Formatting a value must not silently change the stored value or imply unsupported measurement accuracy. Preserve signs, exponents, significant distinctions, and meaningful zero values. Explicitly distinguish missing, invalid, unavailable, and zero values. For conversions or rounding, follow the actual specification; surface uncertainty if it is not defined.

Align comparable numerical values when it improves scanning. Choose readable notation and sufficient space for negative numbers, large magnitudes, and localized formats. Consult [typography.md](../rules/typography.md) and [copywriting.md](../rules/copywriting.md).

### Visualization and interpretation

Select a representation that supports the intended analytical task. A chart may help users identify trends, a table may support exact comparisons, and a schematic may clarify relationships. Do not add graphical elements solely to make the product look technical.

Label axes, scales, units, series, and meaningful thresholds where needed. Distinguish measured, derived, simulated, and illustrative data. Represent missing samples or unavailable results accurately; do not interpolate, smooth, truncate, or transform data in a way that misrepresents it. Identify transformations when they affect interpretation. A visual display must not substitute for an accurate computation or domain validation.

When zoom, pan, selection, or inspection are supported, keep the visible extent and active selection intelligible. Provide a way to return to an appropriate view when necessary. Preserve meaningful settings unless a reset is requested. Provide accessible alternatives for relevant graphical information under [accessibility.md](../rules/accessibility.md) and [imagery.md](../rules/imagery.md).

### Execution and feedback

Match the control behavior to the underlying operation. Distinguish edited values from applied settings, preview from committed output, and a running operation from a completed result. Where a calculation or command may fail, show the known problem near the affected context and identify the supported recovery action.

Use automatic recalculation when appropriate to the actual tool; use explicit apply or run actions when the workflow requires deliberate execution. Do not introduce expensive, irreversible, or remote operations as incidental effects of input changes. If interruption, undo, reset, or cancellation is supported, represent its scope and limitations correctly.

### Visual treatment

Favor readable labels, stable alignment, and predictable control positions. Technical information may need high density, but density is a consequence of the task, not an aesthetic goal. Monospace type may be useful for code, identifiers, or aligned values; it is not a required font for the whole interface.

Use color and iconography to communicate real distinctions. Avoid decorative telemetry, false live indicators, arbitrary gridlines, and animation that makes values or controls hard to inspect. Preserve stable views for reading and comparison; motion can be appropriate for simulation, temporal data, and feedback. Apply [motion.md](../rules/motion.md), [colors.md](../rules/colors.md), and [iconography.md](../rules/iconography.md).

## Mandatory boundaries

- Preserve the actual domain semantics, units, calculations, valid input constraints, and permissions. Do not infer missing scientific, engineering, or diagnostic facts from a reference's appearance.
- Do not introduce fictional measurements, unimplemented controls, misleading visual precision, or unsupported claims of accuracy.
- Do not silently apply changes to consequential settings or portray a pending or failed command as successful.
- Maintain applicable accessibility and responsive behavior. Essential two-dimensional workspaces may require specialized scrolling or alternative views under [responsive.md](../rules/responsive.md); this does not exempt the rest of the interface.
- Distinguish visual and interaction testing from verification of domain correctness. Report material unknowns and do not claim a calculation or instrument has been validated unless it has actually been checked against appropriate evidence.

## Reference grounding

Research comparable tasks such as parameter editing, plot inspection, signal analysis, model manipulation, or configuration validation. Consider real desktop tools, web applications, official demonstrations, and domain-specific interface documentation. Where a reference comes from another field, identify which interaction principle transfers and which domain conventions do not.

Observe the arrangement of controls and working surfaces, units, selection feedback, output inspection, and relevant error handling. Static images cannot establish numerical correctness, keyboard behavior, or execution semantics. Record observed evidence under `research.md`; use internal knowledge only as the fallback described there.

## Patterns to review

- Charts without interpretable scales, units, series names, or data provenance.
- Decorative dashboards or status glows with no corresponding measurements.
- Excessive nested panels or arbitrary control groups that reduce working space.
- Sliders without precise value entry where exact settings are required.
- Ambiguous applied versus pending values, or controls that change unrelated settings unexpectedly.
- Repeated transitions that interrupt inspection, or a narrow layout that hides essential controls.

Use [anti-patterns.md](../rules/anti-patterns.md) to assess the actual consequences of these patterns. Do not remove a domain convention merely because it looks complex.

## Adaptation and examples

A graphing calculator may emphasize a plot and expression editor, while a configuration tool may require a clear sequence of form sections and validation. A simulation may appropriately animate a working surface while leaving its controls stable. A diagnostic tool may prioritize a readable history of measurements over decorative summary indicators.

Hypothetical example: a tool accepts a physical quantity and displays a derived value. Place the input unit beside its field and the output unit beside the result, show the actual validation state, and preserve the distinction between display rounding and calculation. Do not invent accepted bounds, conversion factors, or a computation method to make the interface appear complete.

## Validation

- [ ] Are controls and working surfaces arranged around the specialized task rather than a generic dashboard pattern?
- [ ] Can users identify the active mode, selected object, and scope of an operation where applicable?
- [ ] Are units, notation, precision, ranges, and defaults consistent with available domain evidence?
- [ ] Are data representations interpretable without misleading scales, missing-value handling, or fabricated measurements?
- [ ] Are preview, pending, applied, running, failed, and completed states distinguishable where relevant?
- [ ] Were representative inputs and relevant error or boundary paths checked where possible?
- [ ] Are relevant values, controls, and visualizations accessible and usable at supported sizes?
- [ ] Were unverified domain behavior and limitations reported separately from visual validation?
- [ ] Were research, identity, priority, and scope constraints respected?
