# Commercial interfaces

## Objective

Help prospective customers understand an offer, evaluate its relevance, and take an informed next step. Develop a recognizable visual identity and an engaging presentation suited to the product, audience, and brand. Visual expression and interaction may be central to this profile when they communicate something meaningful about the offer.

## Applicability

Use this profile for product landing pages, service websites, campaign pages, product announcements, and other areas whose primary task is understanding or evaluating a commercial offer. A pricing section or contact form does not by itself establish this classification. Use [classification.md](../workflow/classification.md) to distinguish commercial presentation from e-commerce purchasing, institutional information, and operational or technical product interfaces.

Apply [priority.md](../workflow/priority.md) throughout. The priorities below are contextual defaults unless explicitly stated as requirements. They do not authorize new product capabilities, assets, claims, or changes outside the requested scope.

## Inputs and procedure

1. Establish what is being offered, to whom, what the visitor should understand, and which next actions actually exist. Inspect supplied product information, existing branding, assets, and implemented behavior. Separate known facts from assumptions about the audience and positioning.
2. Identify the intended degree of expression from the user's request, existing identity, and context. Determine which aspects of the brand are fixed, flexible, or unspecified. Do not infer a luxury, playful, minimalist, or futuristic identity solely from the industry or implementation technology.
3. Identify gaps in proposition, content structure, composition, visual language, and presentation of the product. Evaluate the research trigger in [research.md](../workflow/research.md) before resolving significant visual gaps. Do not treat a familiar marketing template as evidence.
4. Establish a coherent direction: the impression the page should communicate, the relative importance of its content, and the role of its visual and interactive elements. Where direction remains open, compare plausible approaches rather than automatically selecting the most familiar one. Record material choices and their evidence in the working context.
5. Organize the page around the visitor's questions and the actual offer. Select components and treatments that support that sequence, including static, visual, or interactive demonstrations as appropriate. Resolve asset and functionality dependencies before implementation.
6. Inspect the rendered result when tools permit. Evaluate first impressions, scrolling, navigation, interactive demonstrations, responsive behavior, and the actual route to the next action. Distinguish visual review from claims about conversion or commercial performance.

## Contextual design priorities

### Proposition and narrative

Make the offer understandable without requiring the visitor to decode an abstract slogan or interact with a decorative element. The introductory area should establish what the product or service is at a level appropriate to the audience. A hero section is optional; a product view, editorial composition, concise introduction, or demonstration may be more appropriate.

Organize supporting content around actual questions: what the offer does, who it is for, how it works, what distinguishes it, and how to proceed. Use only the questions relevant to the offer. Do not generate a fixed sequence of benefits, statistics, testimonials, pricing, FAQ, and final call to action merely because these sections are common in landing pages.

Use [copywriting.md](../rules/copywriting.md) to keep persuasive language specific and supported. Expressive copy may fit a campaign or established brand voice; unrequested slogans, generic superlatives, and invented differentiation do not establish identity. A meaningful heading or a product detail often communicates more than a promotional catchphrase.

### Visual identity and composition

Translate the brand's character into a small set of compatible decisions about color, typography, scale, composition, spacing, and material or image treatment. Preserve recognizable existing conventions unless the scope authorizes changing them. If no identity is supplied, derive a provisional direction from the product's characteristics, intended audience, and observed references rather than applying a generic technology aesthetic.

Use contrast between sections, distinctive typography, unusual but understandable compositions, or a deliberate visual motif where the context supports them. The expressive treatment may be restrained or elaborate; neither minimalism nor ornamentation is a universal standard. Avoid assigning the same visual weight to every section. Use layout and typography to establish emphasis before introducing containers or decorative markers.

Consider how a single visual idea can connect the introduction, product presentation, supporting content, and next action. Do not require every section to repeat the motif. Allow some areas to remain quiet so that significant visual moments retain their emphasis.

Consult [colors.md](../rules/colors.md), [typography.md](../rules/typography.md), [layout.md](../rules/layout.md), and [spacing.md](../rules/spacing.md) for applicable foundations. Use the rules to evaluate the selected direction, not to force a particular visual style.

### Product presentation and visual assets

Choose how the offer is presented according to what the visitor needs to evaluate. A physical product may benefit from detail views; software may benefit from authentic screenshots or an actual workflow; a service may be better explained through its process and deliverables. A text-led page remains valid when imagery contributes little or is unavailable.

Use [imagery.md](../rules/imagery.md) before incorporating new imagery, illustrations, mockups, or visual assets. Research and proposing an asset do not authorize its production or reuse. Prefer authentic, authorized materials; identify missing assets explicitly instead of inventing a product appearance or substituting unrelated stock visuals.

A demonstration must distinguish an actual feature, a working example, a simulation, and a concept. Do not imply that an illustrative interface is a released feature. Avoid demonstrations whose polish obscures what the product actually does.

### Interactivity, motion, and visual emphasis

Consider interactivity as a means of presentation, not merely decoration. Appropriate options may include a user-controlled product comparison, an interactive preview of an existing feature, a configurable visualization, or a narrated sequence that explains a product mechanism. Select them only when they answer a meaningful question or support the authorized expressive direction.

Use the lightest adequate treatment. A static comparison can outperform an interactive one for clarity; a single distinctive interaction may contribute more to identity than a page full of effects. Do not introduce additional JavaScript, libraries, or backend behavior solely to imitate a reference.

