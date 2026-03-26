# Story 1.4: Implement Role and Membership Management

Status: review

<!-- Note: Validation is optional. Run validate-create-story for quality check before dev-story. -->

## Story

As a family admin,
I want to invite/remove members and assign roles,
so that I can control who participates in the workspace.

## Acceptance Criteria

1. Given an authenticated namespace admin, when they list members, then only members within their own family namespace are returned.
2. Given an authenticated namespace admin, when they invite (create) a new member, then the new user is persisted within the admin's family namespace and assigned the member role by default.
3. Given an authenticated namespace admin, when they remove a member from their namespace, then the member's account is deleted and the action is scoped to the admin's namespace only (admin cannot remove users from other namespaces).
4. Given an authenticated namespace admin, when they update a member's role (promote to admin or demote to member), then the role change is persisted correctly and scoped to the admin's own namespace.
5. Given a non-admin authenticated user (member), when they attempt any member management action (list, invite, remove, role update), then the API returns 403 Forbidden.
6. Given an admin, when they attempt to remove or update a user in a different namespace, then the API returns 404 (user not found within namespace) preventing cross-namespace enumeration.

## Tasks / Subtasks

- [x] Add namespace-admin dependency guard in `backend/app/api/deps.py` (AC: 1, 2, 3, 4, 5)
  - [x] Implement `get_current_namespace_admin` dependency: requires `is_superuser=True` AND returns the admin user for namespace scoping.
  - [x] Expose `NamespaceAdminDep` type alias for use in route handlers.
- [x] Create `backend/app/api/routes/members.py` with namespace-scoped member management endpoints (AC: 1, 2, 3, 4, 5, 6)
  - [x] `GET /members` — list all users in the admin's `family_namespace_id`; return `UsersPublic`.
  - [x] `POST /members` — invite (create) a new user in the admin's namespace; body: `MemberCreate` (email, full_name, password, role); auto-assigns `family_namespace_id` from auth context; returns `UserPublic`.
  - [x] `DELETE /members/{user_id}` — remove a member scoped to the admin's namespace; 404 if user not found in namespace; 403 if admin attempts self-delete.
  - [x] `PATCH /members/{user_id}/role` — update a member's role (`is_superuser` flag) scoped to the admin's namespace; 404 if not in namespace.
  - [x] Add `MemberCreate` and `MemberRoleUpdate` request schemas to `backend/app/models.py`.
- [x] Register the members router in `backend/app/api/main.py` (AC: 1–6)
  - [x] Import `members` router and include at `/members` prefix with `tags=["members"]`.
- [x] Write automated tests in `backend/tests/api/routes/test_members.py` (AC: 1–6)
  - [x] `test_admin_can_list_namespace_members` — admin lists only their namespace members.
  - [x] `test_member_cannot_list_namespace_members` — member gets 403.
  - [x] `test_admin_can_invite_member` — admin creates new member, user persisted in same namespace.
  - [x] `test_member_cannot_invite` — non-admin gets 403 on POST.
  - [x] `test_admin_can_remove_member` — admin removes member in same namespace.
  - [x] `test_admin_cannot_remove_member_from_other_namespace` — 404 returned for cross-namespace attempt.
  - [x] `test_admin_can_update_member_role` — admin promotes/demotes member within namespace.
  - [x] `test_member_cannot_update_role` — member gets 403 on PATCH role.
  - [x] `test_admin_cannot_self_delete` — 403 on self-removal attempt.
- [x] Run full backend validation and capture evidence (AC: all)
  - [x] Run backend tests (`docker compose run --rm -v $(pwd)/backend:/app/backend backend bash scripts/test.sh`).
  - [x] Run backend lint/type checks (`docker compose run --rm -v $(pwd)/backend:/app/backend backend bash scripts/lint.sh`).
  - [x] Record key results and any tradeoffs in Dev Agent Record.

## Dev Notes

### Business Context

- Story 1.4 delivers namespace-scoped member management so a family admin can control who is in their workspace without needing platform-level superuser access.
- "Invite" in MVP means creating a user account directly within the admin's namespace (no async email invitation flow — that is post-MVP).
- Story 1.5 handles full enforcement of role+namespace authorization policy on every protected operation. Story 1.4 focuses on the member management APIs themselves.
- Story 1.6 adds security and isolation test suite breadth. Story 1.4 adds targeted happy-path and negative tests for member management.

### Critical Guardrails

