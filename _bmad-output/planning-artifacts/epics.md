---
stepsCompleted: [step-01-validate-prerequisites, step-02-design-epics, step-03-create-stories, step-04-final-validation]
inputDocuments:
  - /Users/ilchebedelovski/Development/projects/github.com/ilchebedelovski/homeapp/_bmad-output/planning-artifacts/prd.md
  - /Users/ilchebedelovski/Development/projects/github.com/ilchebedelovski/homeapp/_bmad-output/planning-artifacts/architecture.md
workflowType: 'epics-and-stories'
project_name: 'homeapp'
user_name: 'ilche'
date: 'March 23, 2026'
---

# homeapp - Epic Breakdown

## Overview

This document provides the complete epic and story breakdown for homeapp, decomposing the requirements from the PRD and Architecture requirements into implementable stories.

## Requirements Inventory

### Functional Requirements

FR1: A family admin can create and manage a family namespace.
FR2: The system can associate all users, topics, playbooks, comments, and metadata with exactly one family namespace.
FR3: A family admin can invite and remove family members within their namespace.
FR4: A family admin can assign and change user roles within their namespace.
FR5: The system can support at least Admin and Member roles in MVP.
FR6: The system can support a Kid role as a post-MVP capability.
FR7: The system can prevent users from accessing data outside their own family namespace.
FR8: A user can authenticate and access only the namespace they belong to.
FR9: A family admin can manage namespace-level member access without requiring platform-level administration.
FR10: A family admin can create, rename, and organize topics for household domains.
FR11: A family admin can create a new playbook under a selected topic.
FR12: A family admin can edit existing playbook content.
FR13: A family admin can publish a playbook for member consumption.
FR14: A family admin can unpublish or archive a playbook.
FR15: A family admin can define visibility rules for each playbook by role.
FR16: The system can retain playbook history and updates as reusable household knowledge.
FR17: A family admin can maintain multiple playbooks per topic.
FR18: A member can browse available topics within their family namespace.
FR19: A member can view a list of playbooks they are authorized to access.
FR20: A member can open and follow a playbook step-by-step.
FR21: The system can restrict unauthorized users from opening protected playbooks.
FR22: The system can present an understandable access-denied response when content is restricted.
FR23: A user can return to previously used playbooks for recurring tasks.
FR24: The system can support playbook usage on desktop and mobile browsers.
FR25: (Post-MVP) An authorized member can add comments to a playbook.
FR26: (Post-MVP) An authorized member can submit improvement suggestions for a playbook.
FR27: (Post-MVP) A family admin can review member comments and suggestions.
FR28: (Post-MVP) A family admin can update playbooks based on submitted feedback.
FR29: (Post-MVP) The system can preserve discussion context linked to the relevant playbook.
FR30: (Post-MVP) The system can keep comments and suggestions scoped to the same family namespace as the playbook.
FR31: The system can enforce namespace isolation for all read and write operations.
FR32: The system can ensure role permissions are evaluated together with namespace membership.
FR33: The system can prevent cross-namespace search, browsing, and retrieval.
FR34: The system can scope administrative authority to a single family namespace.
FR35: The system can support future multi-family operation while keeping tenant boundaries intact.
FR36: The system can support a phased rollout approach with single-family MVP and future multi-family expansion.
FR37: The system can support future notifications related to playbooks and household tasks.
FR38: The system can support future calendar-linked task planning capabilities.
FR39: The system can support future maintenance-tracking modules that build on existing playbooks.
FR40: The system can support future budget and financial planning modules within the same family knowledge platform.

### NonFunctional Requirements

