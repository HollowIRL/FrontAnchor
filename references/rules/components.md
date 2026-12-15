# Components and grouping

## Objective

Choose components by function, avoid visual fragmentation, and ensure consistency between equivalent controls.

## Applicability

Cards, tables, lists, buttons, links, forms, badges, dialogs, menus, tabs, panels, and interaction states.

## Procedure

1. Identify the element's function: informing, navigating, performing an action, collecting data, selecting, or grouping.
2. Look for an equivalent component in the project. Reuse it before creating a variation.
3. Select the simplest component that fulfills the function. Define relevant states and semantics before styling it.
4. Validate the interaction with realistic content and relevant devices.

## Mandatory rules

- Separate content first through spacing and alignment. Use cards when they represent independent items (for example, comparable, clickable, or removable items) or when a bounded surface concretely helps the task.
- Avoid cards within cards. Nesting is acceptable only when it represents a clear functional relationship and does not create redundant borders, shadows, or fills.
- Use buttons for actions and links for navigation. Prefer native HTML elements and libraries already adopted by the project; do not recreate standard controls without reason.
- Link to the specific destination the label or icon promises. Use confirmed profile URLs for social links. Omit optional links whose destinations are unknown.
- Reuse established corner-radius styles for equivalent components. Distinct roles can justify distinct shapes, such as round avatars and rectangular buttons.
- Define one primary action per region or task when there is a clear hierarchy. Differentiate secondary and destructive actions according to their actual effects, not decoration.
- Use visible field labels, nearby instructions, and associated error messages. A placeholder does not replace a label.
- Do not introduce controls that appear functional but have no behavior. In prototypes, explicitly identify simulated or unimplemented interactions.
- Account for applicable states: default, hover, focus, pressed, selected, disabled, loading, success, error, and empty. Do not create fictitious states or promise completed actions before confirmation.
- Badges must communicate a useful category or state. Do not turn ordinary information into pills unnecessarily. Follow `iconography.md` for icons and `accessibility.md` for semantics and keyboard interaction.

## Patterns to avoid

Review shadows applied to every component, inconsistent styling for equivalent actions, and dialogs that interrupt simple tasks. See [anti-patterns.md](anti-patterns.md) for the cross-page review.

## Adaptation and exceptions

Cards may be appropriate for products, projects, or independent content. In a dashboard, metrics may sit directly in a horizontal band, with charts below separated by headings and space. Dense tables and compact controls may suit repetitive tasks, provided they remain legible and accessible.

## Validation

Exercise affected actions and states. Follow changed links to verify their promised destinations. Check that equivalent actions share behavior and semantics and that containers serve a clear function.
