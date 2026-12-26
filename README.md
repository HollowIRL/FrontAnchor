![FrontAnchor animated banner](assets/logos/AnimatedBanner.gif)

FrontAnchor is an agent skill that makes AI coding agents ground frontend design decisions in the project, its users' tasks, and real reference interfaces instead of their default habits.

It is for developers who can describe what an application should do but not how it should look. **Status:** early-stage drafts. Installation passes plugin validation; comparative evaluations exist but have no recorded results yet. See [Status and limitations](#status-and-limitations).

## What it changes

Without specific direction, agents often return the same layouts, oversized headings, decorative gradients, nested cards, and generic marketing copy, whatever the application is for. FrontAnchor gives the agent a procedure instead of a house style:

- **Classify the task.** The agent identifies what users need to do on each page and loads guidance for that kind of interface, such as an operational queue, a product landing page, or documentation.
- **Research before deciding.** When a new interface or redesign leaves significant visual decisions open, the agent must inspect relevant real interfaces with the tools it has. It records what it actually observed, never presents memory as research, and closes the search once the requested decisions have evidence or a documented fallback.
- **Respect the project and its author.** Explicit user choices and the existing identity come first. When an interface depends on personal taste the user has not shared, the agent asks a few plain-language questions instead of guessing, and it treats "bolder" as a reason to rethink the concept rather than to add effects. Accessibility, factual accuracy, and asset permissions stay binding throughout.
- **Compare consequential alternatives.** When different approaches could materially change an open design decision, the agent compares the relevant view or interaction under the same conditions.
- **Check the result.** When tools permit, the agent inspects the rendered interface and checks affected flows through the outcome and any return to the previous view. It reviews recurring generic patterns and reports what it could not verify.

## Install and use

### Claude Code

Install the plugin from this repository's marketplace (Claude Code 2.1.275 or later):

```text
/plugin install frontanchor --marketplace HollowIRL/FrontAnchor
```

On earlier versions, add the marketplace first:

```text
/plugin marketplace add HollowIRL/FrontAnchor
/plugin install frontanchor@frontanchor
```

The skill then loads for interface work. Describe what you need, for example a booking page for a veterinary clinic or a fix to one button, and the agent applies the steps that fit the scope of the request.

### Other agents

Copy the repository and point the agent at [SKILL.md](SKILL.md). Keep `commands/`, `references/`, and `templates/` beside it so the relative links work.

### Reuse your project's design conventions

FrontAnchor consults the relevant parts of your project's `DESIGN.md` or equivalent before researching changes to visual identity or shared interface conventions. Use the [DESIGN.md template](templates/DESIGN.md) to record approved conventions for future tasks. The [design brief](references/workflow/design-brief.md) captures the decisions and evidence for the current task.

### Explore design alternatives

The brainstorm command compares five directions for a page, component, or flow, from 05 Radical to 01 Subtle. Each proposal states what would change, the evidence behind it, and its effort and trade-offs. Nothing is implemented until you pick a direction.

| Where | How to invoke |
| --- | --- |
| Claude Code with the plugin | `/frontanchor:anchor-brainstorm`, followed by any target or theme |
| Another agent with FrontAnchor loaded | `/anchor-brainstorm` in the request |
| Chat or API with another LLM | Attach [the command file](commands/anchor-brainstorm.md) as instructions, add project context, and ask it to run the command |

```text
/frontanchor:anchor-brainstorm
/frontanchor:anchor-brainstorm explore bolder ideas for the restaurant demo
/frontanchor:anchor-brainstorm keep the checkout direction subtle and preserve the brand colors
```

## How it works

[SKILL.md](SKILL.md) routes each request through the modules it needs, so a one-line fix does not load the same guidance as a new product.

```mermaid
flowchart TD
    A[Read priorities and classification] --> B[Inspect scope and load applicable guidance]
    B --> C{Research trigger applies?}
    C -->|Yes| D[Follow required research procedure]
    C -->|No| E[Use available direction and rules]
    D --> H[Compare applicable alternatives and record direction]
    E --> H
    H -->|Proposal only| J[Deliver design direction]
    H -->|Changes requested| F[Implement authorized changes]
    H -->|Review only| G[Audit the interface]
    F --> G
    G --> I[Report findings and limitations]
```

<details>
<summary>Modules</summary>

- **Workflows:** [decision priorities](references/workflow/priority.md), [classification](references/workflow/classification.md), [research](references/workflow/research.md), [consultation](references/workflow/consultation.md), [design comparison](references/workflow/comparison.md), [design brief](references/workflow/design-brief.md), and [interface audit](references/workflow/audit.md).
- **Profiles:** ten design guides selected by the user's task. The [classification catalog](references/workflow/classification.md#select-by-the-primary-task) gives one line per profile and links to its guide.
- **Rules:** sixteen topic modules, including [section purpose](references/rules/layout.md#section-purpose), [copied or exported text](references/rules/copywriting.md#validation), [state recovery](references/rules/states.md), and [continuity between views](references/rules/flows.md). The [rule selector](references/workflow/classification.md#select-rules-by-what-changes) matches topics to decisions and their effects. Every new interface or redesign uses the [anti-patterns catalog](references/rules/anti-patterns.md).

[ARCHITECTURE.md](ARCHITECTURE.md) has the full inventory, each module's responsibility, and how to customize a personal copy.

</details>

## Status and limitations

- All instructions are drafts in English. Generated interfaces follow the project's and user's language.
- The plugin manifest passes `claude plugin validate`. The [evaluation cases](tests/README.md) compare the same requests with and without FrontAnchor through `claude plugin eval .`, but no results have been recorded, so FrontAnchor's effect on design quality is unverified.
- Research depends on the agent's tools. Without web access, the agent must say it could not consult references and mark its visual choices as provisional.
- The project license (`LICENSE`) has not been chosen yet.

## Contributing

Feedback on individual rules, examples of generated interfaces, and cases where the instructions produce poor results is the most useful contribution at this stage. [AGENTS.md](AGENTS.md) describes how to edit modules without weakening their instructions. Pull requests run a [documentation link check](.github/workflows/docs-links.yml); run it locally with `python3 scripts/check_doc_links.py` (requires Git, Python 3, and Pandoc).
