# Story 1.2: Implement Namespace Data Model

Status: review

<!-- Note: Validation is optional. Run validate-create-story for quality check before dev-story. -->

## Story

As a system administrator,
I want namespace-aware core entities established,
so that all family data can be isolated by design.

## Acceptance Criteria

1. Given migration tooling is configured, when namespace-aware entities are created and migrated, then the database contains a `family_namespace` table and namespace-bound core tables carry `family_namespace_id` relationships where applicable.
2. Given existing user and item records may already exist, when the migration runs, then existing data is backfilled safely into a valid namespace and the application remains bootable after migration.
3. Given namespace-aware relationships are required, when constraints are applied, then invalid cross-namespace references are rejected at the database layer instead of relying only on application logic.
4. Given the scaffold baseline from Story 1.1 is working, when namespace-aware models are introduced, then existing bootstrap, CRUD, and API flows continue to work with namespace data and the automated test suite proves isolation-related constraints.

## Tasks / Subtasks

- [x] Add namespace-aware core models in the backend data layer (AC: 1, 3)
  - [x] Add a `FamilyNamespace` SQLModel entity in `backend/app/models.py` using UUID primary keys and naming aligned with architecture guidance.
  - [x] Add non-null `family_namespace_id` fields to namespace-bound entities that already exist in the scaffold, specifically `User` and `Item`.
  - [x] Add SQLModel relationships so `FamilyNamespace` owns users and items, and `Item` retains its owner relationship without breaking current route expectations.
  - [x] Preserve existing scaffold auth fields such as `is_superuser`; do not implement full role or membership management in this story.
- [x] Create a migration that enforces namespace integrity in PostgreSQL (AC: 1, 2, 3)
  - [x] Generate a new Alembic revision under `backend/app/alembic/versions/` for the namespace schema changes.
  - [x] Create the `family_namespace` table with the required columns, primary key, and indexes needed for namespace-scoped access.
  - [x] Backfill existing `user` and `item` rows into a valid default namespace so upgrades work on non-empty databases.
  - [x] Add foreign keys and composite uniqueness or composite foreign-key constraints needed to prevent cross-namespace ownership mismatches, for example preventing an `item.owner_id` from pointing at a user in a different namespace.
  - [x] Ensure the migration downgrade is coherent and does not leave partially removed constraints.
- [x] Update bootstrap and persistence paths to work with namespace-aware data (AC: 2, 4)
  - [x] Update `backend/app/core/db.py:init_db` so initial superuser bootstrap still succeeds after `User` requires a namespace.
  - [x] Update CRUD or helper paths that create users or items so namespace values are assigned consistently instead of leaving nullable gaps.
  - [x] Update the private user creation path and any other direct model instantiation sites that would otherwise fail once `family_namespace_id` becomes required.
  - [x] Keep current scaffold behavior stable enough for Story 1.3 and Story 1.4 to build on top of this data model instead of reworking it.
- [x] Add automated tests that prove namespace constraints and preserve scaffold behavior (AC: 3, 4)
  - [x] Add or update backend tests for model/CRUD behavior so users and items are created with namespace assignments.
  - [x] Add at least one database-backed test that proves invalid cross-namespace references are rejected.
  - [x] Update bootstrap or fixture setup in `backend/tests/conftest.py` and related helpers so the test database initializes cleanly with namespaces.
  - [x] Run the relevant backend test suite plus lint/type checks and confirm no regression from Story 1.1 baseline.
- [x] Record implementation notes in the story record (AC: 2, 4)
  - [x] Document the final namespace schema decisions and any tradeoffs that were intentionally deferred to Stories 1.3 through 1.5.
  - [x] Record the exact migration and validation commands that worked in this repository.

## Dev Notes

### Business Context

- Epic 1 establishes the family workspace, identity, and access-control baseline. This story is the first place where tenant isolation becomes concrete in the schema rather than remaining a planning concept.
- The PRD requires single-family MVP behavior now, but the data model must be ready for future multi-family expansion without redesigning core tables later.
- This story implements FR1, FR2, and FR31 by making namespace ownership explicit in persistent storage.

### Critical Guardrails

- Namespace isolation is a hard requirement. Do not treat `family_namespace_id` as optional on entities that are namespace-bound.
- Prevent cross-namespace references at the database level where possible. Application-layer checks alone are not enough for this story.
- Do not implement invitation workflows, full role management, or endpoint redesign here. Those belong to later stories.
- Do not remove or repurpose scaffold auth fields such as `is_superuser` yet. Later stories can narrow behavior, but Story 1.2 should preserve the starter's working auth baseline.
- Avoid introducing new dependencies unless they are already part of the scaffold toolchain. SQLModel, SQLAlchemy, PostgreSQL, and Alembic are the intended tools.

