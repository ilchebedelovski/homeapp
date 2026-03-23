---
stepsCompleted: [step-01-init, step-02-discovery, step-02b-vision, step-02c-executive-summary, step-03-success, step-04-journeys, step-05-domain, step-06-innovation, step-07-project-type, step-08-scoping, step-09-functional, step-10-nonfunctional, step-11-polish, step-12-complete]
inputDocuments: []
documentCounts:
  briefs: 0
  research: 0
  brainstorming: 0
  projectDocs: 0
classification:
  projectType: web_app
  domain: family_life_management
  complexity: medium
  projectContext: greenfield
workflowType: 'prd'
---

# Product Requirements Document - homeapp

**Author:** ilche
**Date:** March 23, 2026

## Executive Summary

homeapp is a family knowledge management platform that transforms scattered household expertise into structured, reusable institutional memory. Modern families accumulate years of hard-won knowledge — how to operate home equipment, when to service the car, what went wrong during the last renovation — but this knowledge stays trapped in individual heads or buried in chat threads. homeapp externalises that collective intelligence into a searchable, role-aware platform that compounds in value over time.

The primary user group is the modern middle-class family: organised, practical, and looking to reduce cognitive overhead and repeated mistakes across household operations. Each family operates within an isolated namespace, with role-based access ensuring age-appropriate content visibility for all members including children.

The product launches as a Playbooks module — a structured procedure-sharing system where admins author step-by-step guides and all family members can reference and follow them independently. The platform is designed from the ground up for modular expansion: future modules will cover maintenance tracking, budget visibility, savings planning, and long-term household investment decisions.

### What Makes This Special

Most families use general-purpose tools (WhatsApp, Google Docs, Notion) for knowledge sharing. These tools optimise for *momentary sharing* — the knowledge is sent but not retained in any structured, reusable form. homeapp is purpose-built for *knowledge accumulation*: every playbook created, every maintenance event logged, and every lesson captured becomes part of a compounding family asset. Over time, homeapp answers questions like *"how long did the last renovation take?"*, *"when was the car last serviced and what was done?"*, and *"what did we learn the last time the heating broke?"* — without anyone having to remember or dig through chats.

The key differentiator is structured reusability with role awareness: content is authored once, versioned, and made available to the right family members at the right time, with admin-controlled visibility for age-sensitive content.

## Project Classification

- **Project Type:** Web application (responsive web + mobile-optimised)
- **Domain:** Family life management / household productivity
- **Complexity:** Medium — greenfield build with modular architecture requirements
- **Project Context:** Greenfield — new product built from scratch
- **Tech Stack:** Python backend, ReactJS frontend
- **Team:** Solo developer
- **Approach:** POC-first, module-by-module delivery

## Success Criteria

### User Success

- A family member (particularly a child or less confident member) completes a household task independently by following a playbook, without asking the admin for help
- A playbook is created once and referenced multiple times across different incidents, eliminating repeated verbal explanations
- Family members actively contribute suggestions or comments that lead to a playbook being improved
- Content visibility works correctly — members access exactly what they should, and restricted content (e.g., heating/cooling for kids) remains inaccessible to unauthorised roles

### Business Success

- The family's own installation has at least 5 active playbooks covering real household procedures within the first month
- At least one playbook is used to resolve a real household issue within the first week of launch
- The admin stops repeating the same instructions verbally — playbooks become the primary reference
- The platform feels like an everyday household tool, not a project — family members open it without prompting

### Technical Success

- UI/UX is simple enough that every family member — regardless of age or technical confidence — can navigate and follow a playbook without training
- The app is responsive and fully usable on both web and mobile
- No data loss — playbook content is reliably persisted and never lost
- Performance is sufficient for instant load on mobile (no perceived lag when opening a playbook)

### Measurable Outcomes

- At least 1 playbook successfully used within 7 days of first deployment
- 100% of family members (across all roles) can independently find and follow a playbook within their access level
- Zero instances of unauthorised content being visible to restricted roles (kids)
- Admin can create, categorise, and publish a new playbook end-to-end in under 5 minutes

