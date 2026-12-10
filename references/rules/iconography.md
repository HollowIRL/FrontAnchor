# Iconography

## Objective

Use icons to facilitate recognition, navigation, and interaction without turning the interface into a collection of decorative symbols.

## Applicability

Navigation icons, actions, states, indicators, compact controls, feature symbols, and existing logos.

## Procedure

1. Identify the function and meaning that must be communicated. Check whether text already fulfills the need.
2. Look for the existing icon library or visual language. Reuse equivalent symbols.
3. If necessary, choose conventional symbols appropriate for the audience. Add a label when the meaning is ambiguous.
4. Inspect icon usage across the entire page, including repeated components and adjacent status indicators. Apply the removal test below.
5. Validate legibility, contrast, target size, and accessible name in the context of use.

## Mandatory rules

- Use icons with an identifiable function: providing orientation, representing an action, indicating a state, or facilitating recurring recognition.
- Reuse the same convention for the same action and avoid using the same symbol for conflicting meanings in the same context.
- Maintain consistency in stroke, fill, proportions, and alignment. Do not mix icon families for convenience unless a specific need has been identified.
- An icon-only control must have an accessible name and, if its meaning is not evident to the audience, a visible label or appropriate explanation. A tooltip does not replace an accessible name.
- Decorative icons next to labels must not be announced as redundant content. Icons representing errors, selection, or other states need an alternative that is understandable without color.
- Do not replace clear text with ambiguous symbols merely to save space. Icons for destructive or infrequent actions require particular care.
- Do not use emojis as automatic substitutes for an icon family. Do not use third-party logos or assets without appropriate authorization.

## Icon economy and visual redundancy

- Do not add an icon simply because a heading, label, button, card, or badge has room for one. A text-only component is a valid default when its meaning is already clear.
- Prefer a single visual cue for a single purpose. Avoid stacking a checkmark, status dot, badge, colored glow, and illustration to communicate the same state. Preserve explicit text or another accessible equivalent so that the state does not depend on color alone.
- Evaluate icon frequency at page level, not just component level. An individually reasonable icon can become distracting when repeated across every row, card, or label. Reserve visual emphasis for information and actions that benefit from it.
- Do not automatically precede headings or uppercase section labels with a small symbol, accent-colored square, glowing dot, or other decorative marker. Do not introduce such labels merely to accommodate a marker. If a marker represents a genuine live state, navigation cue, or established brand motif, retain it when useful.
- Avoid combining multiple action cues (for example, an ellipsis, a text label, and a directional arrow) when they imply the same interaction. Keep distinct controls when they perform distinct actions.
- Do not remove useful conventional symbols, familiar toolbar controls, navigation landmarks, or accessible state cues solely to reduce icon count. Do not impose an arbitrary maximum number of icons or a particular icon style.

### Removal test

Temporarily omit the icon when reviewing a component. If its removal does not meaningfully reduce recognition, orientation, discoverability, state comprehension, interaction efficiency, or an intentional visual identity, leave it out in new or redesigned work. In a local modification, preserve established patterns outside the requested scope and report broader issues separately.

### Examples

| Context | Prefer when appropriate |
| --- | --- |
| Search field with a search icon | Retain the familiar cue when it helps users recognize the field. |
| Clearly labeled “Connect” button with a key icon | Use the label alone unless the icon improves recognition in context. |
| “Online” with a checkmark, dot, and glowing device illustration | Consolidate redundant cues; retain an understandable state label and any necessary accessible indicator. |
| Section heading with a glowing accent dot | Omit the dot unless it communicates a state or supports an established visual identity. |
| Favorite toggle represented by a star | Retain the functional icon, accessible name, and selected state. |

## Patterns to avoid

Icons in colored squares above every heading; icons that repeat information without aiding recognition; arbitrary symbols used to fill cards; mixed styles; reliance on hover to discover essential controls.

## Adaptation and exceptions

In technical toolbars, compact icons may be appropriate for users familiar with specific conventions. On institutional sites, visible labels may be more useful. Decorative illustrations do not become functional icons simply because they are small: consult `imagery.md`.

## Validation

- [ ] Does each icon help users understand or use the interface?
- [ ] Would removing any repeated or decorative icon preserve comprehension and usability? If so, was it omitted where appropriate?
- [ ] Are redundant state indicators and decorative heading markers reviewed across the entire page?
- [ ] Are symbols consistent and sufficiently recognizable?
- [ ] Do controls without text have accessible names and usable targets?
- [ ] Are states still understandable without relying on color or an isolated symbol?
