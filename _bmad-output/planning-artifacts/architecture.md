---
stepsCompleted: [1, 2, 3, 4, 5, 6, 7, 8]
inputDocuments:
  - /Users/ilchebedelovski/Development/projects/github.com/ilchebedelovski/homeapp/_bmad-output/planning-artifacts/prd.md
workflowType: 'architecture'
project_name: 'homeapp'
user_name: 'ilche'
date: 'March 23, 2026'
lastStep: 8
status: 'complete'
completedAt: 'March 23, 2026'
---

# Architecture Decision Document

_This document builds collaboratively through step-by-step discovery. Sections are appended as we work through each architectural decision together._

## Project Context Analysis

### Requirements Overview

**Functional Requirements:**
The product requires a tenant-scoped family knowledge system centered on topic-based playbooks. MVP capabilities are Admin/Member identity and role operations, topic and playbook lifecycle management, playbook discovery/execution, and strict namespace isolation. Post-MVP capabilities include Kid-role restrictions and collaborative feedback/comment flows. Future capabilities include notifications, calendar-linked planning, maintenance intelligence, and budgeting modules.

**Non-Functional Requirements:**
Architecture is driven by strict security isolation, role-aware authorization, measurable responsiveness, integration fault tolerance, and future scalability from single-family MVP to multi-family operation. Accessibility baseline and mobile-first usability are explicit quality constraints.

**Scale & Complexity:**
Project complexity is medium due to the combination of multi-tenant data boundaries, role policies, extensibility requirements, and evolving module roadmap.

- Primary domain: full-stack web application (SPA + API + persistence)
- Complexity level: medium
- Estimated architectural components: 8-10

### Technical Constraints & Dependencies

- Namespace isolation is mandatory across all data operations.
- All access control decisions must combine role permissions and namespace membership.
- MVP is single-family deployment, but data model and service boundaries must support multi-family evolution.
- SEO is out of scope for MVP.
- Real-time collaboration is out of scope for MVP, but architecture should preserve a path for future event-driven features.
- Integration design must tolerate external dependency failures without breaking core playbook usage.

### Cross-Cutting Concerns Identified

- Authentication and identity lifecycle
- Authorization and policy enforcement
- Tenant/namespace isolation guarantees
- Audit logging for sensitive administrative actions
- Performance consistency for core read/write flows
- Accessibility baseline across core interaction flows
- Integration boundary design for future calendar and notification modules

## Starter Template Evaluation

### Primary Technology Domain

Full-stack web application (Python API + React SPA) based on project requirements and technical preferences.

### Starter Options Considered

1. FastAPI Full-Stack Template (fastapi/full-stack-fastapi-template)
- Purpose-built Python + React full-stack starter
- Includes FastAPI, PostgreSQL/SQLModel, React + TypeScript + Vite, Tailwind, Docker Compose, JWT auth, tests
- Active maintenance (recent updates, active releases, large adoption)
- Good fit for namespace-isolated multi-tenant architecture and future module growth

2. Split Starter Approach (Vite + React frontend + custom FastAPI backend)
- Frontend scaffold with current Vite CLI
- Backend scaffold separately (manual FastAPI setup)
- Maximum flexibility, but more architectural decisions and setup overhead upfront
- Better for teams wanting total control from day one

3. Next.js/T3 ecosystem starters (comparison only)
- Excellent for TypeScript full-stack workflows
- Not aligned with your Python-backend preference
- Excluded from recommendation

### Selected Starter: FastAPI Full-Stack Template

Rationale for selection:
- Best alignment with your stack preference: Python + React
- Includes production-grade defaults that reduce solo-builder setup burden
- Already encodes many baseline security and DX decisions
- Supports iterative modular growth without forcing early overengineering

Initialization command:

```bash
copier copy https://github.com/fastapi/full-stack-fastapi-template homeapp --trust
```

Alternative (if you prefer direct clone):
```bash
git clone https://github.com/fastapi/full-stack-fastapi-template.git homeapp
```

Architectural Decisions Provided by Starter:

Language & Runtime:
- Python backend (FastAPI) + TypeScript frontend (React)