NFR1: The system can display topic and playbook lists within 2 seconds for 95% of requests under normal household usage conditions.
NFR2: The system can open a playbook detail view within 2 seconds for 95% of requests under normal household usage conditions.
NFR3: The system can complete core interactions (open topic, open playbook, submit comment) with a perceived near-instant response for typical mobile and home broadband connections.
NFR4: The system can maintain consistent responsiveness for at least 10 concurrent active users within one family namespace in MVP.
NFR5: The system can enforce namespace isolation for all data operations so that no user can read or modify another family's data.
NFR6: The system can enforce role-based authorization for every protected action and content access request.
NFR7: The system can protect all data in transit using encrypted transport.
NFR8: The system can protect persisted user and playbook data using encryption at rest.
NFR9: The system can maintain an auditable record of sensitive administrative actions (role changes, access changes, publish/unpublish actions).
NFR10: The system can deny unauthorized requests by default and return a safe, non-revealing error response.
NFR11: MVP architecture can support a transition from single-family deployment to multi-family deployment without requiring a full product rewrite.
NFR12: The system can support at least 50 family namespaces in a post-MVP phase with no degradation greater than 10% on core read flows compared to baseline.
NFR13: Data model and service boundaries can support incremental module additions (maintenance, calendar, budget) without breaking existing playbook functionality.
NFR14: The system can meet a basic accessibility baseline for MVP across core flows (browse topics, open playbooks, follow steps).
NFR15: All primary actions can be completed using keyboard-only navigation on supported desktop browsers.
NFR16: Core text and interactive controls can meet readable contrast standards for normal viewing conditions.
NFR17: Form inputs and validation states can provide clear labels and understandable error feedback.
NFR18: The system can expose integration-ready interfaces for future calendar synchronization without coupling core playbook functionality to external services.
NFR19: Integration failures (e.g., external calendar unavailable) can fail gracefully without blocking core product usage.
NFR20: The system can scope all future integration data exchanges by family namespace to preserve tenant isolation.

### Additional Requirements

- Project starter requirement: initialize from the FastAPI full-stack template (`copier copy https://github.com/fastapi/full-stack-fastapi-template homeapp --trust`) as the first implementation story.
- Technology baseline: FastAPI backend, React TypeScript SPA frontend, PostgreSQL, SQLModel, Alembic.
- API contract requirement: REST JSON under `/api/v1` with standardized success/error response envelopes.
- Security requirement: role + namespace authorization checks on every protected operation.
- Tenant-safety requirement: all tenant-owned entities and queries must be scoped by `family_namespace_id`.
- Observability requirement: OTEL traces/metrics/logs via OTEL Collector pipeline.
- Testing requirement: contract tests for API envelopes, security tests for cross-namespace isolation.
- Infrastructure requirement: Docker Compose local stack and GitHub Actions CI pipeline.
- Scope requirement: MVP remains single-family deployment with architecture supporting future multi-family expansion.
- Deferred architecture requirement: Redis and real-time communication are explicitly post-MVP.

### UX Design Requirements

No UX design document was provided for extraction in this run.

### FR Coverage Map

FR1: Epic 1 - Family workspace creation/management
FR2: Epic 1 - Namespace ownership for all entities
FR3: Epic 1 - Member invitation/removal
FR4: Epic 1 - Role assignment and changes
FR5: Epic 1 - Admin/Member MVP role baseline
FR6: Epic 5 - Post-MVP role model expansion (Kid role)
FR7: Epic 1 - Cross-namespace access prevention
FR8: Epic 1 - Namespace-bound authenticated access
FR9: Epic 1 - Namespace-scoped administration
FR10: Epic 2 - Topic creation/organization
FR11: Epic 2 - Playbook creation
FR12: Epic 2 - Playbook editing
FR13: Epic 2 - Playbook publishing
FR14: Epic 2 - Playbook unpublish/archive
FR15: Epic 2 - Role-based playbook visibility rules
FR16: Epic 2 - Playbook knowledge retention
FR17: Epic 2 - Multiple playbooks per topic
FR18: Epic 3 - Topic browsing for members
FR19: Epic 3 - Authorized playbook listing
FR20: Epic 3 - Step-by-step playbook execution
FR21: Epic 3 - Unauthorized access blocking
FR22: Epic 3 - Clear access-denied response
FR23: Epic 3 - Return to previously used playbooks
FR24: Epic 3 - Desktop/mobile playbook usage
FR25: Epic 4 - Member comments on playbooks
FR26: Epic 4 - Member suggestions on playbooks
FR27: Epic 4 - Admin review of feedback
FR28: Epic 4 - Admin updates from feedback
FR29: Epic 4 - Discussion context preservation
FR30: Epic 4 - Namespace-scoped feedback
FR31: Epic 1 - Namespace isolation enforcement
FR32: Epic 1 - Role+namespace permission evaluation
FR33: Epic 1 - Cross-namespace search/browse prevention
FR34: Epic 1 - Namespace-only admin authority
FR35: Epic 5 - Multi-family-safe platform evolution
FR36: Epic 1 - Phased rollout path (single-family to multi-family ready)
FR37: Epic 5 - Notifications capability readiness
FR38: Epic 5 - Calendar-linked planning readiness
FR39: Epic 5 - Maintenance module readiness
FR40: Epic 5 - Budget/financial module readiness

