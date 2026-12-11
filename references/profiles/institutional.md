# Institutional interfaces

## Objective

Help people locate authoritative information, understand services, and complete organizational or public-service tasks. Prioritize clear information structure, accessible content, and reliable guidance.

## Applicability

Use this profile for interfaces whose dominant task is obtaining official information, understanding an organization's responsibilities or services, or accessing those services. Examples include public portals, university information sites, hospital service pages, and organizational service directories.

An institution may also have commercial pages, internal operational tools, or documentation. Classify the affected area under [classification.md](../workflow/classification.md). Follow [priority.md](../workflow/priority.md); this profile does not establish legal obligations, official policies, eligibility requirements, or brand rules.

## Inputs and procedure

1. Identify the organization, intended audience, primary information or service tasks, and the authoritative content available in the project. Distinguish known policies, contact details, and service conditions from missing information.
2. Map the information people need to locate and the paths they use to complete their tasks. Consider known language, device, accessibility, or connectivity needs without inventing audience characteristics.
3. Inspect existing branding, content hierarchy, navigation, terminology, and applicable requirements. Apply the research trigger in [research.md](../workflow/research.md) to unresolved structural and visual decisions.
4. Organize pages and service paths around understandable tasks. Preserve official content and validated service behavior while improving presentation within the authorized scope.
5. Verify representative navigation and service paths, content accuracy against supplied authoritative sources, and accessibility where tools permit. Record missing content and untested behavior.

## Contextual design priorities

### Information architecture

Use clear headings and destination names that correspond to what visitors need to know or do. Prefer audience-understandable terminology over internal department names when the official naming requirements allow it. Retain necessary official terms and explain them where appropriate.

Group related services, requirements, and information into meaningful sections. Use navigation depth, breadcrumbs, a directory, or search where the actual content warrants them. Do not force every site into a large multi-level portal. Keep the current location apparent when navigating a complex information structure.

Place essential information where it is needed, rather than making visitors read general organizational promotion before reaching their task. Provide access to relevant contact, support, and alternative service channels when those exist. Avoid creating fictitious assistance channels, service categories, or official notices.

### Service pathways

For a service entry page, identify the information a visitor needs to decide whether and how to proceed. Depending on the service, this may include eligibility, required documents, cost, timing, location, accessibility accommodations, and the responsible organization. Include only confirmed applicable information; missing material details must be reported or requested rather than invented.

Distinguish informational pages from the actual application, booking, submission, or external service. Use descriptive action labels. Make handoffs to another service understandable, especially where users need different credentials or encounter a different organization. Do not imply that clicking a link completes a transaction.

For forms and multi-step services, group fields by purpose and show requirements, errors, and progress where useful. Ask only for information authorized by the service and preserve recoverable input where appropriate. Do not claim that an application has been received or accepted until the system confirms the corresponding state.

### Authority and content maintenance

Present the organization's real identity and approved branding without inventing seals, accreditation, endorsements, security guarantees, or official affiliations. Provide attribution, effective dates, or update information when supported and relevant to the content. Do not present an old policy as current simply because it exists in a reference.

Separate policy, guidance, announcements, and archival material when their status matters. Retain official wording where required. Use plain language for explanatory text, but do not silently paraphrase a legally significant instruction or change its meaning. Apply [copywriting.md](../rules/copywriting.md). If requirements, procedures, or contacts are missing or contradictory, surface the problem rather than resolving it through fabricated copy.

### Reading, accessibility, and resilience

Use a clear hierarchy and legible typography. Avoid burying important information in a carousel, hover-only element, animated entrance, or document that is difficult to locate. When essential material is available in an attachment, give it a descriptive label and identify format or other relevant metadata where known. Provide accessible alternatives where required and authorized.

Design for the actual supported devices and interaction methods. Make service actions, error messages, and navigation usable without reliance on color, precise pointer movement, or decorative motion. Consider loading failures and constrained connectivity where relevant. Follow [accessibility.md](../rules/accessibility.md), [responsive.md](../rules/responsive.md), and [motion.md](../rules/motion.md). Apply any additional verified project requirements through `priority.md` rather than assuming a single jurisdiction's rules apply to all institutions.

### Visual identity

Preserve the organization's established visual language. Choose hierarchy, typography, imagery, spacing, and color to support the task and the identity, not to imitate a stereotypical government or corporate website. Formality, ornamentation, and restrained motion may all be appropriate in different contexts. Consult [layout.md](../rules/layout.md), [colors.md](../rules/colors.md), [typography.md](../rules/typography.md), and [imagery.md](../rules/imagery.md).

## Mandatory boundaries

- Do not invent official information, legal requirements, eligibility, fees, deadlines, opening hours, contact details, or service availability.
- Do not change approved official wording, service requirements, privacy disclosures, or submission behavior without authorization.
- Do not use false seals, trust badges, institutional imagery, or misleading claims to simulate authority. Follow asset authorization requirements.
- Maintain applicable accessibility, privacy, security, and functional constraints. Do not collect additional personal information or expose private records merely to fit a design pattern.
- Distinguish a link, a prototype, and an actual service. Represent completion and failure states accurately and disclose unresolved content or implementation gaps.

## Reference grounding

When research is needed, look for interfaces solving similar information and service tasks. Examples of useful search dimensions include service directories, public appointment instructions, application forms, campus navigation, official notices, and accessible organizational portals. Include domain and jurisdiction only when relevant to the visual or interaction problem; avoid leaking private project information.

Observe information grouping, labels, heading hierarchy, navigation, service entry points, form instructions, and recovery paths. Official design systems may provide useful documented patterns. A reference from another jurisdiction does not supply the target institution's policies, content, or legal requirements. Record actual observations and evidence levels under `research.md`.

## Patterns to review

- Oversized promotional sections that hide frequently needed service information.
- Generic welcome copy and decorative statistics that convey no useful facts.
- Unexplained organizational jargon, vague link labels, or several menus that duplicate the same destinations.
- Essential service conditions hidden in rotating banners, repeated fade effects, or inaccessible attachments.
- Decorative authority cues, fabricated certifications, or unsupported claims about service quality.
- Forms that do not explain errors or whose visual success states misrepresent actual submissions.

Assess context with [anti-patterns.md](../rules/anti-patterns.md); do not remove authorized identity elements simply because other institutions use a different style.

## Adaptation and examples

A university admissions service may need a clear sequence of requirements and confirmed deadlines. A museum's official information page may appropriately use expressive imagery while preserving access to visit information. An organization's small contact page may need only a direct heading and verified details, without portal-style navigation.

Hypothetical example: a hospital page explains how to access a department. Arrange confirmed contact information, access instructions, and relevant requirements around the visitor's task. If opening hours are unknown, do not fill the gap with plausible values. A separate staff scheduling application should be classified as operational rather than inheriting the public site's service structure.

## Validation

- [ ] Can visitors identify the organization, find relevant information, and understand the appropriate next step?
- [ ] Are headings, navigation labels, and service groupings understandable for the intended audience?
- [ ] Are official claims, requirements, contacts, and dates supported by available authoritative content?
- [ ] Are information pages, external handoffs, forms, and completed submissions clearly distinguished where relevant?
- [ ] Are essential details discoverable without decorative motion, hover-only controls, or unnecessary navigation?
- [ ] Are brand identity, official wording, and authorized assets preserved?
- [ ] Were relevant accessibility, responsive, and service failure states checked where possible?
- [ ] Were unresolved content, applicable requirements, and untested paths disclosed rather than guessed?
- [ ] Were research and scope constraints respected without importing another institution's policies or appearance?
