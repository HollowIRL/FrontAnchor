# Layout, composition, and hierarchy

## Objective

Organize the interface around the task and the relationships between content. Make the composition communicate priority before adding decoration.

## Applicability

Page structure, navigation, grids, main regions, panels, forms, flows, and action placement.

## Procedure

1. Identify the primary task, secondary tasks, reading order, frequency of use, and required content.
2. Inspect the existing project and references: observe structures, proportions, groupings, and relationships between regions, not just their appearance.
3. Choose a structure that supports the task: a linear flow, list, table, dashboard, editorial composition, workspace, or another appropriate solution.
4. Define alignments, regions, widths, and expansion behavior. Validate with realistic content and states before refining decoration.

## Mandatory rules

- Preserve existing navigation, page patterns, and behavior in local changes. Do not redesign areas outside the scope to impose a new visual language.
- Give spatial priority to the primary task. The location and visibility of actions should reflect their frequency, importance, and risk.
- Use space, alignment, and heading hierarchy as the first means of separating sections; if insufficient, consider dividers, distinct surfaces, or functional containers.
- Group related information and keep controls close to the content they affect. Avoid repeating headings and actions without purpose.
- Choose the structure according to the data: tables for attribute comparison, lists for sequences or recurring reading, grids for independent items, and forms following the order of the task. Do not force symmetrical distribution.
- Plan semantic order and focus order alongside visual order. Do not use CSS repositioning that makes keyboard navigation inconsistent.
- Do not invent sections, metrics, charts, or content to fill space. Use the composition that the actual content supports.
- Consider the effects of long text, loading, empty states, and different screen sizes; see `responsive.md`.

## Patterns to avoid

Promotional hero sections inside operational tools without reason; three columns for convenience; excessive boxes; sidebars on pages that do not need them; large empty areas that obscure the task; centering everything; overlays that block navigation.

## Adaptation and exceptions

Symmetry can facilitate comparison; asymmetry can communicate hierarchy; a hero section can be central to a commercial page. The choice depends on content and purpose, not a fixed preference. Specialized tools may require resizable regions, persistent panels, or internal scrolling, provided the behavior is predictable.

## Validation

- [ ] Is the primary task identifiable and accessible?
- [ ] Does the structure follow the content rather than a generic template?
- [ ] Do alignments, regions, and actions maintain clear relationships?
- [ ] Does the interface work with more or less content than the initial example?
- [ ] Are visual order and navigation consistent?
