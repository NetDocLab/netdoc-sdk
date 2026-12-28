# AGENTS.md

Instructions for coding agents working on netdoc-sdk, the open source Python library
(async and sync clients) for the NetDoc `/api/v1` API. Setup, project structure and
`.env` are described in CONTRIBUTING.md: read it first.

## Language

English everywhere: code, comments, documentation, branch names, commits, PRs, reviews.

## Principles

- KISS: short, explicit, readable code. No abstractions, options or dependencies that
  are not needed today.
- The project is still in testing: no code kept only for backward compatibility.
- Every file, class, method and function, tests included, has a brief comment. Say why
  only when it is not obvious.

## Ask before

- Deleting unused code, options or dependencies. List file and line, reason and risk.
  Check netdoc-collector, netdoc-cli and dynamic uses first. The SDK is public: an
  unused method may serve external users.
- Deleting a test that has no equivalent, or lowering the coverage threshold.
- Changing the public interface: netdoc-collector and netdoc-cli depend on it.

## Rules

- Never edit `_generated_*.py` by hand: change `update_data.py` and run it.
- Do not edit `CHANGELOG.md` or version numbers (release-please manages them).
- Update dependencies only for security reasons.
- `.gitignore` is shared by all NetDoc components: keep entries unused here.
- Keep `[tool.poetry] name` in `pyproject.toml`: the dev SBOM needs it.
- Configure Django only in `tests/integration/conftest.py`, never in `pyproject.toml`:
  unit tests must run without settings, database or network.
- Never publish private backend details in this repository.

## Tests

- `tests/unit`: the skeleton only (client setup, URLs, headers, serialization, exception
  mapping, generator), minimal and fast.
- `tests/integration`: from the SDK method to the backend database; check both the
  returned model and the effect on the data.
- Write each test once for both clients, using the `client_factory` fixture.

## Before opening a PR

Run `make lint`, `make unit-test`, `make integration-test` and
`poetry run mkdocs build --strict`. Do not weaken or skip tests to make them pass.
Say what you could not run.

## Code review

Follow this section when asked for a code review.

Before starting, read:

- NetDocLab/netdoc (private backend): `openapi.yaml` and the integration test environment
- NetDocLab/netdoc-collector and NetDocLab/netdoc-cli: how they use the SDK
- `Makefile` and `.github/workflows`: how tests run

If you cannot access one of these repositories, stop and say so.

Review the whole repository on `main` and open a pull request with the fixes.

### What to check

1. Security: tokens and credentials in logs, exceptions and repr; TLS verification;
   authentication; secrets in the repository and CI; vulnerable dependencies.
2. Correctness: HTTP errors to exceptions, timeouts, retries, pagination, empty
   responses, connection closing.
3. Consistency: same behavior in both clients; endpoints and models match `openapi.yaml`.
4. Generator: `update_data.py` is simple and its output reproducible.
5. Packaging: minimal runtime dependencies, test and development ones in the dev group,
   correct metadata and URLs.
6. Documentation: README, docs/ and mkdocs match the code, examples work, no duplication.
7. CONTRIBUTING.md: structure, test suites, files and commands match the repository.
8. Simplicity: redundant, duplicated or needlessly complex code, unused code, code kept
   only for backward compatibility (state the impact on collector and CLI).
9. Comments: missing, wrong, outdated or verbose ones.

### Test review

1. Map the existing tests: endpoints, clients, user roles and error cases covered.
2. Fix weak or missing asserts, duplication, repeated fixtures, wrong names or folders.
3. Add the missing ones: uncovered endpoints, token and password authentication, role
   permissions, tenant isolation, HTTP errors, pagination, unreachable backend.

If a new test finds a bug, fix it only if the fix is small; otherwise report it.

### What goes where

- In the PR: documentation, comments, tests, small fixes and local simplifications that
  do not change behavior. Unused code only after confirmation, in separate commits.
  Carry on with the rest of the review while waiting.
- In the report only: large refactorings, design choices, breaking changes.

### Report (PR description)

- Problems found, by severity, with file and line
- What was fixed and what is left to decide
- Unused code: removed after confirmation, or still waiting
- Tests: changed, moved or added, and what is still uncovered
- Commands run with their result, and what could not be verified

## Git

Conventional Commits, one change per commit, comment-only changes apart. Never merge
the PR.
