# DjangoSandbox

## Dependency management (Poetry)

This project now uses Poetry instead of `requirements.txt`.

### Local setup

1. Install Poetry (if not installed):
	- `pipx install poetry` (recommended), or
	- `python -m pip install poetry`
2. Install dependencies:
	- `poetry install`
3. Run Django commands:
	- `poetry run python manage.py migrate`
	- `poetry run python manage.py runserver`

### Docker

- The Docker image installs dependencies with Poetry using `pyproject.toml`.
- Debug compose also runs through Poetry and uses `debugpy` from Poetry dependencies.

Legacy `requirements.txt` has been removed as part of this migration.