Styling Solution:
- Tailwind CSS + component system defaults

Build Tooling:
- Vite-based frontend pipeline + containerized backend workflow

Testing Framework:
- Backend pytest + frontend/e2e tooling included by template defaults

Code Organization:
- Clear backend/frontend separation with API-first design

Development Experience:
- Docker Compose workflows, environment scaffolding, CI-oriented layout

Note: Project initialization with the selected starter should be your first implementation story.

## Core Architectural Decisions

### Decision Priority Analysis

**Critical Decisions (Block Implementation):**
- PostgreSQL as primary datastore
- SQLModel + Pydantic data modeling and validation
- Alembic migrations for schema evolution
- JWT-based authentication
- Role + namespace-scoped authorization on every protected operation
- REST JSON API with OpenAPI documentation
- React TypeScript SPA architecture
- OpenTelemetry-based observability baseline
- Docker-based environment and deployment baseline

**Important Decisions (Shape Architecture):**
- No Redis in MVP (defer caching infra)
- Standardized API error envelope
- Basic rate limiting guard in MVP
- TanStack Query for server-state management
- GitHub Actions for CI/CD pipeline
- Structured logging with OTEL export path

**Deferred Decisions (Post-MVP):**
- Real-time event transport (WebSocket/SSE)
- Dedicated distributed cache layer (Redis)
- Multi-region deployment strategy
- Advanced traffic shaping and autoscaling policy

### Data Architecture

- **Database:** PostgreSQL
- **Modeling:** SQLModel entities + Pydantic request/response schemas
- **Migrations:** Alembic
- **Caching strategy:** No external cache in MVP; optimize query patterns and indexes first
- **Tenant boundary rule:** Every domain entity carries `family_namespace_id` and all data access is namespace-scoped

**Rationale:**
- Strong fit with FastAPI starter and your Python preference
- Stable relational constraints for tenant isolation and role-governed data access
- Low operational complexity for solo development

### Authentication & Security

- **Authentication method:** Email/password + JWT access tokens
- **Authorization pattern:** Policy checks combine role permissions and namespace membership
- **Security middleware:** Central auth middleware + per-endpoint policy guards
- **Encryption approach:** TLS in transit; encrypted volumes/backups at rest
- **Audit scope:** Capture sensitive admin actions (role updates, access changes, publish/unpublish)

**Rationale:**
- Aligns directly with PRD isolation and governance requirements
- Keeps authorization explicit and testable at service boundary level

### API & Communication Patterns

- **API style:** REST JSON
- **API documentation:** OpenAPI/Swagger generated from FastAPI
- **Error handling:** Consistent structured error format across endpoints
- **Rate limiting:** Basic per-IP/per-user controls in MVP
- **Service communication:** Monolith-style module boundaries in MVP with clear internal interfaces for future extraction

**Rationale:**
- Maximizes delivery speed while preserving future modularity
- Keeps developer workflow and client integration straightforward

### Frontend Architecture

- **Frontend mode:** React + TypeScript SPA
- **State strategy:** TanStack Query for server-state; local UI state via hooks/context
- **Routing:** SPA routing via starter baseline
- **Validation approach:** Typed DTO contracts aligned with backend schemas
- **Performance baseline:** Lean bundles, route-level code splitting where needed

**Rationale:**
- Matches your SPA requirement and React preference
- Reduces accidental complexity while preserving extensibility

### Infrastructure & Deployment

- **Environment strategy:** Docker Compose for local + initial deployment baseline
- **CI/CD:** GitHub Actions (lint, tests, build checks)
- **Config management:** Environment-specific configuration via `.env` + secrets
- **Monitoring/observability:** OpenTelemetry instrumentation in backend (and frontend where relevant), with OTEL Collector pipeline for export/processing
- **Logging/metrics/traces:** Standardized OTEL semantic conventions with backend-first rollout in MVP

**Rationale:**
- OTEL gives vendor-neutral telemetry and future backend flexibility
- Collector pattern allows retries/batching/filtering outside app code
- Strong operational foundation without overcommitting to a specific observability vendor

### Decision Impact Analysis

