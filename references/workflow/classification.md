# Interface classification and profile selection

## Objective

Identify the purpose of the interface being worked on and select the design profiles that address its actual needs. Use classification to guide research, contextual priorities, and module selection. Do not use it to prescribe an appearance or infer features the user has not requested.

## Applicability and inputs

Apply this procedure to new interfaces, substantial redesigns, and new pages or functional areas in existing products. For a local correction, use the established context and load only the relevant rules; reclassify the affected area only if its purpose has changed or the correction depends on an unresolved contextual distinction.

Inspect the request, available project files, existing interfaces, supplied references, and any authorized design brief. Identify:

- The authorized scope and the interface or functional area affected.
- The intended audience, its primary task, and the outcome it needs to reach.
- The content, controls, data, and interactions required for that outcome.
- Known usage conditions, such as frequency, device, environment, and consequences of errors.
- Explicit user preferences, established project identity, and significant unresolved decisions.

Distinguish observed or supplied information from inference. Unknown usage conditions remain unknown; do not invent personas, traffic patterns, business requirements, or device restrictions to make classification easier.

Consult [priority.md](priority.md) for decision boundaries and [research.md](research.md) for the research trigger. Classification does not override either module.

## 1. Determine the unit of classification

Classify the smallest meaningful functional area whose purpose influences the requested design decisions. This will usually be a page, screen, or coherent workflow, rather than an entire product or an isolated decorative component.

| Scope | Treatment |
| --- | --- |
| New product with several known areas | Identify a shared identity and classify each area that is within scope. Do not design unrequested areas. |
| New or redesigned page | Classify the page by its primary task and identify distinct secondary tasks when relevant. |
| Component shared across several areas | Preserve its shared conventions; consider the contexts in which the changed component is actually used. |
| Local correction | Reuse the existing classification if relevant. Do not trigger a full profile review or new research solely because code is being edited. |
| Audit without implementation | Classify the areas being reviewed to establish appropriate evaluation criteria. Do not treat an audit as authorization to implement changes. |

A route name, industry, framework, visual appearance, or device type does not determine a profile. A healthcare product may include institutional information, operational scheduling, technical monitoring, and documentation. A mobile interface is not a profile by itself.

## 2. Select by the primary user task

Use the following catalog to identify the dominant task. The filenames are the planned paths under `../profiles/`; they are identifiers, not claims that a module is present. Check availability before loading a file.

| Profile and file | Select when the main task is to | Contextual priorities | Do not select solely because |
| --- | --- | --- | --- |
| Commercial (`commercial.md`) | Understand an offer, assess its value, or initiate a commercial relationship | Clear proposition, relevant proof, product presentation, and a credible next action | The organization is a business or the page contains a call to action |
| Operational (`operational.md`) | Carry out recurring work, manage records, coordinate tasks, or monitor an operational queue | Efficient navigation, scannability, clear states, filters, and reliable actions | There is a dashboard, table, or sidebar |
| Technical (`technical.md`) | Inspect, configure, calculate, model, diagnose, or manipulate specialized information or tools | Precision, units, predictable controls, meaningful feedback, and accurate visualization | The subject is technology or the interface contains a chart |
| Institutional (`institutional.md`) | Find authoritative information, understand an organization's services, or access a public or organizational service | Clear information architecture, accessibility, trust, and understandable service paths | The organization is a government agency, university, or hospital |
| E-commerce (`ecommerce.md`) | Discover, compare, select, and purchase products or services through a transactional catalog or buying flow | Useful product information, comparison, transparent costs, and dependable purchase states | A product or price appears on the page |
| Editorial (`editorial.md`) | Read, browse, or discover published articles, stories, or other authored content | Reading hierarchy, legibility, content discovery, and editorial structure | The page contains long text |
| Portfolio (`portfolio.md`) | Assess a person's or team's work, experience, or creative output | Authentic presentation of work, appropriate individual identity, and easy evaluation | A gallery or image grid is present |
| Documentation (`documentation.md`) | Learn a procedure, find a specification, resolve a question, or consult reference material | Findability, hierarchy, examples, accurate terminology, and navigable reference structure | The subject is technical or a help link is present |
| Entertainment (`entertainment.md`) | Play, watch, listen, or discover content primarily for enjoyment | Appropriate atmosphere, clear interaction, media discovery or control, and responsiveness | A product uses animation, games-related branding, or media |
| Community (`community.md`) | Participate in discussion, share contributions, or interact with other members | Conversation structure, participation, identity, moderation, and understandable social states | There are accounts, comments, or notifications |