Apply [motion.md](../rules/motion.md), including its visual stability and scroll-reveal procedure. Promotional pages may use deliberate animation, but ordinary reading must not become a sequence of repeated fades, exits, or scroll-triggered effects. Keep meaningful static intervals. Use different motion treatments only for distinct roles; variation is not a quota. Do not force users through an animation or hijack scrolling to reach essential information or actions.

Use [iconography.md](../rules/iconography.md) and [components.md](../rules/components.md) to review icons, markers, buttons, and interactive elements in the context of the whole page. Expressive decorations may be justified by identity, but repeated decorative icons and luminous status-like markers should not be automatic additions.

### Next actions and trust

Provide a discoverable next action consistent with the real commercial process. A contact request, product trial, external purchase link, or quotation request may require different surrounding information. Use clear labels and avoid presenting several visually competing primary actions without a functional reason.

Place relevant proof close to the claims it supports when that material is available. Do not create customer logos, endorsements, reviews, statistics, guarantees, certifications, urgency, pricing, or availability to fill a layout. Respect the actual terms of offers and clearly distinguish a form submission from a completed transaction. Avoid manipulative visual hierarchy, misleading controls, and obstacles to declining an optional action.

### Responsive expression and performance

Preserve the proposition and identity across supported devices without requiring identical compositions. Recompose large typography, layered elements, imagery, and demonstrations for smaller screens. Avoid cropping that removes relevant product details or creates inaccessible text. Follow [responsive.md](../rules/responsive.md) and [accessibility.md](../rules/accessibility.md) for reflow, keyboard operation, contrast, focus, and applicable alternatives.

Consider loading cost, layout stability, and the effect of animation on real interaction. Ensure essential content remains available when optional effects or media fail, and provide equivalent access when an interactive presentation is not usable. Do not trade fundamental usability for visual novelty.

## Mandatory boundaries

- Preserve essential constraints, authorized scope, existing identity, and explicit requirements under `priority.md`. A commercial profile does not authorize a rebrand or changes to business logic.
- Do not fabricate offer details, proof, audience research, conversion results, product behavior, or working interactions. Label demonstrative content and disclose unavailable dependencies.
- Follow asset authorization rules even where visual assets would substantially improve the design. Propose missing imagery or demonstrations separately when authorization is needed.
- Do not conceal essential terms, compromise accessibility, or obstruct ordinary navigation for the sake of persuasion or immersion.
- Apply the research trigger and evidence requirements; inspiration is not permission to copy another brand or its assets.

## Reference grounding

Research the visual language and presentation problem, not only the commercial sector. Consider actual product websites with similar evaluation needs, as well as references that address a specific gap such as showing a complex object, explaining a process, or composing a typographic introduction. Relevant non-web references, such as printed catalogs or packaging, may supplement interface evidence for visual language when actually inspected; they do not establish web interaction behavior. Use the evidence distinctions in `research.md`, describe exactly what was observed, and do not claim a printed example demonstrates a navigable interface.

Extract the relationship between content, emphasis, identity, and interaction. A screenshot can support an observation about composition; it cannot establish how a transition works or whether a design improves sales. When interactive behavior matters, inspect it directly if possible. Consolidate compatible principles, reject elements that do not fit the offer, and avoid repeatedly selecting the same brands as the default inspiration.

## Patterns to review

Use [anti-patterns.md](../rules/anti-patterns.md) to inspect warning signs in context. In commercial work, pay particular attention to interchangeable gradient heroes, generic three-card benefits, arbitrary badges and trust indicators, oversized slogans that obscure the offer, screenshots of fictitious features, repeated scroll reveals, and decorative interactions that delay content. Also review the opposite failure: a technically tidy page that has no recognizable relationship to the brand because all expressive decisions were suppressed. Neither a familiar pattern nor an unusual one is a defect by itself; determine what it accomplishes.

## Adaptation and examples

The examples below are hypothetical approaches, not required components or observed reference findings.

| Context | Possible direction |
| --- | --- |
| Industrial equipment | An authorized product detail image or diagram and a concise specification-led narrative; prioritize actual characteristics over decorative effects. |
| Creative consumer product | A distinctive typographic or image-led campaign with a selective interactive presentation, if supported by the identity and assets. |
| Software service | A real workflow preview with clear feature explanations and a functional trial or contact path; a generic dashboard mockup is not a substitute. |
| Small local service | Clear service information, authentic materials if authorized, and a direct contact action; a complex marketing sequence may add little. |
| Existing brand with elaborate motion | Preserve the authorized character, concentrate effects on meaningful moments, and maintain an accessible, stable path through the page. |

A local revision should preserve the surrounding identity. A substantial redesign may reconsider its narrative and visual direction when authorized. Where a user requests exploration rather than implementation, present alternative ideas, their trade-offs, and asset or feature dependencies without modifying the application.

## Validation

- [ ] Can visitors understand the actual offer, its relevance, and the next action without relying on decorative effects?
- [ ] Is the visual direction recognizable and coherent with the product, audience, and authorized identity rather than a generic marketing preset?
- [ ] Do content sequence and visual emphasis reflect real information instead of a predetermined list of landing-page sections?
- [ ] Are all claims, proof, product depictions, and demonstration states accurate or explicitly identified as illustrative?
- [ ] Were assets authorized and missing materials handled without fictitious substitutes?
- [ ] Does each significant interaction or animation serve an identifiable role, with stable reading and usable alternatives?
- [ ] Are next actions understandable, functional where tested, and free from misleading persuasion or concealed essential information?
- [ ] Were relevant responsive, accessibility, loading, and motion behaviors inspected where possible, with limitations reported?
- [ ] Were scope, research, priority, and rule requirements respected without claiming unmeasured commercial outcomes?
