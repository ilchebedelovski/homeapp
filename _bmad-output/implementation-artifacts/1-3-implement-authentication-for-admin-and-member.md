# Story 1.3: Implement Authentication for Admin and Member

Status: done

<!-- Note: Validation is optional. Run validate-create-story for quality check before dev-story. -->

## Story

As a family user,
I want to authenticate securely,
so that only authorized people can access the family workspace.

## Acceptance Criteria

1. Given valid user credentials, when a login request is submitted, then the system returns a valid authenticated session/token response.
2. Given both admin and member users exist, when each submits valid credentials, then both roles can authenticate successfully and use the token on protected routes.
3. Given invalid credentials are submitted, when authentication fails, then the API returns a safe, standardized error response that does not leak sensitive account state.
4. Given authentication behavior is updated, when backend validation runs, then existing auth-dependent flows and tests continue passing without regressions.

## Tasks / Subtasks

- [x] Harden authentication response behavior in backend login/dependency paths (AC: 1, 3)
  - [x] Update login failure handling in `backend/app/api/routes/login.py` so incorrect credentials and inactive-user authentication failures use a safe standardized auth error response.
  - [x] Align token validation failures in `backend/app/api/deps.py` with a consistent auth error contract and HTTP status semantics for protected endpoints.
  - [x] Ensure auth failures do not reveal whether a specific account exists, is inactive, or is otherwise distinguishable by attackers.
- [x] Ensure admin and member authentication coverage is explicit (AC: 1, 2)
  - [x] Keep current JWT issuance flow in `backend/app/core/security.py` and `backend/app/api/routes/login.py` compatible with existing clients.
  - [x] Verify both a superuser/admin account and a normal member account can obtain access tokens and access protected routes allowed for authenticated users.
  - [x] Preserve existing namespace-aware user model behavior introduced in Story 1.2 while implementing authentication updates.
- [x] Add and/or update automated tests for successful and failed authentication scenarios (AC: 1, 2, 3, 4)
  - [x] Extend `backend/tests/api/routes/test_login.py` with explicit admin and member successful login coverage.
  - [x] Add negative tests for invalid credentials and inactive-user login attempts asserting the same standardized safe auth error response.
  - [x] Add token validation failure coverage for protected routes (for example malformed/invalid token) where needed to prove standardized auth errors.
- [x] Run full backend validation and capture evidence (AC: 4)
  - [x] Run backend tests (`docker compose run --rm backend bash scripts/test.sh`).
  - [x] Run backend lint/type checks (`docker compose run --rm backend bash scripts/lint.sh`).
  - [x] Record key results and any tradeoffs in Dev Agent Record.

## Dev Notes

### Business Context

- Epic 1 establishes secure identity and access foundations before deeper role-management and authorization-policy stories.
- Story 1.3 focuses on authentication correctness and safe failure behavior for MVP Admin/Member users.
- Role management breadth (invite/remove/change roles) belongs to Story 1.4; full role+namespace authorization enforcement belongs to Story 1.5.

### Critical Guardrails

- Do not add new dependencies for this story; use existing FastAPI, SQLModel, and JWT/security stack.
- Authentication failures must avoid account-state leakage in responses.
- Do not implement role management workflows or cross-namespace authorization policy here.
- Keep API compatibility for successful login payloads expected by current tests and helper utilities.

### Technical Requirements

- Keep OAuth2 password login endpoint (`/api/v1/login/access-token`) as the primary token issuance path.
- Ensure standardized safe authentication error responses for credential and token-validation failures.
- Validate behavior for both superuser/admin and normal member users.
- Preserve compatibility with namespace-aware user data model from Story 1.2.

### Architecture Compliance

- Follow architecture authentication method: email/password + JWT access tokens.
- Maintain explicit security boundaries in API/dependency layers and avoid leaking sensitive account details.
- Keep implementation within existing starter architecture instead of introducing new module topology in this story.

### File Structure Requirements

- Primary backend files likely affected:
  - `backend/app/api/routes/login.py`
  - `backend/app/api/deps.py`
  - `backend/app/core/security.py` (only if strictly needed)
  - `backend/app/models.py` (only if auth payload schema updates are required)
- Primary backend test files likely affected:
  - `backend/tests/api/routes/test_login.py`
  - `backend/tests/utils/user.py` (only if helper expectations need adjustment)

### Library / Framework Requirements

- Use existing FastAPI dependency/auth flow and JWT tooling already present in the project.
- Keep pytest-based backend tests as the source of truth for verification.
- Preserve existing CI-compatible Docker validation commands for tests/lint.

### Testing Requirements

- Minimum required evidence for this story:
  - successful login token issuance for valid credentials
  - explicit successful login coverage for both admin and member users
  - standardized safe auth error assertions for invalid credential and inactive-user attempts
  - protected-route token-validation failure behavior covered
  - full backend test and lint/type checks passing

### Previous Story Intelligence

- Story 1.2 introduced non-null namespace ownership on users/items and preserved starter auth baseline; authentication updates must not regress namespace compatibility.
- Story 1.2 validations passed via containerized commands; reuse the same backend validation approach.
- Avoid reopening package-manager migration scope; Bun removal was completed in Story 1.1 and subsequent fixes.