**Implementation Sequence:**
1. Initialize project from selected starter
2. Enforce namespace-aware data model and migrations
3. Implement auth + role/namespace policy layer
4. Build core REST APIs with error contract
5. Implement SPA core flows and state management
6. Add OTEL instrumentation and Collector pipeline
7. Add CI/CD checks and deployment baseline hardening

**Cross-Component Dependencies:**
- Authorization depends on both identity claims and tenant-scoped data model
- API contracts and frontend state strategy depend on shared schema discipline
- OTEL instrumentation depends on stable API/service boundaries and consistent error/log conventions
- Future multi-family scaling depends on strict namespace enforcement in all layers from day one

## Implementation Patterns & Consistency Rules

### Pattern Categories Defined

Critical conflict points identified: 7 areas where AI agents could diverge (naming, API format, tenant checks, state patterns, errors, tests, observability).

### Naming Patterns

Database naming conventions:
- Tables: plural snake_case (examples: `users`, `family_namespaces`, `playbooks`)
- Columns: snake_case (example: `family_namespace_id`)
- Foreign keys: `<entity>_id` (example: `created_by_user_id`)
- Indexes: `idx_<table>_<column>` (example: `idx_playbooks_family_namespace_id`)

API naming conventions:
- Endpoints: plural kebab-case resources under `/api/v1` (example: `/api/v1/playbooks`)
- Path params: `{resource_id}` style in docs, UUID/string in payloads
- Query params: snake_case (example: `topic_id`, `updated_after`)
- Headers: standard HTTP headers + `Authorization: Bearer <token>`

Code naming conventions:
- Python: modules/functions/variables `snake_case`, classes `PascalCase`
- React/TS: components `PascalCase`, hooks `camelCase` prefixed with `use`
- File names:
  - Backend Python files: `snake_case.py`
  - Frontend component files: `PascalCase.tsx`
  - Frontend utility/service files: `camelCase.ts` or `kebab-case.ts` (pick one globally)

### Structure Patterns

Project organization:
- Feature-first modules in backend (`auth`, `users`, `topics`, `playbooks`, `namespaces`)
- Co-located frontend feature folders with shared UI in `components/shared`
- Tests:
  - Backend: mirrored structure under `backend/tests`
  - Frontend: co-located `*.test.ts(x)` for unit/component tests

File structure patterns:
- API schemas in dedicated `schemas` layer
- DB models in dedicated `models` layer
- Route handlers thin; business logic in service layer
- Repository/data access layer separated for tenant-safe querying

### Format Patterns

API response formats:
- Success envelope:
  - `{ "data": <payload>, "meta": {...optional} }`
- Error envelope:
  - `{ "error": { "code": "STRING_CODE", "message": "human readable", "details": {...optional} } }`

Data exchange formats:
- JSON fields: snake_case in API payloads for backend consistency
- Date/time: ISO-8601 UTC strings
- Booleans: true/false
- Nulls: explicit `null` (avoid omitted fields unless optional by contract)

### Communication Patterns

Event system patterns (future-ready):
- Event names: dot notation past tense (example: `playbook.published`, `member.invited`)
- Event payload must include `family_namespace_id`
- Event schema version field included for forward compatibility

State management patterns:
- Server state only through TanStack Query
- UI state local by default; promote to context only when shared across routes
- No direct mutation of cached query data without query client APIs

### Process Patterns

Error handling patterns:
- Backend maps domain errors to standard error envelope + stable `code`
- Auth/tenant violations return explicit authorization errors without leaking entity existence
- Log technical diagnostics internally; user-facing messages remain concise and safe

Loading state patterns:
- Every async UI flow has explicit loading, success, and error states
- Button-level loading for mutations; page-level skeleton/loading for route fetches
- No silent failures

### Tenant Isolation Rule (Non-Negotiable)

All AI agents MUST:
- Include `family_namespace_id` scope in every domain query/mutation except identity bootstrap flows
- Apply authorization checks as: authentication -> role check -> namespace check -> resource ownership/visibility check
- Treat cross-namespace access as security defect severity-high

### Observability Patterns (OTEL)

