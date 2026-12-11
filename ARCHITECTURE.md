# FrontAnchor architecture

FrontAnchor is a collection of Markdown instructions for AI agents working on user interfaces. Its modules describe how to make design decisions, find references when visual direction is missing, and review the result. The agent that loads the skill performs the work using its available tools. FrontAnchor does not currently provide a separate search engine, browser, or design application.

This document explains the repository for people who want to understand, maintain, or customize it. The project is still in early development.

## Repository map

```text
FrontAnchor/
├── README.md
├── ARCHITECTURE.md
├── AGENTS.md
├── SKILL.md                     # Planned
├── docs/
│   └── universal-rules-notes.md
├── references/
│   ├── rules/                   # 12 rule modules
│   ├── profiles/                # Six draft profiles
│   └── workflow/
│       ├── research.md
│       ├── priority.md
│       ├── classification.md
│       ├── design-brief.md      # Planned
│       ├── audit.md             # Planned
│       └── checklist.md         # Planned
└── tests/                       # Planned
```

The README introduces the project. This document explains its structure. [AGENTS.md](AGENTS.md) provides maintenance instructions for agents editing the repository. The future `SKILL.md` will be the entry point for agents using FrontAnchor to develop interfaces.

## Universal rules

The files in `references/rules/` cover individual aspects of interface design. Each can be edited independently, although some decisions depend on other modules.

| File | Responsibility |
| --- | --- |
| [copywriting.md](references/rules/copywriting.md) | Specific, natural, accurate interface text, including labels and error messages. |
| [colors.md](references/rules/colors.md) | Palettes, color roles, and consistency. |
| [typography.md](references/rules/typography.md) | Typeface selection, text scales, weights, and hierarchy. |
| [layout.md](references/rules/layout.md) | Composition and relationships between elements. |
| [components.md](references/rules/components.md) | Selection and grouping of controls, cards, tables, and other components. |
| [spacing.md](references/rules/spacing.md) | Alignment, proximity, and information density. |
| [imagery.md](references/rules/imagery.md) | Purposeful and authorized visual assets. |
| [iconography.md](references/rules/iconography.md) | Recognizable icons, visual economy, and removal of redundant cues where appropriate. |
| [motion.md](references/rules/motion.md) | Animation, transitions, and feedback. |
| [accessibility.md](references/rules/accessibility.md) | Selected accessibility criteria for reading and operating interfaces. |
| [responsive.md](references/rules/responsive.md) | Adaptation to screen sizes and input methods. |
| [anti-patterns.md](references/rules/anti-patterns.md) | Review of recurring generic design choices and their suitability in context. |

Most modules include an objective, applicability, procedure, mandatory rules, examples or warning signs, exceptions, and a validation checklist. The anti-patterns module follows a related review-oriented structure. These sections help distinguish a requirement from a preference or a pattern that warrants inspection.

## Workflow

Workflow modules determine when and how design decisions are made.

| File | Responsibility | Status |
| --- | --- | --- |
| [research.md](references/workflow/research.md) | Find and inspect relevant interfaces when significant visual direction is missing. Record actual observations and their limitations. | Draft available |
| [priority.md](references/workflow/priority.md) | Resolve conflicting instructions while preserving essential constraints and the authorized scope of work. | Draft available |
| [classification.md](references/workflow/classification.md) | Classify the primary task and select applicable profiles and rules. | Draft available |
| `design-brief.md` | Consolidate significant design decisions and references for continuity across development sessions. | Planned |
| `audit.md` | Guide inspection of implemented interfaces, including rendering when tools permit. | Planned |
| `checklist.md` | Coordinate final validation across the relevant modules. | Planned |

The research module distinguishes internal knowledge from evidence obtained through documentation, screenshots, or direct interface inspection. The priority module explains how to use that evidence without overriding explicit user decisions, established identity, or essential constraints.

## Design profiles

Draft profiles cover commercial, operational, technical, institutional, portfolio, and documentation interfaces. E-commerce, editorial, entertainment, and community profiles are planned.

Profiles describe decisions specific to the primary task, such as retaining filters across record views in an operational tool. [Classification](references/workflow/classification.md) routes the task to relevant profiles and universal rules. [Priority](references/workflow/priority.md) governs constraints and conflicts, and [research](references/workflow/research.md) governs reference work. Keep shared instructions in those modules.

## How the modules fit together

The following is the intended workflow once the orchestration modules and `SKILL.md` are completed:

1. Inspect the request and any existing interface. Identify the scope, requirements, and visual direction.
2. Classify the affected interface and identify the applicable rules and profiles.
3. Apply the priority module and evaluate whether research is needed. Inspect relevant references when significant visual direction is missing and research tools are available.
4. Establish or preserve the design direction. Record significant choices in a design brief when appropriate.
5. Implement the interface using the applicable instructions.
6. Inspect the result, perform relevant checks, correct problems, and report what could not be verified.

A small correction should use a narrower version of this workflow. It should not initiate a full redesign or external research merely because it changes frontend code.

## Customizing FrontAnchor

The simplest way to personalize the project is to edit the module that owns the behavior you want to change. English is the canonical language of the repository's instructions. This does not determine the language of generated interfaces.

| Desired change | Start here |
| --- | --- |
| Adjust the tone of generated interface text | `references/rules/copywriting.md` |
| Change the treatment of decorative icons | `references/rules/iconography.md` |
| Refine spacing or information density | `references/rules/spacing.md` |
| Change when and how inspiration is researched | `references/workflow/research.md` |
| Change how competing aesthetic preferences are resolved | `references/workflow/priority.md` |

For example, a developer who prefers a consistent icon next to navigation labels can clarify this preference in a local copy of `iconography.md`. The change can retain the requirements for recognizable controls, accessible names, and non-redundant state information. There is no need to rewrite the color or typography modules.

When editing a rule, identify whether the change is a requirement, a contextual default, or an exception. Update its validation checklist and any affected cross-references. Keep shared requirements in their owning module rather than duplicating them throughout the repository.

Personal preferences are suitable for local copies or forks. Changes proposed for the shared project should explain the problem they address and why they work beyond one developer's preferred aesthetic. A new universal rule should not turn an individual taste into a restriction on all interfaces.

## Evaluation and current limitations

Comparative tests are planned to evaluate interfaces generated with and without FrontAnchor, under comparable prompts, models, and tool access. They will help identify whether a change improves the result or merely introduces another recurring style.

The universal rules, workflows for research, priority and classification, and six profiles have initial drafts. Orchestration, the global audit, and the test suite remain planned. The repository is a working specification; it is not yet a validated, installable skill.

No project-wide contribution policy or license is specified by this document. Those should be established separately by the maintainers before representing the repository as open source.
