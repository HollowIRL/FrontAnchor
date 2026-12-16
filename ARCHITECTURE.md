# FrontAnchor architecture

FrontAnchor is a collection of Markdown instructions for AI agents working on user interfaces. Its modules describe how to make design decisions, find references when visual direction is missing, and review the result. The agent that loads the skill performs the work using its available tools. FrontAnchor does not currently provide a separate search engine, browser, or design application.

This document explains the repository for people who want to understand, maintain, or customize it. The project is still in early development.

## Design principles

- The identity of an interface belongs to its project and its users. Existing visual conventions and explicit preferences should be preserved unless the task calls for changing them.
- Delegated visual decisions should be based on the purpose of the interface, its context, and relevant evidence. Missing business requirements or factual information must not be invented.
- A design choice should have a functional, communicative, or aesthetic purpose appropriate to the project. Cards, gradients, animations, and other familiar patterns are valid when they serve that purpose.
- References provide design principles and solutions. They do not grant permission to reproduce another product's identity, proprietary code, or assets.
- Accessibility, usability, and factual accuracy apply throughout the design process.
- Visual consistency should survive changes in developers, agents, and development sessions.

FrontAnchor does not prescribe a house style. Its rules are intended to evolve as recurring problems are identified and the results of using the skill are evaluated.

## Repository map

The tables in this document are the file-level inventory for the current revision. **Available draft** identifies readable instructions in the repository. **Planned** identifies a documented module or capability pending implementation.

| Available file | Responsibility |
| --- | --- |
| [README.md](README.md) | Public introduction and project status. |
| [ARCHITECTURE.md](ARCHITECTURE.md) | File inventory, module responsibilities, and customization guidance. |
| [AGENTS.md](AGENTS.md) | Repository maintenance instructions and per-patch checks. |
| [Universal rules notes](docs/universal-rules-notes.md) | Historical notes for the original rules. |
| [Profile template](templates/profile.md) | Starting point for authoring a profile in a personal copy. |
| [Static icon](assets/logos/StaticIcon.png) | Project branding. |
| [CircleIcon.png](assets/logos/CircleIcon.png) | Circular branding variant. |
| [TransparentIcon.png](assets/logos/TransparentIcon.png) | Icon with a transparent background. |
| [Animated banner](assets/logos/AnimatedBanner.gif) | Project branding. |
| [docs-links.yml](.github/workflows/docs-links.yml) | Run the documentation link check in GitHub Actions. |
| [plugin.json](.claude-plugin/plugin.json) | Claude Code plugin manifest: name, version, icon, and the evaluation directory. |
| [marketplace.json](.claude-plugin/marketplace.json) | Lists the plugin so Claude Code can install it from this repository. |
| [check_doc_links.py](scripts/check_doc_links.py) | Check local links and assets in Markdown and anchors in linked Markdown and HTML files. |

## Commands

`commands/` holds one Markdown instruction file per user-invoked command. Each file defines its trigger, inputs, procedure, and expected output. The files can be provided directly as instructions to another LLM or invoked through [SKILL.md](SKILL.md). Custom command registration depends on the host. As a Claude Code plugin, each file is registered as `/frontanchor:<file name>`.

| File | Responsibility | Status |
| --- | --- | --- |
| [anchor-brainstorm.md](commands/anchor-brainstorm.md) | Compare grounded design alternatives by intensity, with standalone guidance for sessions without the other FrontAnchor files. | Available draft |

## Universal rules

The files in `references/rules/` cover individual aspects of interface design. Each can be edited independently, although some decisions depend on other modules.