## Epic List

### Epic 1: Family Workspace, Identity, and Access Control
Deliver a secure single-family workspace where admins and members can authenticate, be managed, and access only authorized family data.
**FRs covered:** FR1, FR2, FR3, FR4, FR5, FR7, FR8, FR9, FR31, FR32, FR33, FR34, FR36

### Epic 2: Topic and Playbook Authoring
Enable admins to create and maintain structured household knowledge through topics and playbooks with role-based visibility controls.
**FRs covered:** FR10, FR11, FR12, FR13, FR14, FR15, FR16, FR17

### Epic 3: Playbook Discovery and Execution Experience
Enable members to discover, access, and execute authorized playbooks across web/mobile with clear restricted-content behavior.
**FRs covered:** FR18, FR19, FR20, FR21, FR22, FR23, FR24

### Epic 4: Collaborative Knowledge Improvement (Post-MVP)
Enable members to contribute feedback and admins to continuously improve playbooks through structured comments and suggestions.
**FRs covered:** FR25, FR26, FR27, FR28, FR29, FR30

### Epic 5: Platform Expansion and Integration Readiness (Post-MVP)
Expand from single-family MVP into multi-family scale with integration capabilities and new functional modules.
**FRs covered:** FR6, FR35, FR37, FR38, FR39, FR40

## Story Definition of Done: Test Coverage Requirement

This requirement applies to every story in this document.

- Unit tests are required for core business logic introduced or changed by the story.
- Integration tests are required for service, repository, API, and persistence interactions introduced or changed by the story.
- End-to-end (E2E) tests are required for user-facing workflows and critical cross-component flows introduced or changed by the story.
- A story is not considered complete until required test levels for its scope are implemented and passing in CI.

## Epic 1: Family Workspace, Identity, and Access Control

Deliver a secure single-family workspace where admins and members can authenticate, be managed, and access only authorized family data.

### Story 1.1: Set up initial project from starter template

As a developer,
I want to initialize the codebase from the approved starter template,
So that implementation begins on a consistent architectural baseline.

**Implements:** FR36; Additional requirement: project starter initialization

**Acceptance Criteria:**

**Given** the repository is ready for implementation
**When** the starter initialization command is executed with project-specific configuration
**Then** backend, frontend, database, and core config scaffolding are created successfully
**And** baseline developer workflows (run, test, lint) execute without blocking errors.

### Story 1.2: Implement Namespace Data Model

As a system administrator,
I want namespace-aware core entities established,
So that all family data can be isolated by design.

**Implements:** FR1, FR2, FR31

**Acceptance Criteria:**

**Given** migration tooling is configured
**When** namespace-aware entities are created and migrated
**Then** core tables include required namespace relationships where applicable
**And** constraints prevent invalid cross-namespace references.

### Story 1.3: Implement Authentication for Admin and Member

As a family user,
I want to authenticate securely,
So that only authorized people can access the family workspace.

**Implements:** FR5, FR8, NFR10

**Acceptance Criteria:**

**Given** valid user credentials
**When** a login request is submitted
**Then** the system returns a valid authenticated session/token response
**And** invalid credentials receive a safe standardized error response.

### Story 1.4: Implement Role and Membership Management

As a family admin,
I want to invite/remove members and assign roles,
So that I can control who participates in the workspace.

**Implements:** FR3, FR4, FR9, FR34

**Acceptance Criteria:**

**Given** an authenticated admin
**When** they invite, remove, or update a member role
**Then** membership and role changes are persisted correctly within the namespace
**And** non-admin users are prevented from performing these actions.

### Story 1.5: Enforce Namespace and Role Authorization Policy

As a platform owner,
I want authorization enforced on every protected operation,
So that data cannot leak across families and role restrictions are respected.

**Implements:** FR7, FR31, FR32, FR33, NFR5, NFR6

**Acceptance Criteria:**

**Given** a protected API request
**When** authorization is evaluated
**Then** access is granted only if both role permissions and namespace membership are valid
**And** unauthorized or cross-namespace requests are denied with safe error responses.

### Story 1.6: Add Security and Isolation Test Suite

As a development team,
I want automated tests for auth and tenant isolation,
So that regressions in critical security rules are caught early.

**Implements:** NFR5, NFR6, NFR10; Additional requirement: security isolation testing

**Acceptance Criteria:**

