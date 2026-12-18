# Layout, composition, and hierarchy

## Objective

Organize the interface around the task and the relationships between content. Make the composition communicate priority before adding decoration.

## Applicability

Page structure, navigation, grids, main regions, panels, forms, flows, and action placement.

## Procedure

Use primary and secondary tasks, reading order, frequency of use, and required content to choose regions and expansion behavior. Inspect structural relationships and proportions in available references. Validate with realistic content and states before refining decoration.

### Section purpose

For each content section you add or reorganize, ask what the visitor learns, decides, or does there. Give each section a distinct purpose supported by the actual content. Combine sections that repeat the same answer for the same audience and need.

## Mandatory rules

- Preserve existing navigation, page patterns, and behavior within the scope defined by [priority.md](../workflow/priority.md).
- Give spatial priority to the primary task. The location and visibility of actions should reflect their frequency, importance, and risk.
- Use space, alignment, and heading hierarchy as the first means of separating sections; if insufficient, consider dividers, distinct surfaces, or functional containers.
- Group related information and keep controls close to the content they affect. Avoid repeating headings and actions without purpose.
- Choose the structure according to the data: tables for attribute comparison, lists for sequences or recurring reading, grids for independent items, and forms following the order of the task. Do not force symmetrical distribution.
- Do not add numbers or letters to headings, cards, or list items as decoration. Reserve visible sequence markers for required order, progress, or step references users need.
- Plan semantic order and focus order alongside visual order. Do not use CSS repositioning that makes keyboard navigation inconsistent.
- Do not invent sections, metrics, charts, or content to fill space. Use the composition that the actual content supports.
- Consider the effects of long text, loading, empty states, and different screen sizes; see `responsive.md`.

## Patterns to avoid

Promotional hero sections inside operational tools without reason; three columns for convenience; excessive boxes; sidebars on pages that do not need them; large empty areas that obscure the task; centering everything; overlays that block navigation.

## Adaptation and exceptions

Symmetry can facilitate comparison; asymmetry can communicate hierarchy; a hero section can be central to a commercial page. The choice depends on content and purpose, not a fixed preference. Specialized tools may require resizable regions, persistent panels, or internal scrolling, provided the behavior is predictable.

### Sequence markers

In a hypothetical gifting page, the headings “Escolha seu presente”, “Adicione seus dados”, and “Aproveite!” do not need number badges if they simply summarize the offer. In the checkout, “Etapa 2 de 3 · Dados de entrega” can orient the customer when it reflects actual progress. Preserve ordered-list semantics when the order matters.

## Validation

Check that hierarchy and navigation support the primary task and hold with representative content variation. For affected sequences, check that each visible number or letter conveys useful information and that any progress matches the actual flow.