All AI agents MUST:
- Emit traces for API request lifecycle and service-layer operations
- Emit metrics for request count, latency, error rate, and authz denials
- Include `family_namespace_id` only where policy allows and never expose sensitive identifiers in logs
- Use OTEL semantic conventions and route telemetry through OTEL Collector pipeline

### Enforcement Guidelines

Pattern enforcement:
- Pre-commit lint + format checks
- CI contract tests for API envelope and tenant isolation
- PR checklist includes “pattern compliance” and “tenant-safety” verification
- Violations must be fixed before merge; patterns evolve only through explicit architecture updates

### Pattern Examples

Good examples:
- `GET /api/v1/playbooks?topic_id=...` returns `{data:[...]}`
- Service method signature includes namespace context
- DB query always filters by `family_namespace_id`

Anti-patterns:
- Mixing `camelCase` and `snake_case` in API payloads
- Returning raw exception traces to clients
- Queries without namespace filtering
- Frontend fetching bypassing shared API client/contract layer

## Project Structure & Boundaries

### Complete Project Directory Structure
```text
homeapp/
├── README.md
├── .gitignore
├── .editorconfig
├── .env.example
├── compose.yml
├── compose.override.yml
├── .github/
│   └── workflows/
│       ├── ci.yml
│       └── security.yml
├── docs/
│   ├── architecture/
│   ├── api/
│   └── adr/
├── infra/
│   ├── otel/
│   │   ├── collector-config.yaml
│   │   └── dashboards/
│   └── scripts/
├── backend/
│   ├── pyproject.toml
│   ├── alembic.ini
│   ├── alembic/
│   │   ├── env.py
│   │   ├── script.py.mako
│   │   └── versions/
│   ├── app/
│   │   ├── main.py
│   │   ├── core/
│   │   │   ├── config.py
│   │   │   ├── security.py
│   │   │   ├── logging.py
│   │   │   ├── telemetry.py
│   │   │   └── errors.py
│   │   ├── api/
│   │   │   ├── deps.py
│   │   │   ├── error_handlers.py
│   │   │   └── v1/
│   │   │       ├── router.py
│   │   │       ├── auth.py
│   │   │       ├── users.py
│   │   │       ├── namespaces.py
│   │   │       ├── topics.py
│   │   │       └── playbooks.py
│   │   ├── models/
│   │   │   ├── base.py
│   │   │   ├── user.py
│   │   │   ├── namespace.py
│   │   │   ├── topic.py
│   │   │   ├── playbook.py
│   │   │   └── role_assignment.py
│   │   ├── schemas/
│   │   │   ├── common.py
│   │   │   ├── auth.py
│   │   │   ├── user.py
│   │   │   ├── namespace.py
│   │   │   ├── topic.py
│   │   │   └── playbook.py
│   │   ├── repositories/
│   │   │   ├── base.py
│   │   │   ├── user_repository.py
│   │   │   ├── namespace_repository.py
│   │   │   ├── topic_repository.py
│   │   │   └── playbook_repository.py
│   │   ├── services/
│   │   │   ├── auth_service.py
│   │   │   ├── user_service.py
│   │   │   ├── namespace_service.py
│   │   │   ├── topic_service.py
│   │   │   └── playbook_service.py
│   │   └── policies/
│   │       ├── authorization.py
│   │       └── tenant_scope.py
│   └── tests/
│       ├── conftest.py
│       ├── unit/
│       ├── integration/
│       ├── contract/
│       └── security/
└── frontend/
    ├── package.json
    ├── tsconfig.json
    ├── vite.config.ts
    ├── index.html
    ├── src/
    │   ├── main.tsx
    │   ├── app/
    │   │   ├── App.tsx
    │   │   ├── routes.tsx
    │   │   ├── providers.tsx
    │   │   └── query-client.ts
    │   ├── shared/
    │   │   ├── api/
    │   │   │   ├── client.ts
    │   │   │   ├── error-parser.ts
    │   │   │   └── contracts.ts
    │   │   ├── ui/
    │   │   ├── hooks/
    │   │   ├── utils/
    │   │   └── telemetry/
    │   │       └── otel.ts
    │   ├── features/
    │   │   ├── auth/
    │   │   ├── topics/
    │   │   ├── playbooks/
    │   │   ├── namespaces/
    │   │   └── users/
    │   └── styles/
    │       └── index.css
    └── tests/
        ├── unit/
        ├── component/
        └── e2e/
```

