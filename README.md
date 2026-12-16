![FrontAnchor animated banner](assets/logos/AnimatedBanner.gif)


FrontAnchor is an agent skill in development for reference-driven frontend design. It is intended for developers who can describe what an application should do but may not have the design vocabulary or experience to specify how it should look.

FrontAnchor requires the agent to follow the applicable design procedures. When the research trigger applies, the agent must inspect relevant real-world interfaces with available, authorized tools before making the affected design decisions. The research protocol defines the fallback when evidence is unavailable.

**FrontAnchor is in early development.** The [entry point](SKILL.md) and its reference modules are available as drafts. Installation remains unverified. Comparative evaluations are planned.

## Why FrontAnchor exists

A developer can describe an application in considerable technical detail and still leave most of its visual decisions unspecified. An agent may respond with familiar layouts, oversized headings, decorative gradients, nested cards, or generic marketing copy, regardless of what the application is meant to accomplish.

These choices can make unrelated products look alike. They can also affect a user's confidence in an application, even when its underlying code and functionality are sound.

Providing an interface as a reference gives the agent a more concrete starting point. FrontAnchor explores whether agents can obtain some of that same guidance independently when users do not have a reference in mind.

The agent uses its internal knowledge to interpret references, adapt them to the project, and implement the result.

## Design principles

- The identity of an interface belongs to its project and its users. Existing visual conventions and explicit preferences should be preserved unless the task calls for changing them.
- Delegated visual decisions should be based on the purpose of the interface, its context, and relevant evidence. Missing business requirements or factual information must not be invented.
- A design choice should have a functional, communicative, or aesthetic purpose appropriate to the project. Cards, gradients, animations, and other familiar patterns are valid when they serve that purpose.
- References provide design principles and solutions. They do not grant permission to reproduce another product's identity, proprietary code, or assets.
- Accessibility, usability, and factual accuracy apply throughout the design process.
- Visual consistency should survive changes in developers, agents, and development sessions.

FrontAnchor does not prescribe a house style. Its rules are intended to evolve as recurring problems are identified and the results of using the skill are evaluated.

## Reference grounding

The [research protocol](references/workflow/research.md) covers when to consult references, what different kinds of evidence can support, and how to record and apply observations. A hospital ticket system, for example, can draw on healthcare communication conventions and the filtering and assignment patterns of issue trackers.

## Universal rules

Each rule has a Markdown file with guidance and checks for its topic. Modules document applicable exceptions and warning signs alongside the rules.

| Available draft | Purpose |
| --- | --- |
| [Copywriting](references/rules/copywriting.md) | Write specific, natural, factually grounded interface text and meaningful action labels. |
| [Colors](references/rules/colors.md) | Establish palettes and semantic color roles that respect the project's identity. |
| [Typography](references/rules/typography.md) | Choose appropriate typefaces, scales, weights, and reading hierarchy. |
| [Layout](references/rules/layout.md) | Organize content, navigation, and actions by their relationships and importance. Use sequence markers when they help users. |
| [Components](references/rules/components.md) | Choose controls and containers by function. Verify link destinations and keep equivalent components consistent. |
| [Spacing](references/rules/spacing.md) | Control proximity, alignment, visual rhythm, and information density. |
| [Imagery](references/rules/imagery.md) | Use purposeful, authorized visual assets and distinguish research from incorporation. |
| [Iconography](references/rules/iconography.md) | Use recognizable, consistent icons where they support understanding or interaction. |
| [Motion](references/rules/motion.md) | Use movement for feedback, orientation, or justified expression. |
| [Accessibility](references/rules/accessibility.md) | Address contrast, semantics, keyboard interaction, focus, and other selected accessibility criteria. |
| [Responsive design](references/rules/responsive.md) | Preserve content and functionality across screen sizes and interaction methods. |
| [Validation](references/rules/validation.md) | Verify the affected interface and relevant public-page metadata using shared checks and profile cases. |
| [Anti-patterns](references/rules/anti-patterns.md) | Required for every new interface or redesign. Recognize concrete visual, interaction, and content issues in context. |

For new interfaces and redesigns, the agent loads the anti-patterns catalog before choosing a direction and uses its examples during validation. Each warning sign calls for a contextual judgment.

## Design profiles