- Do NOT add new package dependencies; use existing FastAPI, SQLModel stack.
- Do NOT implement a separate Roles table or roles enum — in MVP the `is_superuser: bool` on `User` encodes Admin (`True`) vs Member (`False`). Story 1.5 may evolve this.
- Do NOT implement email invitation workflows, email sending, or async onboarding — `POST /members` creates the account directly.
- Do NOT break existing `/users` endpoints — the members router is a new, parallel namespace-scoped surface. The existing `/api/v1/users` routes still function for platform-admin use.
- Do NOT implement cross-namespace authorization enforcement broadly here — that is Story 1.5's scope. Story 1.4 only needs to scope member management actions to the admin's own namespace.
- Existing `get_current_active_superuser` guard is global (no namespace check) — leave it unchanged; Story 1.4 adds a NEW `get_current_namespace_admin` alongside it.
- Admin self-delete must return 403 (consistent with existing `/users/me` delete behavior for superusers).

### Technical Requirements

- New dependency `get_current_namespace_admin(current_user: CurrentUser) -> User`:
  - Checks `current_user.is_superuser`; raises 403 if not.
  - Returns `current_user` (namespace identity flows from `current_user.family_namespace_id`).
- All member management DB queries MUST filter by `family_namespace_id == current_user.family_namespace_id`.
- `POST /members` auto-assigns `family_namespace_id = current_admin.family_namespace_id` to the new user — never accept it from the request body.
- `DELETE /members/{user_id}` and `PATCH /members/{user_id}/role` first fetch the user filtered by both `id` AND `family_namespace_id`; 404 if not found (prevents cross-namespace enumeration per AC 6).
- Use `MemberCreate` and `MemberRoleUpdate` schemas (not `UserCreate` raw) to keep the member management surface clean and prevent callers from setting `family_namespace_id` directly.
- `MemberCreate` fields: `email: EmailStr`, `full_name: str | None`, `password: str` (min 8 max 128), `is_superuser: bool = False`.
- `MemberRoleUpdate` fields: `is_superuser: bool`.

### Architecture Compliance

- Namespace isolation: every query in the members router filters by `family_namespace_id`. This is a Non-Negotiable rule per architecture.
- Authorization pattern: authentication → role check (is_superuser) → namespace check (filter by family_namespace_id).
- API naming: REST JSON, plural resource `/members` under `/api/v1`, path params `{user_id}` as UUID.
- Error contract: use existing FastAPI `HTTPException` with standard HTTP status codes (403, 404, 409). Do NOT introduce a custom error envelope in this story — that's a broader refactor.
- No Redis/caching changes needed.

### File Structure Requirements

- New file: `backend/app/api/routes/members.py`
- New test file: `backend/tests/api/routes/test_members.py`
- Modified files:
  - `backend/app/api/deps.py` — add `get_current_namespace_admin` and `NamespaceAdminDep`
  - `backend/app/models.py` — add `MemberCreate`, `MemberRoleUpdate` schemas
  - `backend/app/api/main.py` — register `members` router
- No Alembic migration needed — no new DB tables or columns.

### Library / Framework Requirements

- Use existing `FastAPI`, `SQLModel`, `pytest` stack — no new packages.
- Use `select(User).where(User.family_namespace_id == ..., User.id == ...)` for namespace-scoped queries.
- Use `session.exec(...)` for all DB queries (SQLModel pattern from crud.py).
- Use `crud.create_user(session=session, user_create=UserCreate(...))` for user creation in `POST /members` — reuse existing create_user so password hashing and namespace assignment are consistent.

### Testing Requirements

Minimum required test evidence:
- Admin can list, invite, remove, and update role of namespace members.
- Member (non-admin) gets 403 on all member management actions.
- Cross-namespace remove/update returns 404 (not 403 — prevents enumeration).
- Admin self-delete returns 403.
- Full backend test suite passes without regressions.
- Backend lint/type checks pass.

Test fixture approach:
- Use `db: Session` fixture for creating test users directly.
- Use `superuser_token_headers` (existing fixture) for admin in admin's namespace.
- Create a secondary admin + member pair in a DIFFERENT namespace to test cross-namespace denial.
- Use `crud.ensure_default_family_namespace` and `crud.create_user` patterns (same as test_login.py).

### Previous Story Intelligence

