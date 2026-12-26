# Interface states and recovery

## Applicability

Use this rule when work changes a consequential state, the event that triggers it, the outcome shown to the user, or the actions available for recovery.

## Procedure

For each affected transition, identify the **trigger → visible response → available action → expected outcome**. Ground these in observable system behavior and supported actions. Include relevant loading, empty, pending, completed, failed, and unconfirmed outcomes. Keep the record in the existing brief or local note when it helps implementation or review.

## Mandatory rules

- Show what the system has confirmed. Distinguish an accepted or pending operation, a confirmed failure, and an outcome the system cannot yet verify.
- Keep recoverable input and selections where the operation and data handling allow. Tell the user what remains available and give them a next action the system supports.
- Offer retry only when it is safe in that operation's current state. If the result is unconfirmed, surface a supported way to check its status before a retry that could repeat the effect.

## Hypothetical example

If saving an edit fails before the server accepts it, keep the edited fields and offer retry when supported. If the server might have accepted it, show that the outcome is unconfirmed and let the user check the record when that option exists.

## Validation

During the [audit](../workflow/audit.md), reproduce the changed transitions and verify the response, available action, and resulting state. Use existing fixtures or a local simulation where appropriate. Label simulated results and report any outcome that remains unverified.
