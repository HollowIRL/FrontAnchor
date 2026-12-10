# Interface writing and content

## Objective

Produce text that belongs to the product and helps users understand, decide, or act. Avoid generic writing associated with AI-generated content without turning this rule into a mechanical list of prohibited words.

## Applicability

All visible or accessible text: headings, navigation, buttons, forms, cards, error messages, empty states, notifications, alternative text, and metadata. Preserve the project's language, register, and terminology.

## Procedure

1. Identify what the product does, who it serves, which task the page supports, and which facts are available.
2. Inspect existing terminology, brand materials, and relevant references. Use the same names for the same entities and actions.
3. Write the necessary information where it is useful. Prefer concrete verbs for actions and clear nouns for destinations.
4. Review each piece of text in its visual context: do not write explanatory paragraphs to compensate for poorly defined navigation, labels, or controls.

## Mandatory rules

- Do not invent features, numbers, testimonials, customers, ratings, certifications, awards, or guarantees. When essential information is missing, request it or use an explicitly marked placeholder in prototypes and inform the user. Never publish placeholders as real content.
- Do not attribute claims to vague sources such as “experts say” or “studies show.”
- Do not rewrite user-supplied text without authorization. If there is a problem, identify it and suggest an alternative.
- Action labels must describe what happens: “Save changes,” “Create account,” “Export CSV.” Do not promise an outcome the system cannot deliver.
- In error messages, explain the known problem and the next available action. Do not attribute unknown causes or expose sensitive data or unnecessary internal details.
- Write alternative text according to the purpose of the image; see `imagery.md`. Do not unnecessarily use identical text as both a caption and an accessible description.

## Patterns to avoid

Avoid inflating the significance of facts (“a milestone,” “a crucial role,” “an ever-evolving landscape”), empty promotion (“innovative solution,” “unique experience,” “revolutionary”), and repeated rhetorical formulas:

- “It's not just X, it's Y”; “X instead of Y” when used merely for rhetorical effect.
- “No X. No Y. Just Z.”; rhetorical questions followed by their own answers.
- Groups of three by reflex; participial phrases that add a generic interpretation (“..., ensuring greater efficiency”).
- “Serves as,” “stands out as,” and “features” when “is” or “has” is clearer.
- Repeated em dashes, decorative emojis in sections, indiscriminate bolding, and lists of bold terms when a paragraph would suffice.
- Title Case in Portuguese headings, unless explicitly required by the brand's conventions.

Words that warrant review, rather than an absolute ban:

- Portuguese: além disso (when used reflexively at the start of a sentence), crucial, fundamental, robusto, potencialize, impulsione, eleve, desbloqueie, transforme, jornada, ecossistema, mergulhe, descubra o poder de, no mundo atual.
- English: delve, crucial, pivotal, testament, tapestry, landscape, foster, enhance, underscore, showcase, boasts, seamless, elevate, unlock, empower.

A legitimate technical or brand term may be retained. The issue is a lack of substance, not an isolated occurrence of a word.

### Slogans and catchphrases

Do not automatically turn a project's purpose into a slogan.

Avoid phrases built around artificial contrasts, parallel structures, wordplay, or overly memorable statements when the context does not call for advertising language.

In technical documentation, prefer direct descriptions of the project's purpose.

A sentence does not need to be memorable to communicate an idea effectively.

Slogans are permitted when requested by the user or when they are part of the project's established communication identity.

## Examples

| Avoid | Prefer, if true |
| --- | --- |
| Take your management to the next level | Schedule appointments and send reminders to patients |
| Robust and innovative solution | Runs in the browser, without installation |
| Start your journey | Create account |
| Something went wrong! | Could not save. Try again. |
| Nothing here yet! | No tickets match these filters. |

## Adaptation and exceptions

Promotional interfaces may have an expressive voice when supported by an identity and facts. Operational interfaces favor concision and consistent terminology; technical interfaces preserve nomenclature and units. Legal content, quotations, and brand copy must not be altered without a request.

## Validation

- [ ] Is the text specific to the product and task, or could it appear in any competing product?
- [ ] Is every factual claim supported? Are missing details identified?
- [ ] Do buttons, errors, and empty states communicate the actual action or condition?
- [ ] Are language, names, and register consistent? Does the text fit without inappropriate truncation?
- [ ] Did the review remove clichés rather than merely replace them with synonyms?
- [ ] Were slogans and catchphrases used only when requested or consistent with the project's communication identity?

## Reference

- [Wikipedia — Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing), a reference from the original rule; use it as a resource for reviewing writing, not as an authorship detector.