| Available draft | Responsibility |
| --- | --- |
| [copywriting.md](references/rules/copywriting.md) | Specific, natural, accurate interface text, including labels and error messages. |
| [colors.md](references/rules/colors.md) | Palettes, color roles, and consistency. |
| [typography.md](references/rules/typography.md) | Typeface selection, text scales, weights, and hierarchy. |
| [layout.md](references/rules/layout.md) | Composition, relationships between elements, and when to label a sequence. |
| [components.md](references/rules/components.md) | Component selection, grouping, equivalent styles, and accurate link destinations. |
| [spacing.md](references/rules/spacing.md) | Alignment, proximity, and information density. |
| [imagery.md](references/rules/imagery.md) | Purposeful and authorized visual assets. |
| [iconography.md](references/rules/iconography.md) | Recognizable icons, visual economy, and removal of redundant cues where appropriate. |
| [motion.md](references/rules/motion.md) | Animation, transitions, and feedback. |
| [expression.md](references/rules/expression.md) | Derive identity and expressive treatments from the project rather than visual intensity. |
| [accessibility.md](references/rules/accessibility.md) | Selected accessibility criteria for reading and operating interfaces. |
| [responsive.md](references/rules/responsive.md) | Adaptation to screen sizes and input methods. |
| [validation.md](references/rules/validation.md) | Select and combine interface checks, including public-page metadata when affected. |
| [anti-patterns.md](references/rules/anti-patterns.md) | Required reading for every new interface or redesign. Route concrete visual, interaction, and content issues to their rules. |

Rule modules organize their guidance by topic. [Motion](references/rules/motion.md) groups requirements around transitions and scroll-driven effects. [Validation](references/rules/validation.md) defines the shared verification pass, and [anti-patterns](references/rules/anti-patterns.md) is an index of review cues. Workflow modules structure their instructions around the decisions and actions they govern.

## Workflow

The [entry point](SKILL.md) directs the agent to the workflows, applicable rules, and selected profiles. Each module owns its detailed instructions and exceptions.