### Technical Requirements

- Use PostgreSQL, SQLModel, and Alembic as the authoritative schema stack.
- Introduce a `FamilyNamespace` entity and attach namespace ownership to current scaffold entities that represent family data: `User` and `Item`.
- Follow architecture naming rules:
  - tables use plural snake_case names such as `family_namespaces`
  - foreign-key columns use `<entity>_id` naming such as `family_namespace_id`
  - indexes use `idx_<table>_<column>` when named explicitly
- Keep UUID-based identifiers consistent with the current scaffold.
- For cross-namespace integrity, prefer composite constraints that tie `owner_id` and `family_namespace_id` together instead of trusting code paths to keep them aligned.
- Preserve starter bootstrapping: `init_db()` currently creates the first superuser, and that path must still work after this migration.

### Architecture Compliance

- Architecture sequence explicitly calls for namespace-aware data model and migrations immediately after scaffold initialization.
- The tenant boundary rule states that every domain entity carries `family_namespace_id` and all data access is namespace-scoped.
- Authorization in later stories depends on this schema being correct first; do not defer the core namespace columns or integrity rules.
- Keep backend structure aligned with the existing scaffold rather than prematurely splitting into new feature modules during this story.

### File Structure Requirements

- Primary backend files likely affected:
  - `backend/app/models.py`
  - `backend/app/crud.py`
  - `backend/app/core/db.py`
  - `backend/app/api/routes/items.py`
  - `backend/app/api/routes/private.py`
  - `backend/app/alembic/versions/<new_revision>.py`
- Primary backend test files likely affected:
  - `backend/tests/conftest.py`
  - `backend/tests/crud/`
  - `backend/tests/api/routes/`
- Keep migration logic in Alembic revisions, not hidden inside startup code.
- Keep schema types and API-facing schemas in the existing `backend/app/models.py` file unless there is a compelling reason to follow a pre-existing split in the scaffold.

### Library / Framework Requirements

- Use the scaffold's existing SQLModel and Alembic setup; do not swap ORM or migration tools.
- Respect the current FastAPI starter conventions where API schemas and DB models currently co-exist in `backend/app/models.py`.
- Use PostgreSQL-compatible constraints and foreign keys because the project database is PostgreSQL even if some tests execute against the existing test setup abstraction.
- No UX file exists yet, and this story does not need frontend changes beyond preserving current backend contracts.

### Testing Requirements

- Minimum required evidence for this story:
  - migration applies successfully against the configured database
  - backend CRUD/API flows still pass after namespace columns become required
  - at least one negative test proves cross-namespace ownership mismatch is rejected
  - full backend test suite passes
  - backend lint/type checks pass
- Test at the right levels:
  - unit or CRUD-level tests for namespace assignment and create/update behavior
  - integration or DB tests for migration-backed constraints
  - API regression tests where existing routes would otherwise break due to new required fields
- Do not add frontend or E2E coverage unless backend contract changes require it. This is a backend data-model story.

### Previous Story Intelligence

- Story 1.1 established a working scaffold and verified baseline commands. Reuse those exact backend validation paths instead of inventing new ones.
- Story 1.1 exposed one critical bootstrap issue: container tests failed until `backend/tests` was copied into the backend image. Keep containerized backend validation as part of the working baseline.
- Bun was removed in favor of npm during Story 1.1. That package-manager migration is unrelated to this story and should not be revisited here.
- Story 1.1 specifically noted that Story 1.2 risks include migrations, package management, and environment bootstrapping. The concrete implication here is that any required namespace field on `User` must be accounted for in `init_db()` and test fixtures immediately.

### Git Intelligence Summary

- Recent commits show a clean progression: planning artifacts, scaffold bootstrap, then review fixes and story completion.
- The current codebase still follows starter-template layout and conventions; Story 1.2 should extend those patterns rather than refactor them.
- Existing models use UUID primary keys, SQLModel `Relationship`, and timezone-aware `created_at` fields. Match those conventions in new entities.

### Risks / Pitfalls to Avoid

- Adding `family_namespace_id` to `Item` without a constraint tying it to the owner's namespace, which would allow inconsistent rows.
- Making namespace columns nullable long-term just to simplify migration.
- Breaking first-superuser bootstrap because `UserCreate` or direct `User(...)` construction no longer satisfies required fields.
- Relaxing `email` uniqueness or auth behavior without a story requirement. Multi-namespace identity policy can evolve later if needed; do not widen scope here.
- Moving authorization logic into this story. The goal is a sound schema foundation, not full policy enforcement.

### Project Structure Notes

