# Responsive design and adaptation

## Objective

Preserve relevant content and functionality across different screen sizes and interaction methods without imposing the same composition on all devices.

## Applicability

Pages, web applications, navigation, tables, forms, dashboards, visual content, and components that vary with viewport size, container size, or zoom.

## Procedure

1. Identify known devices, tasks, and restrictions. In existing projects, inspect breakpoints and patterns before changing them.
2. Establish the order of content and actions that must remain available. Determine where the composition stops working and needs to change.
3. Use fluid layouts, flexible dimensions, and content-driven breakpoints. Adapt controls and navigation to the interaction method.
4. Render at representative sizes, including thresholds where the layout changes, and with long content. If the environment does not permit rendering, perform a static review and record the limitation.

## Mandatory rules

- Preserve the primary task and essential actions. Do not hide functionality on smaller screens without a usable alternative and justification.
- Avoid page-level horizontal scrolling, clipping, and unintended overlaps. Allow local scrolling when two-dimensional content genuinely requires it, such as tables and visualizations, without compromising the rest of the page.
- Do not treat the mobile version as a miniature desktop version. Reorganize groups, navigation, columns, and actions according to task requirements.
- Do not use fixed widths or heights when content needs to accommodate long text, translations, zoom, or resizable windows.
- Ensure menus, dialogs, fixed headers, and action bars do not obstruct reading, focus, or access to controls. Account for virtual keyboards in mobile forms.
- Do not rely on hover alone. Consider pointer, touch, and keyboard interaction. Consult `accessibility.md` for reflow and target criteria.
- Preserve identity, hierarchy, and meaning during layout changes; do not change focus order in a way that conflicts with the composition.
- Test sizes required by the project. When unspecified, select a sample of narrow, intermediate, and wide screens (for example, 360, 768, and 1440 CSS px), and check transitions between them. These are test samples, not prescribed breakpoints.

## Patterns to avoid

Stacking everything without hierarchy; missing mobile navigation; tables compressed until illegible; clipped text and buttons; layouts that work only at the reference viewport; duplicated components that do not preserve state and semantics.

## Adaptation and exceptions

An explicitly desktop-only tool may prioritize its target environment and declare its support limits without disregarding zoom, resizing, and applicable accessibility requirements. A complex technical interface may preserve a two-dimensional workspace while surrounding controls and information adapt.

## Validation

- [ ] Does the primary task work at the specified sizes and on the specified devices?
- [ ] Is the interface free from unintended overflow, clipping, or overlap?
- [ ] Were long content, zoom, navigation, and focus checked?
- [ ] Do essential actions remain available through touch, keyboard, and pointer interaction as applicable?
- [ ] Were tested sizes and limitations recorded?