These priorities are contextual considerations, not mandatory features. For example, an operational interface need not include a sidebar, a commercial page need not include a hero, and a technical tool need not be dense. Establish the appropriate solution from the task and available direction.

### Distinguish adjacent profiles

- Commercial vs. e-commerce: use commercial for explaining an offer or initiating contact; use e-commerce when comparison, selection, and purchasing are the central workflow. Classify separate landing and purchase areas independently where appropriate.
- Operational vs. technical: use operational for completing or coordinating recurring work; use technical when specialized inspection, manipulation, calculation, or diagnosis is the dominant task. Both can apply in a monitoring product, but a chart alone does not establish a technical profile.
- Institutional vs. commercial: distinguish an authoritative information or service task from persuading a prospective customer. The organization's legal status alone is insufficient.
- Editorial vs. documentation: distinguish reading or discovering authored content from finding instructions, specifications, or answers needed to accomplish a task.
- Portfolio vs. commercial: distinguish evaluating demonstrated work from evaluating a specific offer. Use a secondary profile if the page has both purposes and the distinction changes the design decisions.
- Entertainment vs. community: distinguish consuming or playing content from participating in interactions with other members. A game catalog, forum, and moderation console may have different profiles.

## 3. Resolve mixed interfaces

Select one primary profile per functional area when there is a defensible dominant task. Select secondary profiles only when another substantial task changes decisions about structure, interaction, content, research, or validation. Do not load every profile that has a superficial association with the project.

1. Identify the outcome the area must support most directly, using the user's stated priorities and available evidence.
2. If the tasks belong to separate pages, screens, or workflows, classify them separately and retain a common visual identity where applicable.
3. If the tasks share a screen, assign a primary profile and limit secondary guidance to the relevant subarea or decisions. For example, a scheduling console may contain a specialized diagnostic panel without becoming a technical tool throughout.
4. If equally important tasks cannot be separated, record them as co-primary and state which decisions each governs. Use `priority.md` to resolve genuine conflicts. Do not mechanically average competing preferences.
5. Preserve essential constraints, explicit user intent, and existing conventions. Profiles do not authorize adding features, changing business rules, or replacing the product identity.

Do not combine the visual appearance of multiple references merely because multiple profiles apply. The research process must consolidate compatible principles into a coherent direction.

## 4. Handle uncertainty and missing profiles

Use the following classification states. They describe the evidence for the classification, not confidence in the quality of the eventual design.

- **Established:** the request or inspected project provides enough information to identify the dominant task.
- **Provisional:** a reasonable interpretation is possible, but relevant details are missing. State the assumption and keep decisions reversible.
- **Unresolved:** the primary task cannot be identified reliably and choosing one would materially change the requested functionality, navigation, or design direction. Ask a focused question if necessary; continue independent work where possible.
- **Unclassified:** the task is sufficiently understood but does not fit the existing taxonomy, or classification adds no useful guidance to a narrowly scoped change. Use the actual functional context and applicable rules without forcing a label.

Module availability is a separate concern. If the appropriate profile is not present, retain the classification and use the contextual priorities above, the universal rules, and the research protocol. Do not substitute an unrelated available profile, fabricate its instructions, or claim to have loaded a missing module. Record the missing profile as a limitation if it affects the work.

The profile catalog includes planned modules. It is intentionally usable before all profiles exist. Do not create a profile file in a user's application simply because it is absent from the skill.

## 5. Route the task

After classification:

1. Identify the relevant profile files that actually exist and consult them before making significant contextual design decisions or formulating research queries.
2. Identify the universal rules relevant to the work. For a new interface or substantial redesign, consider every rule's applicability; for a narrow edit, load the modules affected by the change and its consequences. Apply essential constraints even if a particular rule is not the main focus.
3. Determine which visual decisions are already settled by the user or existing identity and which remain delegated. Apply the priority order and mandatory procedures in `priority.md`.
4. Evaluate the research trigger in `research.md`. Use the profile, primary task, and unresolved visual or interaction problems to formulate relevant queries. A profile name is not external evidence, and selecting one does not fulfill the research requirement.
5. Pass the classification, relevant modules, research needs, and consequential unresolved questions to the working design direction. When the Design Brief workflow becomes available, use its specified record format and persistence rules.
6. Revisit classification if new information changes the primary task, authorized scope, or the interpretation of a mixed area. Do not reclassify merely because an external reference looks attractive.

This module provides routing instructions. The future `SKILL.md` will coordinate their execution with the remaining workflow modules.

## 6. Classification record

For significant work, retain a concise record in the working context. Use one record per materially distinct area. For a local change, a short statement of the existing context and affected rules is sufficient. Persist records in the target project only when authorized and useful.

