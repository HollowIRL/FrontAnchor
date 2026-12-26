# Continuity between views

## Applicability

Use this rule when work changes how people enter, advance, leave, or return to a task across screens or steps, or what context travels with them.

## Procedure

For each affected path, identify the **origin → trigger → destination → context to retain or clear**. Start from the project's navigation, state handling, and expected user task. Include relevant completion, cancellation, and return paths. Keep any useful notes in the existing brief or local note.

## Mandatory rules

- Route each action to the view or step that matches its purpose and actual outcome. Use the project's existing navigation and history conventions.
- Carry forward context that the destination needs and that the project allows it to retain. Preserve applicable filters, selected records, inputs, or position where users expect to resume work. Reset context that no longer applies.
- For supported direct entry or reload, provide an appropriate next step if the previous view or required context is unavailable. Preserve existing permissions and confirmation behavior.

## Hypothetical example

When a user opens a ticket from a filtered queue, return to that queue with its filters and position where supported. For a direct link to the same ticket, use the established queue destination when there is no originating queue view.

## Validation

During the [audit](../workflow/audit.md), exercise the affected paths and check the destination, retained context, and focus. Where affected and supported, test direct entry, reload, and browser back alongside in-app navigation.
