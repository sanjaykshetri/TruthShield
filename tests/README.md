# Test Conventions

## Structure
- `conftest.py`: shared fixtures and test setup.
- `test_*.py`: unit and integration tests.

## Naming
- Test files: `test_<module>.py`
- Test functions: `test_<expected_behavior>()`

## Scope
- Keep unit tests fast and deterministic.
- Prefer synthetic or fixture-based data over external dependencies.
