# Python Linting Configuration

This document provides standard configurations for Python code quality tools that can be referenced in PRP validation gates.

## Ruff Configuration

Create `ruff.toml` or add to `pyproject.toml`:

```toml
[tool.ruff]
# Same as Black.
line-length = 88
indent-width = 4

# Assume Python 3.8+
target-version = "py38"

[tool.ruff.lint]
# Enable Pyflakes (`F`) and a subset of the pycodestyle (`E`) codes by default.
select = [
    # Pyflakes
    "F",
    # pycodestyle
    "E",
    # Warning
    "W",
    # isort
    "I",
    # pydocstyle
    "D",
    # pyupgrade
    "UP",
    # flake8-bugbear
    "B",
    # flake8-simplify
    "SIM",
    # flake8-comprehensions
    "C4",
]

ignore = [
    # Allow non-abstract empty methods in abstract base classes
    "B027",
    # Allow boolean positional values in function calls
    "FBT003",
    # Ignore complexity
    "C901", "PLR0911", "PLR0912", "PLR0913", "PLR0915",
]

# Allow fix for all enabled rules (when `--fix`) is provided.
fixable = ["ALL"]
unfixable = []

# Allow unused variables when underscore-prefixed.
dummy-variable-rgx = "^(_+|(_+[a-zA-Z0-9_]*[a-zA-Z0-9]+?))$"

[tool.ruff.format]
# Like Black, use double quotes for strings.
quote-style = "double"

# Like Black, indent with spaces, rather than tabs.
indent-style = "space"

# Like Black, respect magic trailing commas.
skip-magic-trailing-comma = false

# Like Black, automatically detect the appropriate line ending.
line-ending = "auto"

[tool.ruff.lint.pydocstyle]
convention = "google"

[tool.ruff.lint.per-file-ignores]
"__init__.py" = ["F401"]
"tests/**/*" = ["S101", "D103"]
```

## Black Configuration

Add to `pyproject.toml`:

```toml
[tool.black]
line-length = 88
target-version = ['py38']
include = '\.pyi?$'
extend-exclude = '''
/(
  # directories
  \.eggs
  | \.git
  | \.hg
  | \.mypy_cache
  | \.tox
  | \.venv
  | build
  | dist
)/
'''
```

## MyPy Configuration

Create `mypy.ini` or add to `pyproject.toml`:

```toml
[tool.mypy]
python_version = "3.8"
warn_return_any = true
warn_unused_configs = true
disallow_untyped_defs = true
disallow_incomplete_defs = true
check_untyped_defs = true
disallow_untyped_decorators = true
no_implicit_optional = true
warn_redundant_casts = true
warn_unused_ignores = true
warn_no_return = true
warn_unreachable = true
strict_equality = true

[[tool.mypy.overrides]]
module = "tests.*"
ignore_errors = true

[[tool.mypy.overrides]]
module = [
    "pandas.*",
    "numpy.*",
    "matplotlib.*",
]
ignore_missing_imports = true
```

## Pre-commit Configuration

Create `.pre-commit-config.yaml`:

```yaml
repos:
  - repo: https://github.com/pre-commit/pre-commit-hooks
    rev: v4.4.0
    hooks:
      - id: trailing-whitespace
      - id: end-of-file-fixer
      - id: check-yaml
      - id: check-added-large-files
      - id: check-merge-conflict
      - id: debug-statements

  - repo: https://github.com/astral-sh/ruff-pre-commit
    rev: v0.1.6
    hooks:
      - id: ruff
        args: [--fix, --exit-non-zero-on-fix]
      - id: ruff-format

  - repo: https://github.com/pre-commit/mirrors-mypy
    rev: v1.7.1
    hooks:
      - id: mypy
        additional_dependencies: [pydantic, types-requests]
```

## Validation Commands

Use these commands in PRP validation gates:

### Basic Quality Check
```bash
# Run ruff linting and auto-fix
ruff check --fix .

# Format code with ruff
ruff format .

# Type checking with mypy
mypy src/
```

### Comprehensive Quality Gate
```bash
# Full quality pipeline
ruff check --fix . && \
ruff format . && \
mypy src/ && \
echo "✅ Code quality validation passed"
```

### Pre-commit Setup
```bash
# Install pre-commit hooks
pre-commit install

# Run on all files
pre-commit run --all-files
```

## Integration in PRPs

Reference these configurations in your PRPs:

```markdown
## VALIDATION GATES

### Code Quality Gate
1. **Linting**: Apply configuration from `validation/linting/python-config.md`
2. **Commands**: 
   ```bash
   ruff check --fix .
   ruff format .
   mypy src/
   ```
3. **Success Criteria**: All linting passes with no errors
4. **Fix Issues**: Auto-fix where possible, manual fix for complex issues

### Pre-commit Integration
1. **Setup**: Copy `.pre-commit-config.yaml` from validation patterns
2. **Install**: Run `pre-commit install`
3. **Validation**: All commits must pass pre-commit hooks
```

## Common Issues and Solutions

### Ruff Issues
- **Import sorting**: Let ruff handle import organization automatically
- **Line length**: Use 88 characters (Black standard)
- **Docstring format**: Follow Google style conventions

### MyPy Issues
- **Missing type hints**: Add type hints to all function signatures
- **Import errors**: Add `ignore_missing_imports = true` for third-party libraries
- **Gradual adoption**: Start with `--ignore-errors` for existing code

### Black Formatting
- **String quotes**: Use double quotes consistently
- **Line breaks**: Trust Black's formatting decisions
- **Magic trailing comma**: Use trailing commas to control formatting