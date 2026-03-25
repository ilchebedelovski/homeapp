# Story 1.1: Set up initial project from starter template

Status: ready-for-dev

<!-- Note: Validation is optional. Run validate-create-story for quality check before dev-story. -->

## Story

As a developer,
I want to initialize the codebase from the approved starter template,
so that implementation begins on a consistent architectural baseline.

## Acceptance Criteria

1. Given the repository is ready for implementation, when the approved starter initialization approach is executed with project-specific configuration, then the project contains working backend, frontend, database, and core configuration scaffolding aligned with the chosen architecture.
2. Given the scaffold has been generated, when the baseline developer workflows are executed, then run, test, and lint workflows complete successfully using the generated toolchain or any project-documented equivalent.
3. Given this repository already contains planning and BMAD artifacts, when the starter scaffold is introduced, then existing planning artifacts, git history, and BMAD workflow files remain intact.
4. Given the architecture selected the FastAPI full-stack template, when initialization is complete, then the resulting structure supports the planned stack: FastAPI backend, React TypeScript frontend, PostgreSQL, Docker Compose, JWT auth, testing support, and GitHub Actions baseline.

## Tasks / Subtasks

- [ ] Choose a safe initialization approach that preserves the current repository contents (AC: 1, 3)
  - [ ] Inspect the current repository root and confirm it already contains `.git`, `_bmad`, `_bmad-output`, and `.github` planning assets.
  - [ ] Do not run destructive generation directly over the current root without confirming how existing files will be preserved.
  - [ ] Prefer generating the starter in a temporary sibling directory and then merging the scaffold into the current repository, preserving existing planning assets and git metadata.
- [ ] Generate the approved starter scaffold from the selected template (AC: 1, 4)
  - [ ] Use the approved template source: `fastapi/full-stack-fastapi-template`.
  - [ ] Prefer the Copier-based generation path documented in architecture unless a clone-and-merge approach is safer in practice for this non-empty repo.
  - [ ] Capture the chosen initialization command and any required answers for template variables.
- [ ] Merge or place the scaffold into the current repository using the planned project structure (AC: 1, 3, 4)
  - [ ] Ensure the root contains the expected scaffolded application paths such as `backend/`, `frontend/`, and compose files.
  - [ ] Preserve BMAD artifacts and planning documents already present in the repository.
  - [ ] Resolve any file collisions deliberately instead of overwriting blindly.
- [ ] Configure minimum required secrets and environment defaults for local development (AC: 1, 2)
  - [ ] Replace default insecure placeholder values for core secrets in generated `.env` files.
  - [ ] Ensure at minimum `SECRET_KEY`, `FIRST_SUPERUSER_PASSWORD`, and `POSTGRES_PASSWORD` are set away from template defaults.
  - [ ] Record any required local environment prerequisites discovered during setup.
- [ ] Verify baseline developer workflows from the generated scaffold (AC: 2, 4)
  - [ ] Run the project's documented startup workflow.
  - [ ] Run backend/frontend test workflows included by the scaffold.
  - [ ] Run lint or equivalent code-quality workflows included by the scaffold.
  - [ ] If command names differ from planning assumptions, document the actual commands used and treat that as the project baseline.
- [ ] Commit implementation notes back into the story record (AC: 2, 3)
  - [ ] Record what was generated, what was merged manually, and any deviations from the ideal template flow.
  - [ ] Record any immediate blockers for Story 1.2, especially around migrations, package management, or environment bootstrapping.

## Dev Notes

### Business Context

- This story exists to establish the implementation baseline for the entire product. Nothing in later stories should bypass or replace the chosen starter unless a defect is found.
- The PRD positions the product as a responsive web application with Python backend and React frontend, built for phased delivery from single-family MVP toward future multi-family capability.
- This story implements FR36 indirectly by establishing the technical baseline for phased rollout.

### Critical Guardrails

- The current repository is not empty. It already contains planning assets and git history. Treat preservation of existing BMAD files as a hard requirement.
- Do not use destructive git operations.
- Do not overwrite `.git` or replace the repository root with a fresh clone.
- If the Copier flow cannot safely target this non-empty directory, generate into a temporary location first and merge only the scaffolded application files required by the architecture.
- The result must align with architecture, not just with whatever the template ships by default.

### Technical Requirements

- Approved starter: `fastapi/full-stack-fastapi-template`.
- Architecture-selected stack baseline:
  - FastAPI backend
  - React + TypeScript SPA frontend
  - PostgreSQL
  - SQLModel and Alembic
  - JWT authentication baseline
  - Docker Compose workflow
  - GitHub Actions baseline
  - Testing support for backend and E2E flows
- The architecture expects namespace-safe evolution later, so do not restructure the scaffold in a way that fights the planned backend/frontend separation.
- Preserve the path for future OTEL instrumentation and CI hardening; do not strip scaffold components that support those later stories unless they are clearly irrelevant.

