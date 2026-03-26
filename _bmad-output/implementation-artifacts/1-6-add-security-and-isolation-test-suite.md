# Story 1.6: Add Security and Isolation Test Suite

Status: review

<!-- Note: Validation is optional. Run validate-create-story for quality check before dev-story. -->

## Story

As a development team,
I want automated tests for auth and tenant isolation,
so that regressions in critical security rules are caught early.

## Acceptance Criteria

1. Given the test suite runs in CI, when security and isolation tests execute, then positive and negative authorization scenarios are validated.
2. Given the test suite runs in CI, when security and isolation tests execute, then at least one explicit cross-namespace denial case is covered per protected capability group.

## Tasks / Subtasks

- [x] Create a dedicated security and isolation regression test suite (AC: 1, 2)
  - [x] Add authentication-denial coverage for protected routes.
  - [x] Add member-vs-admin authorization coverage for admin-only routes.
  - [x] Add explicit cross-namespace denial coverage for items, users, and members as protected capability groups.
- [x] Keep the suite aligned with current namespace/role behavior (AC: 1, 2)
  - [x] Reuse the current namespace-aware helpers and fixtures instead of introducing new test-only behavior.
  - [x] Avoid duplicating broad happy-path coverage already proven in Story 1.4 and 1.5 tests.
- [x] Run full backend validation (AC: all)
  - [x] Run backend tests (`docker compose run --rm -v $(pwd)/backend:/app/backend backend bash scripts/test.sh`).
  - [x] Run backend lint/type checks (`docker compose run --rm -v $(pwd)/backend:/app/backend backend bash scripts/lint.sh`).

## Dev Notes

### Business Context

- Story 1.6 is a regression-safety story, not a feature story. The goal is to make security and tenant isolation failures visible immediately in CI.
- Stories 1.4 and 1.5 introduced namespace-scoped member management and authorization policy enforcement; Story 1.6 locks those rules in with targeted tests.

### Critical Guardrails

- Do NOT weaken or refactor application behavior just to satisfy tests.
- Prefer a focused security test module over scattering one-off assertions into unrelated test files.
- Do NOT duplicate existing broad happy-path route coverage unless the duplication adds clear security signal.
- Protected capability groups currently in scope are `items`, `users`, and `members`.

### Technical Requirements

- Add a dedicated regression suite for:
  - unauthenticated requests to protected endpoints
  - member denial on admin-only endpoints
  - cross-namespace denial for each protected capability group
- Safe error expectations must match the existing API contract:
  - invalid or missing auth on protected routes -> safe auth error response
  - cross-namespace access -> non-revealing denial response
  - member access to admin-only endpoints -> privilege denial response

### Architecture Compliance

- Non-negotiable tenant rule: every domain query/mutation includes `family_namespace_id` except identity bootstrap flows.
- Cross-namespace access is a security defect and should be covered by automated tests.
- Auth/tenant violations should not leak entity existence beyond the current policy contract.

### File Structure Requirements

- New test file expected:
  - `backend/tests/api/routes/test_security_isolation.py`
- Existing route tests may remain unchanged unless a small helper extraction is clearly worthwhile.

### Testing Requirements

- At least one explicit cross-namespace denial test per protected capability group.
- Dedicated auth-denial coverage for protected endpoints.
- Full backend tests and lint/type checks must pass.

### Previous Story Intelligence

- Story 1.4 established member-management cross-namespace denials and admin-only route expectations.
- Story 1.5 established namespace-scoped authorization for items and users and added denial coverage, but the security signal is still distributed across route tests.
- Story 1.6 should consolidate that signal into a dedicated security regression suite.

### References

- Epic source: `_bmad-output/planning-artifacts/epics.md` — `Story 1.6: Add Security and Isolation Test Suite`
- PRD requirements: `_bmad-output/planning-artifacts/prd.md` — FR31, FR33, NFR5, NFR6, NFR10
- Architecture: `_bmad-output/planning-artifacts/architecture.md` — `Tenant Isolation Rule (Non-Negotiable)` and auth/tenant-safe error guidance
- Previous stories: `_bmad-output/implementation-artifacts/1-4-implement-role-and-membership-management.md`, `_bmad-output/implementation-artifacts/1-5-enforce-namespace-and-role-authorization-policy.md`

## Dev Agent Record

### Agent Model Used

GPT-5.4

### Debug Log References

### Completion Notes List

- Added a dedicated `test_security_isolation.py` regression suite covering unauthenticated protected-route access, member denial on admin-only routes, and explicit cross-namespace denials for items, users, and members.
- Kept the suite aligned with the current API contract, including existing safe error messages and non-revealing denial behavior.
- Validation passed: backend test suite `94 passed`; mypy passed; ruff check passed; ruff format check passed.

### File List

- `backend/tests/api/routes/test_security_isolation.py`
- `_bmad-output/implementation-artifacts/1-6-add-security-and-isolation-test-suite.md`
- `_bmad-output/implementation-artifacts/sprint-status.yaml`

### Change Log

- 2026-03-26: Created Story 1.6 with implementation guidance for a dedicated security and isolation regression suite.
- 2026-03-26: Added the dedicated security/isolation regression suite and validated backend tests plus lint/type checks.