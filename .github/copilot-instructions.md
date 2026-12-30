# Repository Instructions

## Project context

- This is a Python 3.9+ FastAPI REST API that reads SQLite databases through SQLAlchemy.
- Pydantic models define and validate API request and response data. Dependencies are pinned in `requirements.txt`; CI currently runs tests on Python 3.12.
- Keep changes compatible with Python 3.9 and the versions and major APIs already used by this project unless a version upgrade is explicitly requested.
- Follow the existing module boundaries: `app.py` defines the FastAPI application and routes, `db_interface.py` handles database access, `models.py` defines API schemas, and `settings.py` provides defaults.
- The project uses `pytest` for testing, with a local Uvicorn server started for integration tests. The test suite is run with `pytest -vv --full-trace --junitxml=pytest-report.xml`. The project uses `black` for formatting and `ruff` for linting.
- The project is hosted on GitHub and uses Pull Requests for code review. Each PR should be focused on a single issue or feature, with tests and documentation updated as needed.
- Follow software engineering best practices for code clarity, maintainability, and test coverage. Avoid unrelated changes, broad refactors, or formatting-only changes unless requested.
  * Some of these best practices include but are not limited to: using clear names, small cohesive functions, type annotations, PEP8 formatting, and avoiding global state or mutable singletons, LEAN, DRY, and SOLID principles.

## Implementation practices

- Inspect the relevant code, tests, configuration, and documentation before changing behavior. Make focused changes and preserve existing API behavior unless the request requires a change.
- Use Python’s existing project conventions and standard library where suitable. Add type annotations to changed or new interfaces, and use clear names and small, cohesive functions.
- Keep FastAPI handlers focused on HTTP concerns and database operations in the database interface. Preserve the `create_app` injection pattern so the application can be tested with a supplied interface.
- Use Pydantic models to validate and document request and response shapes. Validate constraints at the API boundary and return appropriate HTTP status codes and error details.
- Preserve the existing route paths and trailing-slash conventions unless the API change calls for otherwise. Keep OpenAPI documentation accurate when changing endpoint behavior or schemas.
- Use SQLAlchemy expressions and bound values for database queries; never interpolate user-provided values into SQL. Validate table and column names against reflected metadata before using them in a query.
- Manage database connections with context managers. Do not perform blocking database work directly in an `async` endpoint; use synchronous route handlers for synchronous database access, or an appropriate async database stack.
- Handle database and application errors explicitly. Log diagnostic details as appropriate, but do not expose internal exceptions, connection strings, or other sensitive implementation details in API responses.
- Avoid new dependencies, broad refactors, unrelated formatting, and changes to pinned dependency versions unless needed for the requested behavior.

## Tests and TDD

- Use test-driven development for behavior changes: add or update a focused test, run it to confirm the expected failure, implement the smallest fix, and rerun it to confirm it passes.
- Cover API behavior, including successful responses, request validation, relevant error statuses, and edge cases. Test database behavior with controlled inputs and avoid relying on mutable external services or databases.
- Prefer isolated tests and injected dependencies where practical. The existing suite includes integration tests that start a local Uvicorn process; preserve its setup and avoid introducing port conflicts or leaving server processes running.
- Run the focused tests first, then the full suite when appropriate. The project’s documented test command is `pytest tests/`; CI runs `pytest -vv --full-trace --junitxml=pytest-report.xml`.
- Use configured lint, formatting, or build tools when available; do not introduce tools solely to validate a small change.

## Documentation and completion

- Update the README or API documentation when a user-visible endpoint, configuration option, or setup workflow changes.
- Before finishing, inspect the final diff, run appropriate tests and configured checks, and ensure only files relevant to the request were changed.
- If a relevant pre-existing issue blocks validation, report it rather than making unrelated changes.
