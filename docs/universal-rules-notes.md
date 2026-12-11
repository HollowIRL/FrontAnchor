# FrontAnchor — universal rules (initial draft notes)

These notes describe the original universal-rules release. See [ARCHITECTURE.md](../ARCHITECTURE.md) for the current module inventory.

A modular set of references for the future FrontAnchor skill. This release provides a conceptual foundation, not an installable skill: it does not contain a new `SKILL.md`, design profiles, plugins, or an orchestration engine. Copy `references/` into the skill directory once the repository structure is established. Relative paths between modules have been preserved within that structure.

## Philosophy

Visual decisions delegated by the user should be based on context, existing identity, and real, observable references rather than automatically repeating the model's aesthetic patterns. The skill does not establish a single style. Functionality, factual accuracy, asset authorization, and accessibility must be considered throughout the work.

## Index

| File | Responsibility | Origin |
| --- | --- | --- |
| [copywriting.md](../references/rules/copywriting.md) | Text, microcopy, factual accuracy, and natural writing | Original rule 1, expanded |
| [colors.md](../references/rules/colors.md) | Palettes, identity, and semantic roles | Original rule 2, expanded |
| [typography.md](../references/rules/typography.md) | Fonts, scales, and legibility | New module |
| [layout.md](../references/rules/layout.md) | Composition, hierarchy, and navigation | Derived from original rule 3 |
| [components.md](../references/rules/components.md) | Grouping, cards, controls, and states | Original rule 3, expanded |
| [spacing.md](../references/rules/spacing.md) | Rhythm, proximity, and density | Derived from original rule 3 |
| [imagery.md](../references/rules/imagery.md) | Authorization, use, and purpose of images | Original rule 5, expanded |
| [iconography.md](../references/rules/iconography.md) | Icons and functional symbols | New module based on original rules 3 and 5 |
| [motion.md](../references/rules/motion.md) | Feedback, transitions, and reduced motion | New module |
| [accessibility.md](../references/rules/accessibility.md) | Contrast, semantics, keyboard interaction, and inclusion | Original rule 2, expanded; WCAG 2.2 and APG |
| [responsive.md](../references/rules/responsive.md) | Adaptation of composition and devices | New module |
| [anti-patterns.md](../references/rules/anti-patterns.md) | Index of warning signs for generic decisions | Cross-cutting review of rules and discussion |
| [research.md](../references/workflow/research.md) | Trigger, research, evidence, and visual synthesis | Original rule 4, revised |

## Module contract

Each file declares its objective, applicability, procedure, mandatory rules, and validation criteria. Where applicable, it also explains patterns to avoid, examples, and exceptions. The checklists are local checks, not a substitute for the future global audit. The rule responsible for a dimension contains the specific criteria; `anti-patterns.md` refers to those modules instead of redefining them.

Interpret “mandatory rules” within the applicability of each module; examples and tendencies are not universal constraints. In conflicts, do not invent requirements: preserve scope, try to reconcile constraints, and communicate problems. The formal hierarchy will be developed later in `workflow/priority.md`.

## Editorial decisions in the initial draft

- Language: the initial draft was written in Portuguese, following the original `SKILL.md`, with English file names as discussed. The instructions have since been translated into English for distribution.
- Research: the original optional permission became a conditional obligation when significant visual direction is missing and tools are available. Research for observation is not equivalent to authorization to incorporate images.
- Cards: the absolute prohibition on nesting became a warning with an explicit functional exception. The goal remains to avoid gratuitous cardification.
- Colors: the user's choices are preserved, but an explicitly exclusive palette does not automatically receive additional neutrals. Contrast conflicts are reported and conformance is not claimed without verification.
- Writing: the original examples and vocabulary list were retained as contextual review signals, not a lexical blocklist.
- Images: the original restriction remains in force; new assets require a request or authorization, while visual research may consult references without incorporating them.
- Accessibility: selected WCAG 2.2 AA criteria and APG guidance were added. They do not constitute complete coverage of the standard.
- The research protocol was included in `workflow/` because it is the fourth original rule and the distinctive element of the proposal, even though the complete orchestration does not yet exist.

## Next steps (outside this release)

Formalize `SKILL.md` and the priority/classification workflow; develop commercial, operational, technical, institutional, and other profiles; establish the Design Brief, global audit, and checklist; define comparative tests and evaluation criteria; review language and final packaging. The initial language conversion has now been completed.

## Validation status

Editorial draft. The files were organized for review and integration; the effectiveness of the instructions still needs to be tested with LLMs and real interfaces. The original `design-web.zip` was not modified.