## Product Scope

### MVP — Minimum Viable Product

- **Family namespace:** Single isolated family workspace with multi-family architecture in place
- **Roles:** Admin and Member
- **Topics/Categories:** Admin can create and manage organisational containers (e.g., "Heating & Cooling", "Cars", "Renovations")
- **Playbooks:** Admin can create, edit, and publish step-by-step playbooks within topics
- **Per-playbook access control:** Admin assigns which roles can access each playbook
- **Playbook reading:** Members can browse and follow playbooks within their access level
- **Web + mobile responsive:** Fully functional on both platforms

### Growth Features (Post-MVP)

- Kid role with restricted visibility rules
- Comments and suggestions for playbook improvements
- Maintenance tracking — log when tasks were performed, track history over time
- Google Calendar integration — link playbooks and maintenance events to calendar reminders
- Playbook versioning — track changes and revert to previous versions
- Search and filtering across playbooks and topics
- Statistics and insights — time saved, most-used playbooks, maintenance frequency
- Multi-family support — onboarding additional families with their own namespaces
- Notifications — push/email reminders for scheduled maintenance

### Vision (Future)

- Budget visibility module — family spending tracking and category breakdown
- Savings and investment guidance module — techniques for long-term financial planning
- Renovation planner — project tracking with lessons learned and cost history
- AI-assisted playbook suggestions based on maintenance history
- Community playbook library — share anonymised playbooks with other families

## User Journeys

### Journey 1: The Admin — "Never Explaining the Heating Pump Again"

**Meet Marco** (the family admin). It's 7am on a cold Tuesday. His phone buzzes — his partner is asking *"what do I do about the heating pump again? It's cold."* It's the fourth time this month. Marco knows the fix — three steps on the display panel — but he's at work and has to type it all out again. He thinks: *there has to be a better way.*