### Architecture Compliance

- The architecture explicitly says project initialization with the selected starter should be the first implementation story.
- Implementation sequence after this story is expected to be:
  1. starter initialization
  2. namespace-aware data model and migrations
  3. auth and authorization
  4. core APIs
  5. SPA flows
- Keep generated structure compatible with the planned feature-first backend and frontend layout. Avoid ad hoc reorganization during bootstrap.

### File Structure Requirements

- Expected root-level additions after successful setup should include the application scaffold equivalents of:
  - `backend/`
  - `frontend/`
  - `compose.yml`
  - `compose.override.yml` if provided by the template
  - root-level project/tooling files supplied by the starter
- Existing planning paths that must remain intact:
  - `_bmad/`
  - `_bmad-output/`
  - `.github/` custom BMAD skill assets already in this repository
- If the template also ships a `.github/` directory, merge carefully instead of replacing the existing one.

### Library / Framework Requirements

- Current external starter guidance confirms the template includes FastAPI, SQLModel, Pydantic, PostgreSQL, React, TypeScript, Vite, Tailwind CSS, shadcn/ui, Docker Compose, JWT auth, pytest, Playwright, and GitHub Actions.
- The template currently documents Copier generation with `--trust` because of post-creation environment updates.
- The template documents secret generation and explicit replacement of insecure default environment values.
- Prefer using the template's current compose naming and toolchain conventions instead of forcing outdated assumptions.

### Testing Requirements

- Global story Definition of Done from the epics file applies here:
  - Unit tests are required for core business logic introduced or changed by the story.
  - Integration tests are required for service, repository, API, and persistence interactions introduced or changed by the story.
  - E2E tests are required for user-facing workflows and critical cross-component flows introduced or changed by the story.
  - A story is not complete until required test levels for its scope are implemented and passing in CI.
- For this bootstrap story specifically, the minimum acceptable test evidence is:
  - the scaffold's baseline automated tests execute successfully,
  - lint or equivalent quality checks execute successfully,
  - the application can start through the documented local development workflow.
- This story is setup-heavy, so new domain-specific tests may be minimal. That is acceptable only if the template-provided baseline test suite and checks run cleanly.
- If a generated CI workflow exists, use it as the baseline contract instead of inventing a parallel local-only standard.

### Implementation Strategy

1. Confirm current repository state and preserve it.
2. Generate the starter in the safest way available for a non-empty repository.
3. Merge scaffold files into this repository without losing planning assets.
4. Configure minimum secure environment values.
5. Run baseline startup, test, and lint commands from the scaffold.
6. Record exact commands and any deviations for the next story.

### Risks / Pitfalls to Avoid

- Blindly generating into the current root and overwriting `.github` or other existing files.
- Treating a partially generated scaffold as done without verifying tests and startup.
- Leaving template secrets at insecure placeholder defaults.
- Reorganizing the template structure during bootstrap and causing drift from architecture before feature work starts.
- Claiming success without documenting the actual commands that worked in this repo.

### Project Structure Notes

- Current repository state indicates planning-only content is present and implementation scaffold is not yet present.
- This story should leave the repository in a state where Story 1.2 can begin against real backend/frontend code instead of planning artifacts only.
- No UX file exists yet. That does not block this bootstrap story, but it does block some later UI stories from being fully implementation-ready.

### References

- Epic story source: `_bmad-output/planning-artifacts/epics.md` under `Story 1.1: Set up initial project from starter template`
- Global testing DoD: `_bmad-output/planning-artifacts/epics.md` under `Story Definition of Done: Test Coverage Requirement`
- Product scope and platform shape: `_bmad-output/planning-artifacts/prd.md` under `Product Scope`
- Starter decision and command: `_bmad-output/planning-artifacts/architecture.md` under `Starter Template Evaluation`
- Implementation sequence and core decisions: `_bmad-output/planning-artifacts/architecture.md` under `Core Architectural Decisions`
- External starter guidance: `https://github.com/fastapi/full-stack-fastapi-template` README sections `Technology Stack and Features`, `How To Use It - Alternative With Copier`, and `Configure`

## Dev Agent Record

### Agent Model Used

GPT-5.4

### Debug Log References

- No prior story file exists for this epic.
- Recent git history shows planning progression only: initial commit, PRD/architecture, then stories/epics.

### Completion Notes List

- Story prepared from the first backlog item in sprint status.
- Acceptance criteria were tightened for safe execution in a non-empty repository.
- Testing expectations were made explicit for the bootstrap nature of this story.
- Story assumes current repository root remains the long-lived project repository.

### File List

- `_bmad-output/implementation-artifacts/1-1-set-up-initial-project-from-starter-template.md`