### Git Intelligence Summary

- Recent commits show Story 1.2 implementation and completion status updates are in place.
- Authentication flow already exists in starter-based code; this story should harden and verify behavior rather than redesigning auth architecture.

### Risks / Pitfalls to Avoid

- Returning distinguishable errors that reveal whether a user exists or is inactive.
- Breaking existing auth helper utilities/tests that rely on access-token response shape.
- Accidentally mixing Story 1.4 role-management work into this story.
- Introducing behavior changes in unrelated routes while adjusting auth dependencies.

### Project Structure Notes

- Current backend uses route-level auth endpoint plus shared dependency validation for protected routes.
- Existing tests already exercise login/token behavior and can be extended to prove Admin/Member and safe-failure requirements.

### References

- Epic source: `_bmad-output/planning-artifacts/epics.md` under `Story 1.3: Implement Authentication for Admin and Member`
- DoD test requirement: `_bmad-output/planning-artifacts/epics.md` under `Story Definition of Done: Test Coverage Requirement`
- PRD requirements: `_bmad-output/planning-artifacts/prd.md` under `Identity, Roles, and Family Namespace Management` and `Cross-Namespace Isolation and Governance`
- Architecture authentication/security: `_bmad-output/planning-artifacts/architecture.md` under `Authentication & Security` and `Tenant Isolation Rule (Non-Negotiable)`
- Previous story context: `_bmad-output/implementation-artifacts/1-2-implement-namespace-data-model.md`

## Dev Agent Record

### Agent Model Used

GPT-5.3-Codex

### Debug Log References

- Created Story 1.3 from Epic 1 backlog item after Story 1.2 completion.
- Extracted acceptance criteria and technical constraints from epics, architecture, and PRD artifacts.
- Scoped story to authentication hardening and verification for Admin/Member without pulling in role-management scope from Story 1.4.
- Added standardized safe authentication failure responses for login and protected-route token validation in `backend/app/api/routes/login.py` and `backend/app/api/deps.py`.
- Added auth tests in `backend/tests/api/routes/test_login.py` for member login success, unknown-email failure, inactive-user failure, and invalid-token protected-route failure.
- Validation commands executed successfully:
  - `docker compose exec -T backend pytest tests/api/routes/test_login.py` -> `9 passed`
  - `docker compose run --rm backend bash scripts/test.sh` -> `63 passed`
  - `docker compose run --rm backend bash scripts/lint.sh` -> mypy/ruff checks passed
- Code review (bmad-code-review) ran 3 parallel layers (Blind Hunter, Edge Case Hunter, Acceptance Auditor). Applied 5 patches:
  - P1: extracted `auth_error` inline to `_make_auth_error()` module-level factory in `deps.py` (fresh instance per raise site; fixes traceback reuse)
  - P2: replaced bare `401` integer literal with `status.HTTP_401_UNAUTHORIZED` in `login.py`
  - P3: removed `WWW-Authenticate: Bearer` header from `_invalid_authentication_exception()` in `login.py` — header is only correct on resource endpoints (deps.py), not credential endpoints
  - P4: added UUID sub validation in `deps.py` before `session.get()` to prevent unhandled DB cast error on non-UUID `sub` claim
  - P5: added `test_member_user_can_access_protected_route` — AC 2 required member token usage on a protected route, not just token issuance
- Post-patch validation:
  - `docker compose run --rm -v backend:/app/backend backend pytest tests/api/routes/test_login.py` -> `14 passed`
  - `docker compose run --rm -v backend:/app/backend backend bash scripts/test.sh` -> `68 passed`
  - `docker compose run --rm -v backend:/app/backend backend bash scripts/lint.sh` -> mypy success, ruff passed

### Completion Notes List

- Implemented safe, standardized authentication error handling to avoid account-state leakage for credential and token-validation failures.
- Preserved successful login token response compatibility while improving auth failure semantics.
- Verified both admin and member login behavior with explicit automated tests.
- Code review applied 5 patches: `_make_auth_error()` factory, `status.HTTP_401_UNAUTHORIZED` constant, RFC-correct removal of WWW-Authenticate from credential endpoint, UUID sub validation guard, and member protected-route test (AC 2 completion).
- Completed full backend regression (68 passed) and lint/type validation after patches.

### File List

- `backend/app/api/routes/login.py`
- `backend/app/api/deps.py`
- `backend/tests/api/routes/test_login.py`
- `_bmad-output/implementation-artifacts/1-3-implement-authentication-for-admin-and-member.md`
- `_bmad-output/implementation-artifacts/sprint-status.yaml`

### Change Log

- 2026-03-26: Created Story 1.3 with comprehensive implementation context and set status to `ready-for-dev`.
- 2026-03-26: Implemented authentication hardening and test coverage for Admin/Member login and safe standardized auth failures; validated with full backend test/lint checks and moved story to `review`.
- 2026-03-26: Applied 5 code-review patches (RFC correctness, UUID guard, error factory, status constant, member protected-route test); re-validated 68 tests passing + lint clean; moved story to `done`.