That evening, Marco opens homeapp, creates a topic called **"Heating & Cooling"**, and writes a playbook titled **"Morning Heating Pump Fix"** — five clear steps with descriptions. He sets access to Admin + Member (kids shouldn't be touching the heating system). He publishes it.

The next morning, his partner gets the cold alert again. This time, instead of calling Marco, she opens homeapp, finds the playbook in under 30 seconds, follows the steps, and the house warms up. She leaves a comment: *"Step 3 was a bit confusing — the display shows a different menu on cold days."* Marco updates the playbook that evening.

**What this reveals:** Topic creation, playbook authoring, per-playbook role access, playbook browsing, comments, playbook editing.

---

### Journey 2: The Member — "The Car Service I Almost Forgot"

**Meet Sara** (adult family member, Marco's partner). It's March and she vaguely remembers the car needs a service — but wasn't it done in October? Or was that the oil change? She used to rely on Marco to remember these things, but she wants to be more independent.

She opens homeapp, navigates to the **"Cars"** topic, and finds the playbook **"Annual Car Maintenance Schedule"** — last updated 4 months ago with notes from the last service. She sees the next service is due in April, with a checklist of what to ask the mechanic. She books the appointment herself.

After the service, she adds a comment: *"Done, April 2026 — changed brake pads too, wasn't on the list. Should we add that?"* Marco sees the suggestion and updates the playbook.

**What this reveals:** Topic browsing, playbook reading, maintenance history notes, member-initiated comments/suggestions, living document evolution.

---

### Journey 3: The Kid — "I Can Help Too"

**Meet Luca** (12 years old, Marco's son). He's home alone and the WiFi router is acting up. Normally he'd call his dad, but he remembers there's a playbook for this. He opens homeapp on his phone, sees the **"Home Tech"** topic (one of the ones he's allowed to see), finds **"WiFi Troubleshooting"**, and follows the steps. Router rebooted, problem solved.

He tries to browse to **"Heating & Cooling"** out of curiosity — the topic either doesn't appear or shows a "you don't have access" message. No confusion, no workaround.

**What this reveals:** Kid-accessible topic browsing, clear access restriction UX, self-service empowerment for younger members, graceful access denial messaging.

---

### Journey 4: The Admin — Edge Case — "A Bad Playbook"

Marco publishes a playbook for **"Replacing the Garden Hose Connector"**. Two family members try to follow it and both get stuck at Step 4 — the description is ambiguous. Sara leaves a comment, Marco's father (also a member) leaves another. Marco gets notified, opens the playbook, sees the two comments, rewrites Step 4 with clearer wording and adds a photo note. He republishes. The next person who follows it completes it without issues.

**What this reveals:** Comment notifications for admin, iterative playbook improvement, importance of comments as a feedback loop.

---

### Journey Requirements Summary

| Capability | Driven by |
|---|---|
| Family namespace & member accounts | All journeys |
| Topic/category creation and management | Journeys 1, 2 |
| Playbook creation, editing, publishing | Journeys 1, 4 |
| Per-playbook role-based access control | Journeys 1, 3 |
| Playbook browsing and reading | Journeys 2, 3 |
| Comments and suggestions on playbooks | Journeys 1, 2, 4 |
| Admin notification on new comments | Journey 4 |
| Graceful access-denied UX for kids | Journey 3 |
| Mobile-first responsive design | Journeys 2, 3 |

## Domain-Specific Requirements

### Compliance & Regulatory

- No formal regulatory compliance is required for MVP.
- Privacy/legal frameworks are intentionally out of current scope for this phase.

### Technical Constraints

- Multi-tenant namespace isolation is mandatory.
- All data access must be scoped by `family_namespace_id` (or equivalent tenant key).
- Authorization checks must enforce both role permissions and namespace membership on every read/write operation.
- Cross-namespace queries are forbidden by design.

### Integration Requirements

- No required domain-specific integrations at this stage.
- Future integrations (e.g., calendar) must inherit namespace isolation rules.

### Risk Mitigations

- **Risk:** Data leakage between families.
- **Mitigation:** Tenant-aware database schema, query guards, service-layer authorization, and automated tests for cross-tenant access denial.
- **Risk:** Accidental admin overreach across namespaces.
- **Mitigation:** Admin role is scoped to its own namespace only (no global admin in MVP).

## Web App Specific Requirements

### Project-Type Overview

homeapp will be implemented as an SPA for MVP, optimized for fast in-app navigation and everyday family usage patterns on both desktop and mobile browsers. SEO is explicitly out of scope for MVP because discovery via public search is not a product goal at this stage. Real-time capabilities are deferred, but the architecture should preserve an upgrade path for future live features.

### Technical Architecture Considerations

- Frontend architecture should prioritize SPA routing, state management simplicity, and clear role-aware navigation flows.
- Backend APIs should be designed as stateless, namespace-scoped endpoints to support tenant isolation and future channel expansion.
- The system should avoid tight coupling that would block future real-time additions (for example, event-ready service boundaries and notification abstractions).
- UI design should optimize for low cognitive load and repeat daily use by mixed-ability users in a household context.

### Browser Support Matrix

- MVP targets modern evergreen browsers.
- Desktop: latest stable Chrome, Edge, Safari, and Firefox.
- Mobile web: latest stable Safari (iOS) and Chrome (Android).
- Legacy browsers are out of scope for MVP.

### Responsive Design Requirements

- Mobile-first responsive design is required.
- Core flows (find topic, open playbook, follow steps, comment) must be fully usable on small screens.
- Navigation and typography must remain readable and touch-friendly across phone, tablet, and desktop layouts.

### Performance Targets

- Playbook list and playbook detail pages should load with no perceptible lag on typical home/mobile internet.
- Interaction latency for common actions (open topic, save comment, open playbook) should feel near-instant.
- Performance optimizations should focus on practical UX outcomes over premature complexity.

### SEO Strategy

- SEO is not required for MVP.
- Public indexing, metadata optimization, and content discoverability can be deferred to post-MVP if public/community-facing features are introduced.

### Accessibility Level

- MVP target: basic accessibility.
- Minimum expectations:
  - clear color contrast for core text and controls
  - keyboard-accessible navigation for primary actions
  - semantic form labeling and clear error states
  - readable text sizing and spacing on mobile
- Accessibility should be treated as a baseline quality criterion, not a later patch.

### Implementation Considerations

- Build with a clean separation between UI, authorization logic, and namespace-scoped data access.
- Keep complexity low for solo development while preserving extensibility for:
  - future real-time notifications/updates
  - richer accessibility coverage
  - broader browser support if needed later
- Avoid introducing MVP features that require SEO or real-time infrastructure before core playbook value is proven.

## Project Scoping & Phased Development

### MVP Strategy & Philosophy

**MVP Approach:** Experience MVP
Focus the first release on a frictionless, everyday user experience so family members can consistently find and follow playbooks without confusion. Early success depends on habit-forming usability, not feature breadth.

**Resource Requirements:**
Solo builder model with pragmatic delivery. Prioritize implementation simplicity, fast iteration, and clean architecture boundaries over broad functionality in Phase 1.

### MVP Feature Set (Phase 1)

**Launch Model:** Single-family deployment only (with architecture prepared for future multi-family expansion).

**Core User Journeys Supported:**
- Admin creates topics and playbooks, publishes them for family use
- Members browse and execute playbooks independently
- Family resolves recurring home issues without repeated verbal instructions

**Must-Have Capabilities:**
- Family-scoped namespace with strict in-family data isolation
- Admin and Member roles
- Topic/category management
- Playbook create/edit/publish flow
- Playbook browsing and step-following flow
- Mobile-responsive SPA UX
- Basic accessibility baseline
- Stable performance for daily household usage

### Post-MVP Features

**Phase 2 (Post-MVP):**
- Kid role with restricted visibility rules
- Comments and suggestions for playbook improvements
- Multi-family onboarding and tenant administration
- Search and filtering enhancements
- Notification layer for updates and reminders

**Phase 3 (Expansion):**
- Maintenance history intelligence and insights
- Google Calendar integrations for scheduled tasks
- Budget/savings/investment modules
- Rich analytics and optimization recommendations
- Broader ecosystem/community capabilities

### Risk Mitigation Strategy

**Technical Risks:**
Main risk is overengineering for future scenarios too early. Mitigation: keep architecture modular but implement only required capabilities for single-family Phase 1.

**Market Risks:**
Main risk is low real-world adoption even with working features. Mitigation: measure real task-completion usage within one family before expanding scope.

**Resource Risks:**
Main risk is solo capacity constraints. Contingency sequence (already defined): remove comments/suggestions first, then defer kid role restrictions; preserve core admin/member playbook value path at all costs.

## Functional Requirements

### Identity, Roles, and Family Namespace Management

- FR1: A family admin can create and manage a family namespace.
- FR2: The system can associate all users, topics, playbooks, comments, and metadata with exactly one family namespace.
- FR3: A family admin can invite and remove family members within their namespace.
- FR4: A family admin can assign and change user roles within their namespace.
- FR5: The system can support at least Admin and Member roles in MVP.
- FR6: The system can support a Kid role as a post-MVP capability.
- FR7: The system can prevent users from accessing data outside their own family namespace.
- FR8: A user can authenticate and access only the namespace they belong to.
- FR9: A family admin can manage namespace-level member access without requiring platform-level administration.

### Topic and Playbook Lifecycle Management

- FR10: A family admin can create, rename, and organize topics for household domains.
- FR11: A family admin can create a new playbook under a selected topic.
- FR12: A family admin can edit existing playbook content.
- FR13: A family admin can publish a playbook for member consumption.
- FR14: A family admin can unpublish or archive a playbook.
- FR15: A family admin can define visibility rules for each playbook by role.
- FR16: The system can retain playbook history and updates as reusable household knowledge.
- FR17: A family admin can maintain multiple playbooks per topic.

### Playbook Discovery and Execution

- FR18: A member can browse available topics within their family namespace.
- FR19: A member can view a list of playbooks they are authorized to access.
- FR20: A member can open and follow a playbook step-by-step.
- FR21: The system can restrict unauthorized users from opening protected playbooks.
- FR22: The system can present an understandable access-denied response when content is restricted.
- FR23: A user can return to previously used playbooks for recurring tasks.
- FR24: The system can support playbook usage on desktop and mobile browsers.

### Collaborative Improvement and Feedback

- FR25: (Post-MVP) An authorized member can add comments to a playbook.
- FR26: (Post-MVP) An authorized member can submit improvement suggestions for a playbook.
- FR27: (Post-MVP) A family admin can review member comments and suggestions.
- FR28: (Post-MVP) A family admin can update playbooks based on submitted feedback.
- FR29: (Post-MVP) The system can preserve discussion context linked to the relevant playbook.
- FR30: (Post-MVP) The system can keep comments and suggestions scoped to the same family namespace as the playbook.

### Cross-Namespace Isolation and Governance

- FR31: The system can enforce namespace isolation for all read and write operations.
- FR32: The system can ensure role permissions are evaluated together with namespace membership.
- FR33: The system can prevent cross-namespace search, browsing, and retrieval.
- FR34: The system can scope administrative authority to a single family namespace.
- FR35: The system can support future multi-family operation while keeping tenant boundaries intact.

### Product Evolution and Integration Readiness

- FR36: The system can support a phased rollout approach with single-family MVP and future multi-family expansion.
- FR37: The system can support future notifications related to playbooks and household tasks.
- FR38: The system can support future calendar-linked task planning capabilities.
- FR39: The system can support future maintenance-tracking modules that build on existing playbooks.
- FR40: The system can support future budget and financial planning modules within the same family knowledge platform.

## Non-Functional Requirements

### Performance

- NFR1: The system can display topic and playbook lists within 2 seconds for 95% of requests under normal household usage conditions.
- NFR2: The system can open a playbook detail view within 2 seconds for 95% of requests under normal household usage conditions.
- NFR3: The system can complete core interactions (open topic, open playbook, submit comment) with a perceived near-instant response for typical mobile and home broadband connections.
- NFR4: The system can maintain consistent responsiveness for at least 10 concurrent active users within one family namespace in MVP.

### Security

- NFR5: The system can enforce namespace isolation for all data operations so that no user can read or modify another family’s data.
- NFR6: The system can enforce role-based authorization for every protected action and content access request.
- NFR7: The system can protect all data in transit using encrypted transport.
- NFR8: The system can protect persisted user and playbook data using encryption at rest.
- NFR9: The system can maintain an auditable record of sensitive administrative actions (role changes, access changes, publish/unpublish actions).
- NFR10: The system can deny unauthorized requests by default and return a safe, non-revealing error response.

### Scalability

- NFR11: MVP architecture can support a transition from single-family deployment to multi-family deployment without requiring a full product rewrite.
- NFR12: The system can support at least 50 family namespaces in a post-MVP phase with no degradation greater than 10% on core read flows compared to baseline.
- NFR13: Data model and service boundaries can support incremental module additions (maintenance, calendar, budget) without breaking existing playbook functionality.

### Accessibility

- NFR14: The system can meet a basic accessibility baseline for MVP across core flows (browse topics, open playbooks, follow steps).
- NFR15: All primary actions can be completed using keyboard-only navigation on supported desktop browsers.
- NFR16: Core text and interactive controls can meet readable contrast standards for normal viewing conditions.
- NFR17: Form inputs and validation states can provide clear labels and understandable error feedback.

### Integration

- NFR18: The system can expose integration-ready interfaces for future calendar synchronization without coupling core playbook functionality to external services.
- NFR19: Integration failures (e.g., external calendar unavailable) can fail gracefully without blocking core product usage.
- NFR20: The system can scope all future integration data exchanges by family namespace to preserve tenant isolation.
