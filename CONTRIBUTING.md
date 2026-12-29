# Contributing to netdoc-sdk

Thank you for your interest in contributing. This document covers the development
workflow, tooling, and conventions used in this project.

---

## Table of Contents

- [Requirements](#requirements)
- [Local Setup](#local-setup)
- [Project Structure](#project-structure)
- [Development Workflow](#development-workflow)
- [Commit Convention](#commit-convention)
- [Running Tests](#running-tests)
- [Code Quality](#code-quality)
- [Releasing](#releasing)

---

## Requirements

- Python `>=3.12, <3.14`
- [Poetry](https://python-poetry.org/) for dependency management
- A checkout of the private backend `NetDocLab/netdoc` next to this repository
  (`../netdoc`): Poetry installs it as a development dependency, the integration
  tests load its Django settings and `update_data.py` reads its `openapi.yaml`.
  Without access to the backend you can edit code and documentation, but not run
  `make install`
- PostgreSQL for the integration tests

---

## Local Setup

```bash
git clone https://github.com/NetDocLab/netdoc.git
git clone https://github.com/NetDocLab/netdoc-sdk.git
cd netdoc-sdk

make install
poetry run pre-commit install --hook-type pre-commit --hook-type commit-msg
```

The integration tests need the backend settings. Create a `.env` file in the repository
root, next to `pyproject.toml`. It is ignored by git: never commit it.

```bash
# For local scripting (not needed by the tests)
DJANGO_DEFAULT_ADDR=0.0.0.0
DJANGO_DEFAULT_PORT=8000
DJANGO_USERNAME=superuser
DJANGO_PASSWORD=change-me

# Database configuration: a PostgreSQL user that can create databases
DB_NAME=netdoc
DB_USERNAME=netdoc
DB_PASSWORD=change-me
# Use host.docker.internal from a container, when PostgreSQL runs on the host
DB_HOST=localhost

# Django configuration for testing
DJANGO_ALLOWED_HOSTS='*'
DJANGO_SECRET_KEY='django-insecure-CHANGE-ME-IN-PRODUCTION'
DJANGO_ENCRYPTION_KEY='django-insecure-CHANGE-ME-IN-PRODUCTION-ERR='
CELERY_BROKER_URL='not-used-in-tests'
SECURE_SSL_REDIRECT='false'
```

Variables already exported in the shell take precedence over `.env`.

The CI also sets `SDK_STRICT=true`, to reject response fields unknown to the models. It is
read before `.env` is loaded, so export it in the shell:

```bash
export SDK_STRICT=true
```

---

## Project Structure

```text
├── src/netdoc_sdk/         # Package, see docs/reference/netdoc_sdk.md
├── tests/
│   ├── conftest.py         # Runs every test with both clients
│   ├── unit/               # No backend, no network: structure and mocked HTTP
│   └── integration/        # Against the real backend and its database
├── docs/                   # MkDocs sources (README and CONTRIBUTING are included)
├── .github/workflows/
│   ├── ci.yml              # Lint, tests and Snyk on every pull request
│   └── cd.yml              # release-please and PyPI publishing on main
├── update_data.py          # Generates models and endpoint methods
├── .pre-commit-config.yaml
├── pyproject.toml
└── Makefile
```

Write each test once: ask for the `client_factory` fixture, or one built on it
(`client`, `client_as`, `admin`), and it runs with both clients. Tests are plain
functions, also for the async client.

To update the generated files after a backend API change:

```bash
poetry run python update_data.py
```

---

## Development Workflow

Every change — no matter how small — follows this flow:

### 1. Create a branch

Branch names should reflect the type and scope of the change:

```bash
git checkout -b fix/null-value-credential-serializer
git checkout -b feat/retry-logic-5xx
git checkout -b chore/bump-ruff
```

### 2. Make your change

Keep changes small and focused. One logical change per commit.
Add or update tests in `tests/` to cover your change.

### 3. Check locally

```bash
make lint        # ruff, pre-commit hooks and mypy
make test        # lint, unit tests and integration tests
make doc         # mkdocs build --strict
```

All of them must pass before opening a pull request.

### 4. Commit

Follow the [Conventional Commits](#commit-convention) format.
The `conventional-pre-commit` hook will reject commits that do not comply.

### 5. Open a pull request

- Target branch: `main`
- The CI pipeline runs when the pull request is opened and on every new push to it
- CI must be green and at least one review approved before merging

### 6. Merge

Delete the branch after the merge.

### 7. Release

`release-please` analyses commits on `main` after each merge and either:

- Updates the pending release pull request, or
- Creates a new one if none exists.

Merging the release pull request triggers the CD pipeline:
creates the git tag, publishes the GitHub Release, and uploads to PyPI.

---

## Commit Convention

This project follows [Conventional Commits](https://www.conventionalcommits.org/).
The format is:

```text
<type>[optional scope]: <short description>

[optional body]

[optional footer]
```

### Types

| Type | When to use | Version bump |
|---|---|---|
| `feat` | New feature | `minor` |
| `fix` | Bug fix | `patch` |
| `chore` | Maintenance, dependencies, config | none |
| `docs` | Documentation only | none |
| `refactor` | Code change with no behaviour change | none |
| `test` | Add or update tests | none |
| `ci` | CI/CD pipeline changes | none |
| `build` | Build system or packaging | none |
| `perf` | Performance improvement | none |

### Scope

Use the module or area name as scope, for example `client`, `models`, `exceptions`
or `deps`.

### Examples

```bash
# New feature → 0.1.9 → 0.2.0
git commit -m "feat(client): add retry logic on 5xx responses"

# Bug fix → 0.1.9 → 0.1.10
git commit -m "fix(client): map proxy errors to ConnectionError"

# Dependencies
git commit -m "chore(deps): bump ruff"

# Documentation
git commit -m "docs: add authentication example to README"

# Breaking change → 0.1.9 → 1.0.0
git commit -m "feat!: remove deprecated v1 authentication method"

# Breaking change with migration notes
git commit -m "feat(client): return typed pages

BREAKING CHANGE: list methods no longer return plain dictionaries."
```

---

## Running Tests

```bash
make unit-test           # unit tests with coverage
make integration-test    # requires PostgreSQL

# A single file or test
poetry run pytest tests/unit/test_client.py
poetry run pytest tests/unit/test_public_api.py::test_every_exported_name_exists --no-cov
```

The minimum required coverage is **80%**, measured on the unit tests. A test marked
`xfail` documents a known defect: remove the marker once it is fixed.

---

## Code Quality

Checks are configured in `pyproject.toml` and `.pre-commit-config.yaml`.
`make lint` runs all of them; outside CI it also fixes what it can. Single tools:

```bash
poetry run ruff check . --fix
poetry run ruff format .
poetry run mypy src/
poetry run pre-commit run bandit --all-files
```

| Tool | Purpose |
|---|---|
| `ruff` | Linting and formatting |
| `mypy` | Static type checking |
| `bandit` | Security analysis |
| `markdownlint` | Markdown linting |
| `yamlfmt` | YAML formatting |

---

## Updating from the backend

The "Update API from backend" workflow (Actions tab, "Run workflow") runs `make update` and lint on
`main`, then opens a pull request. The title is `feat: update API from backend`, a minor release,
when the code changed, and `chore: update dependencies` otherwise. Change it to `feat!` for a
breaking change.

The tests run in the pipeline of that pull request. GitHub starts it only after a user with write
access approves the workflow run from the pull request page. Do not merge before it passes.

---

## Releasing

Releases are fully automated. As a contributor you do not need to manage
version numbers or changelogs manually.

### How it works

1. Every merge to `main` triggers `release-please`
2. It analyses commits since the last release and determines the next version
   according to Conventional Commits:
   - `fix:` → patch bump (`0.1.9 → 0.1.10`)
   - `feat:` → minor bump (`0.1.9 → 0.2.0`)
   - `feat!:` or `BREAKING CHANGE` footer → major bump (`0.1.9 → 1.0.0`)
3. `release-please` opens or updates a release pull request with:
   - Updated version in `pyproject.toml`
   - Updated `CHANGELOG.md`
4. When the release pull request is merged, the CD pipeline:
   - Creates the git tag (e.g. `v0.1.10`)
   - Publishes the GitHub Release with release notes
   - Builds the wheel and sdist
   - Uploads the package to PyPI

> **Note:** `chore:`, `docs:`, `test:`, `ci:`, and `refactor:` commits do not
> trigger a release on their own.