### Architectural Boundaries

API boundaries:
- External boundary: `backend/app/api/v1/*` only
- Service boundary: route handlers call `services/*`, never repositories directly
- Auth boundary: `api/deps.py` + `policies/*` enforce auth then tenant scope
- Version boundary: all public APIs under `/api/v1`

Component boundaries:
- Frontend feature modules in `frontend/src/features/*`
- Shared UI and infra only in `frontend/src/shared/*`
- Feature modules cannot directly import from other feature internals

Service boundaries:
- Domain service per capability area (`auth`, `users`, `namespaces`, `topics`, `playbooks`)
- Repository layer owns persistence concerns
- Policy layer owns authorization and tenant scope enforcement

Data boundaries:
- Every tenant-owned table includes `family_namespace_id`
- Repository queries always include namespace filters
- Migration layer (`alembic/versions`) is the only schema-change path

### Requirements to Structure Mapping

Feature mapping:
- Identity/Roles/Namespace FRs -> `backend/app/api/v1/auth.py`, `users.py`, `namespaces.py`, corresponding services/repositories/schemas/models
- Topic/Playbook lifecycle FRs -> `topics.py`, `playbooks.py` and matching frontend `features/topics`, `features/playbooks`
- Cross-namespace governance FRs -> `backend/app/policies/tenant_scope.py`, `policies/authorization.py`, `tests/security`
- Integration readiness FRs -> `infra/otel`, `backend/app/core/telemetry.py`, `frontend/src/shared/telemetry`

Cross-cutting concerns:
- Error envelope consistency -> `backend/app/core/errors.py`, `api/error_handlers.py`, `frontend/src/shared/api/error-parser.ts`
- Observability (OTEL) -> `backend/app/core/telemetry.py`, `infra/otel/collector-config.yaml`, `frontend/src/shared/telemetry/otel.ts`
- API contract discipline -> `backend/app/schemas/*` and `frontend/src/shared/api/contracts.ts`

### Integration Points

Internal communication:
- Frontend -> API via shared API client (`frontend/src/shared/api/client.ts`)
- API routes -> services -> repositories
- Services emit telemetry and domain events (future extension point)

External integrations:
- OTEL Collector endpoint for traces/metrics/logs
- Future Google Calendar adapter (post-MVP) under new integration module

Data flow:
- Request enters API -> auth check -> role + tenant policy check -> service logic -> repository query scoped by namespace -> response envelope
- Frontend consumes normalized `data/error` envelope through shared parser

### File Organization Patterns

Configuration files:
- Root-level deployment/dev configs (`compose.yml`, `.env.example`)
- Backend runtime config in `backend/app/core/config.py`
- Frontend runtime config in Vite env and provider wiring

Source organization:
- Backend feature-first with strict layering (api -> service -> repository -> model)
- Frontend feature-first with shared platform layer

Test organization:
- Backend:
  - unit for service logic
  - integration for API/database behavior
  - contract for response format
  - security for tenant/auth isolation
- Frontend:
  - unit/component tests per feature
  - e2e for key user journeys

Asset organization:
- Frontend static assets in `frontend/public` (if added)
- Infra observability configs in `infra/otel`
- Architecture docs and ADRs in `docs/architecture` and `docs/adr`

### Development Workflow Integration

Development server structure:
- Local startup through Docker Compose with backend, frontend, db, collector
- Backend and frontend can run independently for focused development

Build process structure:
- Backend build/test in Python toolchain
- Frontend build/test in Node toolchain
- CI validates lint, tests, security checks, and contract checks

Deployment structure:
- Containerized deployment path with explicit env separation
- OTEL collector remains a first-class deployment component
- Namespace isolation checks treated as deployment gates via security tests

## Architecture Validation Results

### Coherence Validation ✅