| Status | Profiles and authoring |
| --- | --- |
| Available drafts | [Commercial](references/profiles/commercial.md), [operational](references/profiles/operational.md), [technical](references/profiles/technical.md), [institutional](references/profiles/institutional.md), [e-commerce](references/profiles/ecommerce.md), [editorial](references/profiles/editorial.md), [portfolio](references/profiles/portfolio.md), [documentation](references/profiles/documentation.md), [entertainment](references/profiles/entertainment.md), and [community](references/profiles/community.md) |
| Available template | [Profile template](templates/profile.md) and [instructions for personal copies](ARCHITECTURE.md#add-a-profile-to-a-personal-copy) |

The [classification guide](references/workflow/classification.md) explains how to select profiles, including for mixed interfaces.

## Agent workflow

| Status | Workflow and evaluation |
| --- | --- |
| Available entry point | [SKILL.md](SKILL.md) (draft) |
| Available command | [`/anchor-brainstorm`](commands/anchor-brainstorm.md) (draft) |
| Available workflows | [Research](references/workflow/research.md), [decision priorities](references/workflow/priority.md), [classification](references/workflow/classification.md), [design brief](references/workflow/design-brief.md), and [interface audit with final checklist](references/workflow/audit.md) (drafts) |
| Available CI | [Documentation link check](.github/workflows/docs-links.yml) |
| Available evaluations | [Comparative eval cases](tests/README.md) for `claude plugin eval` (no recorded results) |
| Available plugin manifest | [plugin.json](.claude-plugin/plugin.json) for installing FrontAnchor as a Claude Code plugin |
| Pending decision | Project license (`LICENSE`) |

Start with [SKILL.md](SKILL.md) and keep `commands/` and `references/` beside it. The agent follows the applicable procedures even when the request specifies only what the interface must do. It selects profiles by user task and reads the rules that affect the work.

```mermaid
flowchart TD
    A[Read priorities and classification] --> B[Inspect scope and load applicable guidance]
    B --> C{Research trigger applies?}
    C -->|Yes| D[Follow required research procedure]
    C -->|No| E[Use available direction and rules]
    D --> H[Record direction at the required scope]
    E --> H
    H -->|Proposal only| J[Deliver design direction]
    H -->|Changes requested| F[Implement authorized changes]
    H -->|Review only| G[Audit the interface]
    F --> G
    G --> I[Report findings and limitations]
```

Follow the applicable steps for every task that uses FrontAnchor. A local CSS or component correction uses the existing direction and affected rules. The [research protocol](references/workflow/research.md) determines when unresolved decisions require more.

### Explore design alternatives

Type `/anchor-brainstorm` to compare five directions, from Radical to Subtle. Add a target, theme, intensity, or count in plain language to narrow the comparison. [Command instructions](commands/anchor-brainstorm.md)

| Where you use it | How to invoke it |
| --- | --- |
| Claude Code with the FrontAnchor plugin | Type `/frontanchor:anchor-brainstorm`, followed by any target or theme. |
| Other agent with FrontAnchor loaded | Type `/anchor-brainstorm` in the request. |
| Chat or API with another LLM | Attach or paste the command Markdown as instructions, supply relevant project context, and include `/anchor-brainstorm` in the request. If the interface intercepts slash commands, ask it to run the command described in the document. |
| Host with custom command registration | Register the Markdown or its contents using the host's command mechanism. Use that host's invocation format. |

```text
/anchor-brainstorm
/anchor-brainstorm explore bolder ideas for the restaurant demo
/anchor-brainstorm keep the checkout direction subtle and preserve the brand colors
```

Each proposal explains what would change, why it fits, and what the change would cost in effort or trade-offs. Select a direction and ask FrontAnchor to apply it when ready.

### Decision priorities

[Decision priorities](references/workflow/priority.md) explains how user intent, existing identity, profiles, and references guide decisions within accessibility, factual accuracy, asset authorization, and functional constraints.

### Design brief and interface audit

The [design brief](references/workflow/design-brief.md) connects significant choices to their evidence and expected outcomes. It stays in working context by default. An authorized project copy can guide future sessions. A short note suffices for a local correction within established conventions.

The [interface audit](references/workflow/audit.md) combines applicable checks across profiles in one pass. The agent must render and inspect the interface and exercise affected interactions when authorized tools permit. It corrects and rechecks issues within scope or recommends changes for review-only requests. The final checklist closes the audit with a summary of findings and any checks the agent could not perform.

## Repository organization

See [ARCHITECTURE.md](ARCHITECTURE.md) for the full inventory, including planned paths and supporting files. The repository also contains [maintenance instructions](AGENTS.md), the [original rules notes](docs/universal-rules-notes.md), and [brand assets](assets/logos/).

Separating the instructions allows agents to load relevant modules without reading every rule and profile for every task. It also makes individual rules easier to revise and evaluate.

The drafts are in English. The interface language follows the project and user request.

## Evaluation and development

The documentation workflow checks local links, linked assets, and Markdown and HTML anchors on pull requests and pushes to `main`. With Git, Python 3, and Pandoc available, run the same check with `python3 scripts/check_doc_links.py`.

The intended test process compares interfaces generated from the same requests, using the same model and comparable tool access, with and without FrontAnchor. It should include underspecified prompts, explicit visual references, different interface profiles, and changes to existing projects.

Evaluations should consider visual coherence, fit to the task, usability, preservation of user preferences, accessibility, and the quality of the agent's reference research. Repeated generations and reviews without identifying which version produced them can help distinguish consistent improvements from individual preferences.

The [evaluation cases](tests/README.md) run these comparisons with `claude plugin eval .`. No results have been recorded yet, so comparative effectiveness remains unverified.

Feedback on individual rules, examples of generated interfaces, and cases where the instructions produce poor results are useful contributions at this stage.

---

Fun fact: this entire README was written by an AI following FrontAnchor's own [copywriting rules](references/rules/copywriting.md).
