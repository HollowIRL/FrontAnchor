# Instructions for agents maintaining FrontAnchor

These instructions govern maintenance of the FrontAnchor repository. For interface design work in a target project, start with [SKILL.md](SKILL.md).

Follow the host's instructions, the contributor's authorized request, and any applicable repository instructions. This file does not grant permissions to edit unrelated repositories, publish changes, or use external resources.

## Before editing

1. Read [ARCHITECTURE.md](ARCHITECTURE.md) for the repository map and module responsibilities. Inspect the actual files and current changes before relying on the map or the README.
2. Identify the requested behavior and the module that owns it. Read that module in full, including its exceptions and validation guidance.
3. Read [priority.md](references/workflow/priority.md) when a change affects instruction strength, conflicts, exceptions, user intent, or shared constraints. Read [research.md](references/workflow/research.md) when a change affects reference grounding or evidence.
4. Inspect affected cross-references and preserve unrelated changes. Do not assume planned modules exist or that a draft is already integrated into a working skill.
5. Determine whether the requested change is a personal customization or a proposed change to shared defaults. If that distinction materially changes the work and cannot be determined from the request, ask a focused question.

## Where to make changes

| Area | Available in this revision | Planned |
| --- | --- | --- |
| Universal rules and checks | [Rule selector](references/workflow/classification.md#select-rules-by-what-changes), [topic inventory](ARCHITECTURE.md#universal-rules), and [anti-pattern catalog](references/rules/anti-patterns.md). Section purpose belongs in [layout](references/rules/layout.md#section-purpose). Copied or exported text belongs in [copywriting](references/rules/copywriting.md#validation). | — |
| Task behavior | [States and recovery](references/rules/states.md) and [continuity between views](references/rules/flows.md) | — |
| Contextual guidance | [One-line catalog](references/workflow/classification.md#select-by-the-primary-task), ten [profile guides](ARCHITECTURE.md#design-profiles), and the [profile template](templates/profile.md) | — |
| Target project design conventions | [Guide reuse and updates](references/workflow/design-brief.md#project-design-guide) and the [DESIGN.md template](templates/DESIGN.md) | — |
| Decision procedures | [Research and its stop condition](references/workflow/research.md#when-to-stop), priority, classification, and consultation [workflows](ARCHITECTURE.md#workflow), [design comparison](references/workflow/comparison.md), [design brief](references/workflow/design-brief.md), and [interface audit](references/workflow/audit.md) for task outcomes, return paths, and the final checklist | — |
| User-invoked commands | [`/anchor-brainstorm`](commands/anchor-brainstorm.md) under `commands/` | — |
| Entry point and evaluation | [SKILL.md](SKILL.md) for task routing, [plugin manifest](.claude-plugin/plugin.json), [marketplace manifest](.claude-plugin/marketplace.json), and [evaluation cases](tests/README.md) | — |
| Project documentation and branding | [README.md](README.md) for public status, [ARCHITECTURE.md](ARCHITECTURE.md) for the full inventory and customization guidance, [AGENTS.md](AGENTS.md) for maintenance, and [supporting files](ARCHITECTURE.md#repository-map) | Project license (`LICENSE`) |
| Documentation CI | [Link check workflow](.github/workflows/docs-links.yml) and [checker](scripts/check_doc_links.py) | — |

Keep [SKILL.md](SKILL.md) consistent with [required routing](references/workflow/classification.md#required-routing). Require [anti-patterns.md](references/rules/anti-patterns.md) for every new interface or redesign and [audit.md](references/workflow/audit.md) for interface changes and reviews. Do not move maintenance instructions into `SKILL.md` or duplicate detailed design rules in the entry point. Add instructions at the narrowest appropriate location and link to the owning module where necessary. When a file is moved or renamed, update affected references.

## Keep the inventory current

For every patch, compare the tables and status claims in [README.md](README.md), [ARCHITECTURE.md](ARCHITECTURE.md), and [AGENTS.md](AGENTS.md) with the resulting repository. In the same patch, sync affected entries, paths, links, counts, and status claims when an item is added, moved, renamed, removed, or changes status. Update affected routing references in [SKILL.md](SKILL.md) and the profile catalog in [classification.md](references/workflow/classification.md).

Link available files and list planned paths as plain text or inline code. Base availability on the files present in that revision. Verify integration, installability, evaluation results, or release status before making those claims. A patch that leaves inventory and status accurate only needs the check.

## Preserve the design philosophy

- Do not introduce a fixed FrontAnchor aesthetic. Profiles and rules must remain sensitive to the project, user preferences, and functional context.
- Preserve the distinction between essential constraints, mandatory procedures, contextual defaults, warnings, and justified exceptions in `priority.md`.
- Do not weaken an instruction accidentally by changing its wording. When shortening a rule, preserve its trigger, force, exceptions, and any example needed to recognize a violation.
- Keep applicable workflow steps mandatory. Preserve the [research trigger and fallback](references/workflow/research.md) in the instructions and documentation. Describe external evidence only at the level actually observed.
- Preserve the distinction between [selecting sources and evaluating adaptations](references/workflow/research.md#select-and-adapt-references). Apply contextual review criteria to the proposed interface.
- Keep user intent and existing project identity within the authorized scope. Do not turn an inferred preference into an explicit requirement or broaden a local edit into a redesign.
- Preserve factual accuracy, required functionality, applicable accessibility requirements, privacy, security, and asset authorization. Changes to shared defaults must not silently bypass these constraints.
- Treat recurring AI-associated patterns as diagnostic signals where the existing modules do so. A card, gradient, icon, or decorative marker may be appropriate for a specific context. Do not turn a warning into an absolute ban without an explicit, justified change.

These principles describe the shared project. A contributor may deliberately revise a rule for a personal copy, including its aesthetic defaults. Implement authorized customizations without presenting them as shared FrontAnchor policy. Preserve essential constraints and report conflicts rather than silently claiming they have been satisfied.

## Editing or adding a module

Keep repository documentation and executable skill instructions in English. Retain examples in other languages when they illustrate behavior in those languages. Use [copywriting.md](references/rules/copywriting.md) for documentation style: direct language, specific claims, and no unrequested slogans.

Use this structure for new rule modules, adapting sections to their purpose:

```markdown
# Rule name

## Objective

## Applicability

[Identify the change or condition that triggers this rule.]

## Procedure

[State what the agent must do when the trigger applies.]

## Mandatory rules

[Use “must” or “do not” for binding instructions. State any exception and its conditions.]

## Contextual guidance

[Describe defaults and warning signs. Include a concrete example where useful.]

## Validation

[Describe the observable result to verify during the shared validation pass.]
```

Existing modules need not be reformatted merely to fit this template. Add examples when they clarify the distinction between a rule and a valid exception. Label hypothetical examples as such; do not present them as experimental results.

For workflow modules, specify the trigger, inputs, procedure, expected outputs, applicable exceptions, and validation. In profiles, keep guidance that changes a decision for that interface type. Keep shared interface checks in the [universal validation rule](references/rules/validation.md) or the relevant topic rule. Use profiles for checks specific to an affected domain. Follow the [profile authoring steps](ARCHITECTURE.md#add-a-profile-to-a-personal-copy) when adding a profile.

Keep each user-invoked command in its own Markdown file under `commands/`. Specify invocation and behavior in that file. Link it from [SKILL.md](SKILL.md) and document standalone use when supported.

When a rule changes, inspect its procedure, examples, exceptions, and validation guidance. Update all affected sections so the agent is not given conflicting instructions. Avoid rewriting unchanged sections or unrelated files for style alone.

## Personal customizations and shared changes

For local copies and forks, make the requested preference easy to locate, understand, and reverse. A change to icon preferences, writing tone, or spacing usually belongs in the corresponding rule module. Do not add a configuration system unless the request calls for one. FrontAnchor does not currently have a user override mechanism or automatic configuration loader.

For a proposed shared change, describe a reproducible problem, the intended behavior, and at least one context where the new rule should not apply, if relevant. Prefer evidence from actual generated interfaces or evaluations over a personal aesthetic preference. Do not claim that a change improves model performance without supporting results.

## Validation before finishing

- [ ] The requested files were changed and unrelated edits were preserved.
- [ ] Edited instructions retain their intended force, scope, and exceptions across modules and templates.
- [ ] Run `python3 scripts/check_doc_links.py` to verify local links, assets, and anchors. Identify planned files by path in plain text.
- [ ] The change does not silently bypass essential constraints or reference grounding.
- [ ] Inventory tables and status claims in all three documents, together with affected routing references, match the repository after this patch.
- [ ] Available, relevant tests were run. If there are no applicable tests, state that and perform a structural and editorial review instead.
- [ ] No experimental results, tool capabilities, or completed checks were invented.

## Report the change

Summarize the files edited, the intended behavioral change, and any consequences for other modules. Identify consequential decisions, limitations, and checks that were not performed. Distinguish editorial validation from tests of agent behavior. Do not commit, push, publish, or change licensing unless authorized.
