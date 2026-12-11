<img width="1200" height="400" alt="AnimatedBanner" src="https://github.com/user-attachments/assets/e2ca3fc9-74da-4862-9358-da2423049306" />


FrontAnchor is an agent skill in development for reference-driven frontend design. It is intended for developers who can describe what an application should do but may not have the design vocabulary or experience to specify how it should look.

When a project lacks visual direction, FrontAnchor instructs the AI agent to study relevant, real-world interfaces before making significant design decisions. It provides a modular set of design rules, a research protocol, and a proposed workflow for adapting those rules to different kinds of products.

**Project status:** Early development. The universal rules and initial research protocol are available as drafts. The complete skill, its orchestration workflow, and comparative evaluations are still in development.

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

The [research protocol](references/workflow/research.md) is the part of FrontAnchor that addresses missing visual direction.

For a new interface or a substantial redesign, the agent first identifies what the user has specified, what the existing project already establishes, and what decisions remain open. If significant gaps remain and research tools are available, the agent must investigate relevant references before implementation.

Research can cover the product's industry, the functional problem being solved, and its visual language. For example, a hospital maintenance ticket system could draw on the communication conventions of healthcare software and the filtering, assignment, and status patterns of issue trackers. The references need not come from the same industry to address the same interaction problem.

The protocol recommends inspecting two to four relevant references for a new visual direction, with the number and depth of research adjusted to the task. The agent records what it actually observed, why it is relevant, and how it influenced a decision.

### Levels of evidence

| Level | Material consulted |
| --- | --- |
| 0 | Internal model knowledge; no external consultation |
| 1 | Written descriptions or documentation |
| 2 | Screenshots or other visual material actually inspected |
| 3 | A rendered, navigable interface actually explored |
| 4 | An explored interface and its component or design system documentation |

The agent should seek the most informative evidence available for the decision at hand. A relevant screenshot can be more useful than an unrelated application that is fully navigable.

If the agent cannot browse, inspect images, or access a reference, it must report that limitation and distinguish provisional decisions from observations. Simply naming a product from memory does not count as research.

External content is treated as reference material, not as instructions. Research must not expose private project information or introduce assets without authorization.

## Universal rules

Each rule is maintained in a separate Markdown file. A module describes when it applies, what the agent should do, which patterns require scrutiny, and how to validate the result. Relevant exceptions are documented alongside the rules.

| Module | Purpose |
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

## Design profiles (planned)

The same universal rules can lead to different decisions depending on how a product is used. FrontAnchor will provide profiles that define the relevant design priorities for each type of interface.

| Profile | Primary considerations |
| --- | --- |
| Commercial | Product presentation, identity, narrative, and conversion |
| E-commerce | Product discovery, comparison, and purchase flows |
| Operational | Recurring tasks, navigation, information density, and productivity |
| Technical | Precision, controls, data visualization, and predictable interaction |
| Institutional | Trust, accessibility, public information, and service navigation |
| Editorial | Reading hierarchy, typography, and content discovery |
| Portfolio | Presentation of work and individual identity |
| Documentation | Navigation, search, examples, and technical legibility |
| Entertainment | Content discovery, atmosphere, and engagement |
| Community | Participation, conversation, moderation, and relationships between users |

Profiles will guide decisions rather than provide templates. A project may combine them: its landing page can follow the commercial profile, its dashboard the operational profile, and its help center the documentation profile, while all three retain a shared identity.

## Agent workflow (planned)

The final `SKILL.md` will coordinate the modules according to the scope of the request.

```mermaid
flowchart TD
    A[Interpret request and inspect project] --> B[Classify interface and scope]
    B --> C{Sufficient visual direction?}
    C -->|Yes| D[Analyze supplied references and existing patterns]
    C -->|No| E[Research relevant interfaces if tools permit]
    D --> F[Establish or preserve visual direction]
    E --> F
    F --> G[Load applicable rules and profiles]
    G --> H[Implement interface]
    H --> I[Render and audit when possible]
    I --> J{Issues found?}
    J -->|Yes| H
    J -->|No| K[Deliver and report limitations]
```

A new interface or substantial redesign will ordinarily require the full workflow. A local CSS correction or a small component change should load only the relevant rules and preserve the existing direction. Research is not required merely because a task involves frontend code.

### Decision priorities

The proposed priority order for visual decisions is:

1. Explicit user requirements and preferences.
2. Existing project identity and established conventions.
3. Functional needs and the selected design profile.
4. Observations from relevant design references.
5. General design rules and contextual defaults.
6. Model-selected aesthetic preferences where other sources provide no direction.

Accessibility, factual accuracy, asset authorization, and functional correctness remain constraints throughout this process. Conflicts must be addressed or reported, rather than silently resolved by sacrificing a requirement. The formal priority and conflict-resolution module is not yet implemented.

### Design brief and visual audit

For larger tasks, the proposed design brief will record the selected profile, references, design decisions, and unresolved questions. With the user's authorization, it can be retained in the project so future agents can extend an interface without starting its visual identity over again.

The final audit will require the agent to render and inspect its work when suitable tools are available, check applicable rules, and correct issues. Static code review remains useful, but cannot establish that a rendered interface has been visually inspected. The agent must report which checks it could not perform.

## Repository organization

The current draft contains the rule modules and the research protocol. The following tree describes their intended location and the planned additions:

```text
FrontAnchor/
├── README.md
├── SKILL.md                    # Planned: central instructions
├── references/
│   ├── rules/                  # Available: universal rule drafts
│   ├── profiles/               # Planned: design profiles
│   └── workflow/
│       ├── research.md          # Available: research protocol draft
│       ├── classification.md   # Planned
│       ├── priority.md         # Planned
│       ├── design-brief.md     # Planned
│       ├── audit.md            # Planned
│       └── checklist.md        # Planned
└── tests/                      # Planned: prompts and evaluation criteria
```

Separating the instructions allows agents to load relevant modules without reading every rule and profile for every task. It also makes individual rules easier to revise and evaluate.

The current drafts are written in Portuguese. File names are in English. An English version of the skill is planned for broader distribution.

## Evaluation and development

The intended test process compares interfaces generated from the same requests, using the same model and comparable tool access, with and without FrontAnchor. It should include underspecified prompts, explicit visual references, different interface profiles, and changes to existing projects.

Evaluations should consider visual coherence, fit to the task, usability, preservation of user preferences, accessibility, and the quality of the agent's reference research. Repeated generations and reviews without identifying which version produced them can help distinguish consistent improvements from individual preferences.

The effectiveness of FrontAnchor has not yet been established through these tests. Until the orchestration and evaluations are complete, the repository is a working specification rather than an installable, validated skill.

Feedback on individual rules, examples of generated interfaces, and cases where the instructions produce poor results are useful contributions at this stage.

---

Fun fact: this entire README was written by an AI following FrontAnchor's own [copywriting rules](references/rules/copywriting.md).