- Backend scaffold currently has only `User` and `Item` as persistent entities. This story should establish the namespace pattern on those entities so later domain tables can follow the same rule.
- The item routes currently authorize by `owner_id`; after this story they should still behave correctly, but the data model must also support future namespace-scoped authorization.
- `backend/tests/conftest.py` currently initializes and tears down `Item` then `User`. If `FamilyNamespace` is added with foreign-key relationships, cleanup order may need to include namespace deletion after dependent rows.

### References

- Epic story source: `_bmad-output/planning-artifacts/epics.md` under `Story 1.2: Implement Namespace Data Model`
- Epic context: `_bmad-output/planning-artifacts/epics.md` under `Epic 1: Family Workspace, Identity, and Access Control`
- PRD namespace constraints: `_bmad-output/planning-artifacts/prd.md` under `Technical Constraints` and `Risk Mitigations`
- Architecture data rules: `_bmad-output/planning-artifacts/architecture.md` under `Data Architecture`
- Architecture implementation order: `_bmad-output/planning-artifacts/architecture.md` under `Decision Impact Analysis`
- Architecture consistency rules: `_bmad-output/planning-artifacts/architecture.md` under `Naming Patterns` and `Structure Patterns`
- Current scaffold baseline: `_bmad-output/implementation-artifacts/1-1-set-up-initial-project-from-starter-template.md`

## Dev Agent Record

### Agent Model Used

GPT-5.3-Codex

### Debug Log References

- Story created from Epic 1 backlog item after Story 1.1 was moved to `done`.
- Reviewed PRD and architecture requirements for namespace isolation, PostgreSQL schema design, SQLModel usage, and Alembic migrations.
- Reviewed current scaffold models, migrations, CRUD code, and item/private routes to identify concrete breakpoints once `family_namespace_id` becomes required.
- Captured Story 1.1 learnings so bootstrap paths, test fixtures, and containerized backend validation remain part of the implementation guide.
- Implemented namespace-aware schema: added `FamilyNamespace`, non-null `family_namespace_id` on `User` and `Item`, and composite owner/namespace integrity relationships in `backend/app/models.py`.
- Added migration `4f5dd0a1f0e7_add_family_namespace_model.py` creating `family_namespace`, backfilling existing `user` and `item` rows, and enforcing composite FK integrity (`owner_id`, `family_namespace_id`) on `item`.
- Updated runtime paths to keep bootstrap and API behavior working: `backend/app/crud.py`, `backend/app/core/db.py`, `backend/app/api/routes/items.py`, and `backend/app/api/routes/private.py`.
- Added namespace-focused tests and fixture updates: new `backend/tests/crud/test_namespace.py`, updates in `backend/tests/conftest.py`, `backend/tests/api/routes/test_private.py`, `backend/tests/api/routes/test_login.py`, and `backend/tests/crud/test_user.py`.
- Final validation rerun completed with Docker restored:
  - `docker compose run --rm backend bash scripts/test.sh` -> `63 passed`
  - `docker compose run --rm backend bash scripts/lint.sh` -> `mypy` success, `ruff check` pass, `ruff format --check` pass
- Verified migration application through `docker compose run --rm prestart` with Alembic upgrade to revision `4f5dd0a1f0e7`.

### Completion Notes List

- Comprehensive developer context created for namespace-aware schema and migration work.
- Story constrains scope to backend data model, migration integrity, bootstrap compatibility, and backend test coverage.
- Guardrails added for composite namespace constraints, bootstrap backfill, and regression-proof fixture updates.
- Implemented namespace ownership in core entities while preserving existing scaffold auth behavior for follow-up stories.
- Added DB-level integrity guarantees for cross-namespace ownership mismatch prevention instead of relying solely on application logic.
- Story validation gates completed and status moved to `review`.

### File List

- `backend/app/models.py`
- `backend/app/crud.py`
- `backend/app/core/db.py`
- `backend/app/api/routes/items.py`
- `backend/app/api/routes/private.py`
- `backend/app/alembic/versions/4f5dd0a1f0e7_add_family_namespace_model.py`
- `backend/tests/conftest.py`
- `backend/tests/crud/test_namespace.py`
- `backend/tests/crud/test_user.py`
- `backend/tests/api/routes/test_private.py`
- `backend/tests/api/routes/test_login.py`
- `_bmad-output/implementation-artifacts/1-2-implement-namespace-data-model.md`
- `_bmad-output/implementation-artifacts/sprint-status.yaml`

### Change Log

- 2026-03-26: Created Story 1.2 with implementation context for namespace-aware data model and moved sprint status to `ready-for-dev`.
- 2026-03-26: Implemented namespace-aware core schema, migration, runtime updates, and tests; completed full backend validation and moved story to `review`.