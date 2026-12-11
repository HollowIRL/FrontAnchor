<img width="1200" height="400" alt="AnimatedBanner" src="https://github.com/user-attachments/assets/e2ca3fc9-74da-4862-9358-da2423049306" />


FrontAnchor is an agent skill in development for reference-driven frontend design. It is intended for developers who can describe what an application should do but may not have the design vocabulary or experience to specify how it should look.

When a project lacks visual direction, FrontAnchor instructs the AI agent to study relevant, real-world interfaces before making significant design decisions. It provides a modular set of design rules, a research protocol, and a proposed workflow for adapting those rules to different kinds of products.

**Project status:** Early development. This repository contains draft instructions. The installable skill and comparative evaluations are planned.

## Why FrontAnchor exists

A developer can describe an application in considerable technical detail and still leave most of its visual decisions unspecified. An agent may respond with familiar layouts, oversized headings, decorative gradients, nested cards, or generic marketing copy, regardless of what the application is meant to accomplish.

These choices can make unrelated products look alike. They can also affect a user's confidence in an application, even when its underlying code and functionality are sound.

Providing an interface as a reference gives the agent a more concrete starting point. FrontAnchor explores whether agents can obtain some of that same guidance independently when users do not have a reference in mind.

The project's central idea is simple: when visual direction is missing, an agent should consult observable design references if it has the tools to do so. Its internal knowledge remains useful for interpreting those references, adapting them to the project, and implementing the result.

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

Each rule is maintained in a separate Markdown file. A module describes when it applies, what the agent should do, which patterns require scrutiny, and how to validate the result. Relevant exceptions are documented alongside the rules.

| Available draft | Purpose |
| --- | --- |
| [Copywriting](references/rules/copywriting.md) | Write specific, natural, factually grounded interface text and meaningful action labels. |
| [Colors](references/rules/colors.md) | Establish palettes and semantic color roles that respect the project's identity. |
| [Typography](references/rules/typography.md) | Choose appropriate typefaces, scales, weights, and reading hierarchy. |
| [Layout](references/rules/layout.md) | Organize content, navigation, and actions according to their relationships and importance. |
| [Components](references/rules/components.md) | Choose controls and containers according to their function and maintain consistent interaction patterns. |
| [Spacing](references/rules/spacing.md) | Control proximity, alignment, visual rhythm, and information density. |
| [Imagery](references/rules/imagery.md) | Use purposeful, authorized visual assets and distinguish research from incorporation. |
| [Iconography](references/rules/iconography.md) | Use recognizable, consistent icons where they support understanding or interaction. |
| [Motion](references/rules/motion.md) | Use movement for feedback, orientation, or justified expression. |
| [Accessibility](references/rules/accessibility.md) | Address contrast, semantics, keyboard interaction, focus, and other selected accessibility criteria. |
| [Responsive design](references/rules/responsive.md) | Preserve content and functionality across screen sizes and interaction methods. |
| [Anti-patterns](references/rules/anti-patterns.md) | Review recurring visual clichés and decisions that lack a purpose in the current project. |

The anti-patterns module is a review aid. It does not ban a particular aesthetic or attempt to detect whether a human or an AI created a design.

## Design profiles

| Status | Profiles and authoring |
| --- | --- |
| Available drafts | [Commercial](references/profiles/commercial.md), [operational](references/profiles/operational.md), [technical](references/profiles/technical.md), [institutional](references/profiles/institutional.md), [e-commerce](references/profiles/ecommerce.md), [editorial](references/profiles/editorial.md), [portfolio](references/profiles/portfolio.md), [documentation](references/profiles/documentation.md), [entertainment](references/profiles/entertainment.md), and [community](references/profiles/community.md) |
| Available template | [Profile template](templates/profile.md) and [instructions for personal copies](ARCHITECTURE.md#add-a-profile-to-a-personal-copy) |

The [classification guide](references/workflow/classification.md) explains how to select profiles, including for mixed interfaces.

## Agent workflow

| Status | Workflow and evaluation |
| --- | --- |
| Available drafts | [Research](references/workflow/research.md), [decision priorities](references/workflow/priority.md), and [classification](references/workflow/classification.md) |
| Planned | Skill entry point and orchestration (`SKILL.md`), design brief (`design-brief.md`), visual audit (`audit.md`), final checklist (`checklist.md`), and comparative evaluations (`tests/`) |

The planned entry point will coordinate the modules according to the scope of the request.

```mermaid
flowchart TD
    A[Interpret request and inspect project] --> B[Classify interface and scope]
    B --> G[Load applicable rules and profiles]
    G --> C{Sufficient visual direction?}
    C -->|Yes| D[Analyze supplied references and existing patterns]
    C -->|No| E[Research relevant interfaces if tools permit]
    D --> F[Establish or preserve visual direction]
    E --> F
    F --> H[Implement interface]
    H --> I[Render and audit when possible]
    I --> J{Issues found?}
    J -->|Yes| H
    J -->|No| K[Deliver and report limitations]
```

A new interface or substantial redesign will ordinarily require the full workflow. A local CSS correction or a small component change should load only the relevant rules and preserve the existing direction. Research is not required merely because a task involves frontend code.

### Decision priorities

[Decision priorities](references/workflow/priority.md) explains how user intent, existing identity, profiles, and references guide decisions within accessibility, factual accuracy, asset authorization, and functional constraints.

### Design brief and visual audit

For larger tasks, the proposed design brief will record the selected profile, references, design decisions, and unresolved questions. With the user's authorization, it can be retained in the project so future agents can extend an interface without starting its visual identity over again.

The final audit will require the agent to render and inspect its work when suitable tools are available, check applicable rules, and correct issues. Static code review remains useful, but cannot establish that a rendered interface has been visually inspected. The agent must report which checks it could not perform.

## Repository organization

See [ARCHITECTURE.md](ARCHITECTURE.md) for the full inventory, including planned paths and supporting files. The repository also contains [maintenance instructions](AGENTS.md), the [original rules notes](docs/universal-rules-notes.md), and [brand assets](assets/logos/).

Separating the instructions allows agents to load relevant modules without reading every rule and profile for every task. It also makes individual rules easier to revise and evaluate.

The drafts are in English. The interface language follows the project and user request.

## Evaluation and development

The intended test process compares interfaces generated from the same requests, using the same model and comparable tool access, with and without FrontAnchor. It should include underspecified prompts, explicit visual references, different interface profiles, and changes to existing projects.

Evaluations should consider visual coherence, fit to the task, usability, preservation of user preferences, accessibility, and the quality of the agent's reference research. Repeated generations and reviews without identifying which version produced them can help distinguish consistent improvements from individual preferences.

The effectiveness of FrontAnchor has not yet been established through these tests. Until the orchestration and evaluations are complete, the repository is a working specification rather than an installable, validated skill.

Feedback on individual rules, examples of generated interfaces, and cases where the instructions produce poor results are useful contributions at this stage.

---

Fun fact: this entire README was written by an AI following FrontAnchor's own [copywriting rules](references/rules/copywriting.md).