- Story 1.3 established: `get_current_namespace_admin` pattern — `get_current_active_superuser` in deps.py checks only `is_superuser` with no namespace scope. Story 1.4 adds the namespace-scoped variant alongside it.
- Story 1.3 validation commands: `docker compose run --rm -v $(pwd)/backend:/app/backend backend ...` pattern (NOT `docker compose exec -T backend` which uses stale container image). Use volume-mount approach.
- Story 1.2 established: `family_namespace_id` on User is non-null; all users belong to exactly one namespace. The `ensure_default_family_namespace` helper exists in `crud.py` for tests.
- Story 1.2 pattern: `UserCreate(email=..., password=..., family_namespace_id=ns.id)` to assign specific namespace at creation.
- Code review learnings from prior stories:
  - Use `status.HTTP_4XX_CONSTANT` (not bare integers) for all HTTPException status codes.
  - Keep error factory functions for reused error shapes.
  - UUID parameters should be typed as `uuid.UUID` in route signatures (FastAPI auto-validates).

### Git Intelligence Summary

- `6db6fb7` (HEAD): Story 1.3 — auth hardening; `_make_auth_error()` factory in deps.py, UUID sub guard, WWW-Authenticate header fix, 5 new tests. 68 tests passing.
- `ad3f09a`: Story 1.2 done after code review.
- `20572df`: Story 1.2 — namespace-aware core data model, FamilyNamespace model, Alembic migration.
- Pattern: Stories commit once at completion; intermediate saves use replace_string_in_file only on the story file's permitted sections.

### Risks / Pitfalls to Avoid

- Accepting `family_namespace_id` from the request body in `POST /members` — admin could assign users to other namespaces. Always derive it from `current_admin.family_namespace_id`.
- Using `session.get(User, user_id)` in member routes without a namespace filter — always filter by both `id` AND `family_namespace_id`.
- Forgetting to register the members router in `main.py` — the endpoints will 404 silently in tests.
- Breaking existing test_users.py tests — the existing `/users` platform-admin endpoints must remain unchanged.
- Using `get_current_active_superuser` (global guard) instead of `get_current_namespace_admin` (new namespace-scoped guard) in member routes.
- Admin self-delete: check `user_id == current_admin.id` before deletion and return 403.

### Project Structure Notes

- Existing router structure: `backend/app/api/routes/` contains `items.py`, `login.py`, `private.py`, `users.py`, `utils.py`.
- Existing `main.py` pattern: `api_router.include_router(users.router)` — follow the same pattern.
- Test files mirror routes: `backend/tests/api/routes/` has `test_items.py`, `test_login.py`, `test_users.py`.
- `conftest.py` fixtures available: `client`, `db`, `superuser_token_headers`, `normal_user_token_headers`.
- `tests/utils/user.py` has `user_authentication_headers(client, email, password)` for getting token headers.

### References

- Epic source: `_bmad-output/planning-artifacts/epics.md` — `Story 1.4: Implement Role and Membership Management`
- PRD requirements: `_bmad-output/planning-artifacts/prd.md` — FR3, FR4, FR9, FR34
- Architecture auth/namespace: `_bmad-output/planning-artifacts/architecture.md` — `Authentication & Security`, `Tenant Isolation Rule (Non-Negotiable)`, `Naming Patterns`
- Previous story: `_bmad-output/implementation-artifacts/1-3-implement-authentication-for-admin-and-member.md`
- DoD test requirement: `_bmad-output/planning-artifacts/epics.md` — `Story Definition of Done: Test Coverage Requirement`

## Dev Agent Record

### Agent Model Used

GPT-5.4

### Debug Log References

### Completion Notes List

- Added namespace-scoped `/api/v1/members` endpoints for list, create, delete, and role update operations.
- Added `MemberCreate` and `MemberRoleUpdate` schemas and a `NamespaceAdminDep` guard for admin-only member management.
- Implemented cross-namespace protection with 404 responses and admin self-delete protection with 403.
- Added 12 backend tests covering namespace-scoped listing, admin/member access, duplicate email handling, cross-namespace deletion, owned-item cleanup, and role updates.
- Validation passed: backend test suite `80 passed`; mypy passed; ruff passed.

### File List

- `backend/app/api/deps.py`
- `backend/app/api/main.py`
- `backend/app/api/routes/members.py`
- `backend/app/models.py`
- `backend/tests/api/routes/test_members.py`

### Change Log

- 2026-03-26: Created Story 1.4 with comprehensive implementation context from epic, architecture, PRD, and previous story intelligence.
- 2026-03-26: Implemented namespace-scoped member management API, added automated coverage, and validated with backend tests plus lint/type checks.
- 2026-03-26: Addressed review findings by enforcing namespace-filtered member lookups, aligning member deletion cleanup with owned items, and expanding acceptance coverage.
