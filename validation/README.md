# Validation Patterns

This directory contains concrete validation patterns that can be used to implement Wirasm's validation gates in PRPs.

## Directory Structure

### `pytest/`
Python testing patterns and configurations:
- Unit test structures
- Integration test patterns
- Fixture examples
- Test configuration files

### `linting/`
Code quality and linting configurations:
- Python (ruff, black, mypy)
- TypeScript (eslint, prettier)
- Pre-commit hooks
- Configuration files

### `ci-cd/`
Continuous integration and deployment patterns:
- GitHub Actions workflows
- Testing pipelines
- Quality gates
- Deployment configurations

## Usage in PRPs

When creating PRPs, reference these patterns for validation gates:

```markdown
## VALIDATION GATES

1. **Code Quality**
   - Apply linting patterns from `validation/linting/python-setup.md`
   - Run: `ruff check --fix && black . && mypy .`

2. **Unit Tests**
   - Follow test structure from `validation/pytest/test-patterns.py`
   - Run: `pytest tests/ -v --cov=src/`

3. **Integration Tests**
   - Use patterns from `validation/pytest/integration-patterns.py`
   - Run: `pytest tests/integration/ -v`
```

## Validation Philosophy

Following Wirasm's Progressive Success methodology:

1. **Start Simple**: Basic linting and unit tests
2. **Add Layers**: Integration tests, performance tests
3. **Validate Early**: Run validation at each step
4. **Build Confidence**: Each validation gate proves the system works

## Pattern Categories

### Quality Gates
- Syntax and style validation
- Type checking
- Import organization
- Documentation completeness

### Functional Validation
- Unit test coverage
- Edge case handling
- Error condition testing
- Integration verification

### System Validation
- End-to-end testing
- Performance benchmarks
- Security scanning
- Deployment verification