| File | Responsibility | Status |
| --- | --- | --- |
| [research.md](references/workflow/research.md) | Require reference research when the trigger applies and define the evidence fallback. | Available draft |
| [priority.md](references/workflow/priority.md) | Resolve conflicting instructions while preserving essential constraints and the authorized scope of work. | Available draft |
| [classification.md](references/workflow/classification.md) | Classify the primary task and require applicable routing and validation steps. | Available draft |
| [consultation.md](references/workflow/consultation.md) | Ask the user about personal preferences that could change the direction, and respect explicit delegation. | Available draft |
| [design-brief.md](references/workflow/design-brief.md) | Consolidate classification, evidence, decisions, and expected outcomes for implementation and review. | Available draft |
| [audit.md](references/workflow/audit.md) | Inspect the interface against expected outcomes, recheck fixes, and close the shared validation pass with the [final checklist](references/workflow/audit.md#final-checklist). | Available draft |
| [SKILL.md](SKILL.md) | Route each request from scope and priorities through profile and rule selection, research, the design brief, and verification as applicable. | Available draft |

The research module distinguishes internal knowledge from evidence obtained through documentation, screenshots, or direct interface inspection. The priority module explains how to use that evidence without overriding explicit user decisions, established identity, or essential constraints.

## Design profiles

| File | Primary task | Status |
| --- | --- | --- |
| [commercial.md](references/profiles/commercial.md) | Evaluate an offer or take a commercial next step. | Available draft |
| [operational.md](references/profiles/operational.md) | Manage recurring work, records, and queues. | Available draft |
| [technical.md](references/profiles/technical.md) | Inspect, configure, calculate, model, or diagnose with specialized tools. | Available draft |
| [institutional.md](references/profiles/institutional.md) | Find authoritative information or access an organization's services. | Available draft |
| [ecommerce.md](references/profiles/ecommerce.md) | Discover, compare, select, and purchase products or services. | Available draft |
| [editorial.md](references/profiles/editorial.md) | Read or discover authored content. | Available draft |
| [portfolio.md](references/profiles/portfolio.md) | Evaluate a person's or team's work. | Available draft |
| [documentation.md](references/profiles/documentation.md) | Learn a procedure, consult a reference, or troubleshoot. | Available draft |
| [entertainment.md](references/profiles/entertainment.md) | Play, watch, listen, or discover content for enjoyment. | Available draft |
| [community.md](references/profiles/community.md) | Participate in discussion, share work, or interact with members. | Available draft |

Profiles describe decisions specific to the primary task, such as retaining filters across record views in an operational tool. [Classification](references/workflow/classification.md) routes the task to relevant profiles and universal rules. [Priority](references/workflow/priority.md) governs constraints and conflicts, and [research](references/workflow/research.md) governs reference work. Keep shared instructions in those modules.

## How the modules fit together

Start with [SKILL.md](SKILL.md) and keep the relative paths between `commands/` and `references/` intact. The [classification catalog](references/workflow/classification.md#select-by-the-primary-task) governs profile selection, including local additions. The entry point illustrates how tasks within one product can use different profiles.

1. Read [priority](references/workflow/priority.md) and [classification](references/workflow/classification.md). Apply the priorities and [required routing](references/workflow/classification.md#required-routing) throughout.
2. Inspect the request and project. Classify each affected area and load the applicable profiles and rules. For every new interface or redesign, load [anti-patterns](references/rules/anti-patterns.md) before choosing the direction.
3. Evaluate the research trigger. Complete required research for the affected decisions or follow its evidence fallback.
4. Prepare or update the [design brief](references/workflow/design-brief.md) for new interfaces, substantial redesigns, and changes to shared conventions. Keep local notes short.
5. For a proposal alone, deliver the direction. Implement authorized changes or proceed directly to the audit for a review.
6. Run the [interface audit](references/workflow/audit.md) using the [shared criteria](references/rules/validation.md). Correct and recheck issues within scope or provide recommendations for review-only requests. Report material findings and verification limits.

Scale the work to the requested scope. A small correction uses the established direction and the applicable steps for that area.

The [brainstorm command](commands/anchor-brainstorm.md) uses the same scope, classification, and research steps. It returns alternatives for the user to compare. A selected, authorized direction continues through the design brief or local note, implementation, and audit.

## Customizing FrontAnchor

The simplest way to personalize the project is to edit the module that owns the behavior you want to change. English is the canonical language of the repository's instructions. This does not determine the language of generated interfaces.

| Desired change | Start here |
| --- | --- |
| Adjust the tone of generated interface text | `references/rules/copywriting.md` |
| Change the treatment of decorative icons | `references/rules/iconography.md` |
| Refine spacing or information density | `references/rules/spacing.md` |
| Change when and how inspiration is researched | `references/workflow/research.md` |
| Change how competing aesthetic preferences are resolved | `references/workflow/priority.md` |
| Change when the agent asks about personal preferences | `references/workflow/consultation.md` |
| Add a profile for a distinct user task | [Profile template](templates/profile.md) |

For example, a developer who prefers a consistent icon next to navigation labels can clarify this preference in a local copy of `iconography.md`. The change can retain the requirements for recognizable controls, accessible names, and non-redundant state information. There is no need to rewrite the color or typography modules.

When editing a rule, identify whether the change is a requirement, a contextual default, or an exception. Update its validation guidance and any affected cross-references. Keep shared requirements in their owning module rather than duplicating them throughout the repository.

Personal preferences are suitable for local copies or forks. Changes proposed for the shared project should explain the problem they address and why they work beyond one developer's preferred aesthetic. A new universal rule should not turn an individual taste into a restriction on all interfaces.

### Add a profile to a personal copy

1. Identify the primary user task and the design decisions that need guidance beyond the existing profiles.
2. Copy [the template](templates/profile.md) into `references/profiles/` under a unique, lowercase filename. Separate contextual defaults from binding requirements. Include only checks triggered by a domain-specific change.
3. Add a row in the [classification catalog](references/workflow/classification.md) linking to the new file and stating when to select it. Routing currently uses this catalog. Update the inventories in [README.md](README.md), [ARCHITECTURE.md](ARCHITECTURE.md), and [AGENTS.md](AGENTS.md) in the same patch.
4. Walk through a task that fits the profile and one that fits a neighboring profile. For a mixed interface, identify the area to which the new guidance applies.

## Evaluation and current limitations

| Path | Responsibility | Status |
| --- | --- | --- |
| [tests/](tests/README.md) | Comparative evaluation cases for `claude plugin eval`, run with and without the plugin. | Available draft, no recorded results |
| `LICENSE` | Record the project's licensing terms once selected. | Pending decision |

Comparative tests evaluate interfaces generated with and without FrontAnchor, under comparable prompts, models, and tool access. They will help identify whether a change improves the result or merely introduces another recurring style.

The repository is a working specification. The plugin manifest passes `claude plugin validate`. Comparative effectiveness is pending recorded evaluation results.

The project-wide contribution policy remains a maintainer decision.