**Given** the test suite runs in CI
**When** security and isolation tests execute
**Then** positive and negative authorization scenarios are validated
**And** at least one explicit cross-namespace denial case is covered per protected capability group.

## Epic 2: Topic and Playbook Authoring

Enable admins to create and maintain structured household knowledge through topics and playbooks with role-based visibility controls.

### Story 2.1: Create Topic Management API

As a family admin,
I want to create, rename, and organize topics,
So that playbooks can be grouped by household domain.

**Implements:** FR10, FR17

**Acceptance Criteria:**

**Given** an authenticated admin in a namespace
**When** they perform topic create/update/list operations
**Then** topic records are persisted and returned within that namespace only
**And** unauthorized users cannot modify topic data.

### Story 2.2: Create Playbook Authoring API

As a family admin,
I want to create and edit playbooks within topics,
So that household procedures can be documented and maintained.

**Implements:** FR11, FR12

**Acceptance Criteria:**

**Given** an existing topic in the namespace
**When** an admin creates or edits a playbook
**Then** playbook content is saved and linked to the topic
**And** validation errors are returned in the standardized error format.

### Story 2.3: Implement Playbook Publish/Archive Lifecycle

As a family admin,
I want to publish and archive playbooks,
So that members only see content intended for active use.

**Implements:** FR13, FR14, FR16, NFR9

**Acceptance Criteria:**

**Given** an existing playbook
**When** an admin changes lifecycle state (draft/published/archived)
**Then** state transitions are persisted with audit-relevant metadata
**And** archived/unpublished items are excluded from member discovery by default.

### Story 2.4: Implement Role-Based Playbook Visibility Rules

As a family admin,
I want to configure role visibility per playbook,
So that access to specific procedures is appropriately controlled.

**Implements:** FR15, FR32

**Acceptance Criteria:**

**Given** a published playbook
**When** the admin sets allowed roles
**Then** visibility rules are stored and enforced on read operations
**And** users without allowed roles receive restricted-access responses.

### Story 2.5: Add Authoring Flow UI (Admin)

As a family admin,
I want a clear interface to manage topics and playbooks,
So that I can maintain household knowledge without technical friction.

**Implements:** FR10, FR11, FR12, FR13, FR14, FR17, NFR17

**Acceptance Criteria:**

**Given** an authenticated admin session
**When** the admin uses the authoring screens
**Then** they can create/edit/publish/archive playbooks and manage topics end-to-end
**And** loading/error/success states are presented consistently.

## Epic 3: Playbook Discovery and Execution Experience

Enable members to discover, access, and execute authorized playbooks across web/mobile with clear restricted-content behavior.

### Story 3.1: Build Topic and Playbook Discovery API

As a member,
I want to retrieve topics and authorized playbooks,
So that I can quickly find relevant household procedures.

**Implements:** FR18, FR19, NFR1

**Acceptance Criteria:**

**Given** an authenticated member
**When** they request topic and playbook listings
**Then** only namespace-scoped and role-authorized content is returned
**And** response times meet core MVP read expectations under normal load.

### Story 3.2: Build Member Discovery and Reader UI

As a member,
I want to browse topics and open playbooks on web/mobile,
So that I can execute tasks independently when needed.

**Implements:** FR20, FR24, NFR2

**Acceptance Criteria:**

**Given** a member session on desktop or mobile
**When** they browse and open playbooks
**Then** they can navigate and read step-by-step content clearly
**And** UI behavior remains responsive and usable across supported viewport sizes.

### Story 3.3: Implement Restricted-Content UX

As a member without required permissions,
I want clear restricted-access feedback,
So that I understand why content is unavailable.

**Implements:** FR21, FR22, NFR10

**Acceptance Criteria:**

**Given** a member attempts to access a restricted playbook
**When** authorization denies access
**Then** the UI shows a clear, non-revealing access message
**And** no restricted content details are exposed in API or UI responses.

### Story 3.4: Implement Recent/Reusable Playbook Access

As a member,
I want to reopen previously used playbooks,
So that recurring household tasks can be completed faster.

**Implements:** FR23

**Acceptance Criteria:**

**Given** a member has accessed playbooks previously
**When** they return to the app
**Then** a recent-playbook access path is available within authorized scope
**And** inaccessible or archived content is excluded according to visibility/lifecycle rules.

### Story 3.5: Add Accessibility Baseline in Core Member Flows

As a family user,
I want the core experience to be accessible,
So that household members with different abilities can use the app reliably.

**Implements:** NFR14, NFR15, NFR16