```text
Area: [page, screen, or workflow within scope]
Scope: [new | redesign | extension | local correction | audit]
Audience and primary task: [known or provisional]
Primary profile: [identifier or none]
Secondary profiles: [identifier and affected subarea, if any]
Classification status: established | provisional | unresolved | unclassified
Basis: [specific request or observed project behavior]
Profile availability: [available and missing relevant modules]
Contextual priorities: [requirements and relevant design considerations]
Preserved decisions: [existing or explicitly specified direction]
Open questions and visual gaps: [material unknowns only]
Research: required if available | sufficient existing/supplied direction | not triggered
Relevant rules: [modules to consult]
```

The research field records the trigger decision, not whether external research has already been completed. Keep the actual sources and evidence levels in the research record. Do not present classification as verification of user needs that were only inferred.

## 7. Hypothetical routing examples

The examples below illustrate expected decisions. They are not benchmark results or required visual solutions.

| Request or observed context | Expected classification and treatment |
| --- | --- |
| A hospital website explaining its departments and how to access care | Institutional; prioritize the information and service tasks rather than deriving a palette from the healthcare sector. |
| A hospital staff portal for assigning and tracking service tickets | Operational; research relevant work-management and ticketing interfaces if visual direction is missing. Do not assume the public website is the best functional reference. |
| A machine fleet screen for finding devices and initiating remote support | Operational; consider a technical secondary profile only for a substantial diagnostic area. Do not add charts or decorative monitoring cues solely because the subject is technical. |
| A live diagnostic screen for inspecting signals and configuring measurement parameters | Technical; preserve units, states, and control accuracy. Operational guidance may apply to a separate device-management workflow. |
| A mathematical graphing application with plotting tools | Technical; classify according to the specialized task, not whether the implementation runs in a browser. |
| A SaaS marketing page with a pricing section and a link to contact sales | Commercial; the presence of prices alone does not require e-commerce guidance. |
| A storefront with filters, product detail pages, cart, and checkout | E-commerce for the shopping workflow; classify an independent brand campaign page as commercial if appropriate. |
| A news site with articles and reader comments | Editorial for reading; community guidance for a substantial discussion area when included in scope. |
| An API reference with tutorials and searchable examples | Documentation; use technical as a secondary profile only for an interactive specialized tool that warrants it. |
| An artist's website presenting selected work and a contact form | Portfolio; the contact form does not make the entire site commercial. |
| A game's main menu, player forum, and moderation console | Entertainment, community, and operational respectively, for the areas within scope. |
| “Make a modern dashboard,” with no identified purpose | Dashboard is a layout label. Inspect context or ask what it should help the user do if the distinction materially affects the result; do not invent metrics. |
| Correct spacing on one button in an existing ornate site | Reuse the current context. Apply relevant spacing and component rules without new profile research or an unrelated redesign. |
| A new documentation page whose selected profile file has not been written yet | Retain documentation classification, disclose the missing module if material, and apply the available rules and research procedure. Do not load technical as a substitute. |

## Mandatory rules

- Classify by user task, functional context, and authorized scope. Do not classify by aesthetics, framework, industry, or the agent's favorite reference.
- Use profiles as contextual priorities. Do not treat a profile as a fixed template, preset color scheme, required layout, component inventory, or permission to disregard user intent.
- Load only relevant profiles that exist. Maintain the distinction between a missing module and an unresolved classification.
- Do not fabricate requirements or extend the work to justify a profile. Preserve uncertainty and report material assumptions or conflicts.
- Do not skip mandatory research because a profile has been selected, and do not initiate unnecessary research for a narrow correction solely because classification is possible.
- Apply essential constraints and applicable rule procedures under `priority.md`. A secondary profile cannot override those constraints or the authorized scope.

## Validation

- [ ] Was the affected area and scope identified before classification?
- [ ] Does the classification reflect the primary user task and available evidence rather than industry, visual appearance, or implementation technology?
- [ ] Were mixed areas separated or assigned secondary guidance only where relevant?
- [ ] Were material assumptions and unresolved requirements distinguished from established information?
- [ ] Were available profile files identified without claiming that planned or missing modules were loaded?
- [ ] Were relevant universal rules and contextual priorities identified without prescribing a fixed aesthetic or inventing features?
- [ ] Was the research trigger evaluated independently under `research.md`?
- [ ] Were existing conventions, explicit intent, essential constraints, and the authorized scope preserved?
- [ ] Was the classification record proportionate to the task and ready for subsequent workflow steps?