Decision compatibility:
- Selected stack is internally compatible: FastAPI + PostgreSQL + SQLModel/Pydantic + React SPA + OTEL.
- Security model (JWT + role + namespace scope) aligns with data model and API boundaries.
- OTEL monitoring choice integrates cleanly with backend-first rollout and collector-based export pipeline.

Pattern consistency:
- Naming, structure, and response format patterns are aligned across backend and frontend.
- Tenant-isolation rule is consistently represented in data access, policy checks, and test structure.
- Error-handling and loading-state patterns are compatible with selected API and frontend architecture.

Structure alignment:
- Proposed project tree supports all major decisions and implementation patterns.
- Service/repository/policy boundaries are explicit and enforceable.
- Integration points are clearly separated for internal communication and future external adapters.

### Requirements Coverage Validation ✅

Epic/feature coverage:
- Core playbook lifecycle, topic management, role-governed access, and namespace isolation are fully supported.
- Post-MVP features (Kid role, comments, integrations) have reserved architectural extension points.

Functional requirements coverage:
- All FR categories have direct architectural support:
  - Identity/roles/namespaces
  - Topic/playbook lifecycle
  - Discovery/execution flows
  - Cross-namespace governance
  - Evolution/integration readiness

Non-functional requirements coverage:
- Performance: covered by API/frontend structure, caching deferral strategy, and optimization boundaries.
- Security: covered by layered authZ + tenant filters + audit strategy.
- Scalability: covered by modular boundaries and multi-family-ready data model.
- Accessibility: covered by frontend structure and consistency patterns.
- Integration: covered by explicit adapter/integration boundaries and fault-tolerance stance.

### Implementation Readiness Validation ✅

Decision completeness:
- Critical decisions are documented with rationale and implementation impact.
- OTEL observability is explicitly defined as a baseline standard.

Structure completeness:
- Directory structure is concrete and implementation-oriented (not placeholder-level).
- Component/service/data boundaries are specified and mappable to work units.

Pattern completeness:
- High-risk conflict points for AI agents are addressed with enforceable conventions.
- Anti-patterns and mandatory rules are defined for consistency.

### Gap Analysis Results

Critical gaps:
- None identified.

Important gaps:
- Add explicit frontend filename convention decision between `camelCase.ts` vs `kebab-case.ts` for utilities/services to remove remaining ambiguity.

Nice-to-have gaps:
- Add ADR template + first ADR covering tenant isolation enforcement strategy.
- Add API contract test examples for `data/error` envelopes in architecture appendix.

### Validation Issues Addressed

- Scope alignment issue previously resolved (MVP vs post-MVP features).
- Monitoring preference updated and embedded: OTEL-first observability approach.

### Architecture Completeness Checklist

✅ Requirements Analysis
- [x] Project context analyzed
- [x] Scale/complexity assessed
- [x] Constraints identified
- [x] Cross-cutting concerns mapped

✅ Architectural Decisions
- [x] Critical decisions documented
- [x] Stack specified
- [x] Integration patterns defined
- [x] Performance/security considerations addressed

✅ Implementation Patterns
- [x] Naming conventions established
- [x] Structure patterns defined
- [x] Communication patterns specified
- [x] Process patterns documented

✅ Project Structure
- [x] Complete directory structure defined
- [x] Component boundaries established
- [x] Integration points mapped
- [x] Requirements-to-structure mapping completed

### Architecture Readiness Assessment

Overall status: READY FOR IMPLEMENTATION
Confidence level: HIGH

Key strengths:
- Strong tenant-isolation architecture
- Clear layering and enforcement boundaries
- Good AI-agent consistency safeguards
- OTEL-based observability baseline from the start

Areas for future enhancement:
- Real-time/event infrastructure when product requires it
- Redis/distributed caching when usage profile justifies it
- Expanded integration adapter framework post-MVP

### Implementation Handoff

AI agent guidelines:
- Apply role + namespace checks on every protected read/write path.
- Keep API envelopes and naming conventions consistent.
- Respect service/repository/policy boundaries.
- Instrument backend flows with OTEL from first implementation slices.

First implementation priority:
- Initialize from selected starter and establish tenant-safe core path:
  namespace -> auth -> topic -> playbook create/read flows.
