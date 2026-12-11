# Technical interfaces

## Workspace and controls

- Allocate space to the primary plot, map, canvas, model, or signal when the task depends on it. A configuration workflow may need a structured form. Keep the active mode, selected object, affected scope, and relevant parameters identifiable.
- Match controls to required precision. A bounded slider can support exploration. Provide numeric entry when exact values matter and synchronize paired controls.
- Keep the view extent, active selection, and available reset clear during zoom, pan, or inspection. Preserve meaningful settings until a reset is requested. Keep surrounding controls stable when a simulation or temporal view moves.

## Domain accuracy requirements

- Verify units, valid ranges, increments, defaults, and terminology against the implementation or specification. Convert underlying values when changing units. Preserve computational and stored precision when formatting for display, including meaningful signs, exponents, and zeros. Distinguish missing, invalid, unavailable, and zero.
- Match the representation to the analytical task. Label relevant scales, axes, series, units, and thresholds. Distinguish measured, derived, simulated, and illustrative data. Show gaps honestly and identify transformations that affect interpretation.
- Distinguish edited, previewed, applied, running, failed, and completed states. Feedback should identify the affected input or operation and supported recovery. Trigger expensive, remote, or irreversible operations deliberately. Describe the actual scope of cancel, reset, and undo.

## Research focus

Compare interfaces for parameter editing, signal analysis, plot inspection, or configuration validation. Identify which interaction principles transfer across domains and which depend on the reference's domain conventions.

## Validation

- [ ] Exercise representative and boundary inputs, including a failure or recovery path. Check active mode, displayed units, precision, and execution state.
- [ ] Verify calculations, conversions, or instrument behavior against appropriate domain evidence before claiming domain correctness. Record this separately from interface checks.
