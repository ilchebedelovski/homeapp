# Story 1.5: Enforce Namespace and Role Authorization Policy

Status: review

<!-- Note: Validation is optional. Run validate-create-story for quality check before dev-story. -->

## Story

As a platform owner,
I want authorization enforced on every protected operation,
so that data cannot leak across families and role restrictions are respected.

## Acceptance Criteria

1. Given a protected API request, when authorization is evaluated, then access is granted only if both role permissions and namespace membership are valid.
2. Given a cross-namespace request to a protected operation, when the target resource is outside the caller's family namespace, then the API denies access with a safe response that does not leak unauthorized data.
3. Given a namespace admin, when they access namespace-scoped administrative operations, then they can operate only on users and resources inside their own family namespace.
4. Given a member user, when they access protected resource operations, then they can access only resources allowed by their role and namespace membership.

## Tasks / Subtasks

- [x] Add reusable authorization helpers for namespace and role enforcement (AC: 1, 2, 3, 4)
  - [x] Centralize namespace-scoped lookup rules for protected resources.
  - [x] Reuse `get_current_namespace_admin` for admin-only namespace operations instead of broad superuser checks.
- [x] Enforce namespace-scoped authorization in `backend/app/api/routes/items.py` (AC: 1, 2, 4)
  - [x] Scope item list queries by `family_namespace_id` for admins and members.
  - [x] Scope item read/update/delete by `family_namespace_id` before ownership checks.
  - [x] Preserve safe error responses for unauthorized access.
- [x] Enforce namespace-scoped authorization in `backend/app/api/routes/users.py` (AC: 1, 2, 3)
  - [x] Restrict admin list/create/update/delete operations to the current admin's namespace.
  - [x] Restrict user-by-id reads to self or same-namespace admin access.
  - [x] Prevent namespace reassignment through protected user-management endpoints.
- [x] Expand backend tests for authorization and isolation (AC: 1, 2, 3, 4)
  - [x] Add cross-namespace denial tests for item list/read/update/delete.
  - [x] Add namespace-scoped admin tests for user list/read/create/update/delete.
  - [x] Keep existing self-service `/users/me` behavior covered.
- [x] Run full backend validation and capture results (AC: all)
  - [x] Run backend tests (`docker compose run --rm -v $(pwd)/backend:/app/backend backend bash scripts/test.sh`).
  - [x] Run backend lint/type checks (`docker compose run --rm -v $(pwd)/backend:/app/backend backend bash scripts/lint.sh`).

## Dev Notes

### Business Context

- Story 1.5 closes the remaining authorization gaps after Story 1.4 by enforcing role + namespace checks on all protected backend operations.
- Admin authority in MVP is namespace-scoped only. `is_superuser=True` means admin inside the caller's namespace, not a global platform admin with cross-family reach.
- Safe-denial behavior is part of the acceptance criteria: cross-namespace requests must not leak unauthorized data.

### Critical Guardrails

- Do NOT add new dependencies.
- Do NOT introduce a new role table in this story; continue using `is_superuser` for Admin vs Member in MVP.
- Do NOT break `/users/me`, `/users/me/password`, login, or signup flows.
- Do NOT leave any item or admin-user query unscoped by `family_namespace_id`.
- Prefer shared authorization helpers over repeating ad-hoc route-level checks.

### Technical Requirements

- All protected read/write operations must combine:
  - authentication
  - role check
  - namespace check
  - ownership or resource-specific permission check
- Item operations:
  - Admins may operate on items in their own namespace only.
  - Members may operate only on their own items inside their namespace.
  - Cross-namespace item access must fail safely.
- User operations:
  - Namespace admins may list, create, update, and delete users only inside their own namespace.
  - `/users/{user_id}` may return self for any authenticated user; otherwise same-namespace admin only.
  - Protected user-management endpoints must not allow moving a user into a different namespace.

### Architecture Compliance

- Non-negotiable tenant rule: every domain query/mutation includes `family_namespace_id` except identity bootstrap flows.
- Authorization sequence: authentication -> role check -> namespace check -> ownership/visibility check.
- Cross-namespace access is a security defect and should return safe errors.

### File Structure Requirements

- Modified files are expected to include:
  - `backend/app/api/routes/items.py`
  - `backend/app/api/routes/users.py`
  - `backend/app/api/deps.py` and/or a small shared authorization helper module if needed
  - `backend/tests/api/routes/test_items.py`
  - `backend/tests/api/routes/test_users.py`
- No schema migration is expected.

### Testing Requirements

- Add explicit cross-namespace denial coverage for protected item and user operations.
- Validate both admin and member behavior under namespace-scoped authorization.
- Full backend tests and lint/type checks must pass.

### Previous Story Intelligence

- Story 1.4 established `NamespaceAdminDep` and namespace-scoped member management patterns in `backend/app/api/routes/members.py`.
- Story 1.4 review found two high-value patterns to preserve here:
  - filter protected resource lookups by both identifier and `family_namespace_id`
  - verify acceptance criteria with explicit cross-namespace denial tests
- Validation command pattern remains `docker compose run --rm -v $(pwd)/backend:/app/backend backend ...`.

### References

- Epic source: `_bmad-output/planning-artifacts/epics.md` — `Story 1.5: Enforce Namespace and Role Authorization Policy`
- PRD requirements: `_bmad-output/planning-artifacts/prd.md` — FR7, FR31, FR32, FR33, NFR5, NFR6; tenant isolation and authorization requirements
- Architecture: `_bmad-output/planning-artifacts/architecture.md` — `Tenant Isolation Rule (Non-Negotiable)`, `Authorization pattern`, `Auth/tenant violations return explicit authorization errors without leaking entity existence`
- Previous story: `_bmad-output/implementation-artifacts/1-4-implement-role-and-membership-management.md`

## Dev Agent Record

### Agent Model Used

GPT-5.4

### Debug Log References

### Completion Notes List

- Added a shared authorization helper module for namespace-scoped user and item lookups plus item-management policy checks.
- Scoped protected item operations to the caller's namespace, with admin access limited to same-namespace items and member access limited to owned items in the same namespace.
- Scoped protected admin user operations to the caller's namespace and forced admin-created users to inherit the current admin's namespace.
- Added explicit cross-namespace denial coverage for item list/read/update/delete and user list/read/create/update/delete flows.
- Validation passed: backend test suite `89 passed`; mypy passed; ruff check and format checks passed.

### File List

- `backend/app/policies/authorization.py`
- `backend/app/api/routes/items.py`
- `backend/app/api/routes/users.py`
- `backend/tests/api/routes/test_items.py`
- `backend/tests/api/routes/test_users.py`
- `_bmad-output/implementation-artifacts/sprint-status.yaml`
- `_bmad-output/implementation-artifacts/1-5-enforce-namespace-and-role-authorization-policy.md`

### Change Log

- 2026-03-26: Created Story 1.5 with implementation guidance focused on namespace-scoped authorization and role enforcement across protected backend operations.
- 2026-03-26: Implemented namespace-scoped authorization for protected item and user operations, added shared policy helpers, and validated with backend tests and lint/type checks.