**Acceptance Criteria:**

**Given** core discovery and reader screens
**When** keyboard-only navigation and basic accessibility checks are performed
**Then** primary actions are reachable and usable
**And** labels, focus behavior, and error states satisfy defined MVP accessibility baseline.

## Epic 4: Collaborative Knowledge Improvement (Post-MVP)

Enable members to contribute feedback and admins to continuously improve playbooks through structured comments and suggestions.

### Story 4.1: Add Comment and Suggestion Data Model

As a platform owner,
I want feedback entities scoped to playbooks and namespaces,
So that collaboration data remains structured and secure.

**Implements:** FR29, FR30, NFR13

**Acceptance Criteria:**

**Given** post-MVP schema extension is applied
**When** feedback entities are created
**Then** comments/suggestions are linked to playbooks and namespace scope
**And** constraints prevent orphaned or cross-namespace feedback records.

### Story 4.2: Implement Feedback Submission API

As an authorized member,
I want to submit comments and improvement suggestions,
So that I can help improve playbook quality.

**Implements:** FR25, FR26

**Acceptance Criteria:**

**Given** an authorized user and visible playbook
**When** feedback is submitted
**Then** the comment/suggestion is stored with author and timestamp metadata
**And** unauthorized feedback attempts are rejected safely.

### Story 4.3: Implement Admin Feedback Review and Apply Flow

As a family admin,
I want to review feedback and update playbooks,
So that playbooks improve over time from family input.

**Implements:** FR27, FR28

**Acceptance Criteria:**

**Given** feedback exists on a playbook
**When** an admin reviews and applies updates
**Then** playbook revisions are saved and linked to improvement context
**And** feedback visibility remains namespace-scoped.

### Story 4.4: Add Feedback UI for Members and Admins

As a family user,
I want an in-app feedback interface,
So that contribution and review are straightforward.

**Implements:** FR25, FR26, FR27, FR28, NFR17

**Acceptance Criteria:**

**Given** post-MVP feedback features are enabled
**When** members/admins interact with feedback UI
**Then** members can submit and admins can review/manage feedback successfully
**And** loading, validation, and errors follow standardized UI patterns.

## Epic 5: Platform Expansion and Integration Readiness (Post-MVP)

Expand from single-family MVP into multi-family scale with integration capabilities and new functional modules.

### Story 5.1: Introduce Kid Role and Role Matrix Expansion

As a family admin,
I want a Kid role with restricted permissions,
So that age-appropriate access control is enforceable.

**Implements:** FR6

**Acceptance Criteria:**

**Given** role matrix expansion is implemented
**When** a user is assigned the Kid role
**Then** restricted capabilities/content are not accessible to that user
**And** admin/member capabilities remain unaffected.

### Story 5.2: Enable Multi-Family Onboarding and Tenant Operations

As a platform operator,
I want controlled multi-family onboarding,
So that the product can scale beyond a single family while preserving isolation.

**Implements:** FR35, FR36, NFR11, NFR12

**Acceptance Criteria:**

**Given** multi-family mode is enabled
**When** additional families are onboarded
**Then** each family has isolated namespace data and member boundaries
**And** cross-family access attempts continue to fail by policy.

### Story 5.3: Implement Notification Capability Foundation

As a family user,
I want notification hooks for relevant events,
So that I can stay informed about important playbook/task updates.

**Implements:** FR37

**Acceptance Criteria:**

**Given** notification capability is enabled
**When** tracked events occur
**Then** events are emitted through a consistent internal notification interface
**And** notification failures do not block core product workflows.

### Story 5.4: Implement Calendar Integration Adapter Foundation

As a family user,
I want future-ready calendar integration support,
So that household planning can connect to external scheduling tools.

**Implements:** FR38, NFR18, NFR19, NFR20

**Acceptance Criteria:**

**Given** integration adapter boundaries are implemented
**When** calendar sync workflows are invoked
**Then** namespace-scoped integration contracts are used
**And** external integration failures are handled gracefully without core flow disruption.

### Story 5.5: Add Module Framework for Maintenance and Budget Extensions

As a product team,
I want a module extension framework,
So that maintenance and budget capabilities can be added without architecture rewrites.

**Implements:** FR39, FR40, NFR13

**Acceptance Criteria:**

**Given** extension boundaries are defined
**When** a new module is added
**Then** it integrates through established service/repository/policy patterns
**And** existing playbook functionality remains stable and backward-compatible.
