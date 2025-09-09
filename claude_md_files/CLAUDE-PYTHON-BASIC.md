# CLAUDE.md

This file provides comprehensive guidance to Claude Code when working with Python code in this repository.

## Core Development Philosophy

### KISS (Keep It Simple, Stupid)

Simplicity should be a key goal in design. Choose straightforward solutions over complex ones whenever possible. Simple solutions are easier to understand, maintain, and debug.

### YAGNI (You Aren't Gonna Need It)

Avoid building functionality on speculation. Implement features only when they are needed, not when you anticipate they might be useful in the future.

### Design Principles

- **Dependency Inversion**: High-level modules should not depend on low-level modules. Both should depend on abstractions.
- **Open/Closed Principle**: Software entities should be open for extension but closed for modification.
- **Single Responsibility**: Each function, class, and module should have one clear purpose.
- **Fail Fast**: Check for potential errors early and raise exceptions immediately when issues occur.

## 🧱 Code Structure & Modularity

### File and Function Limits

- **Never create a file longer than 500 lines of code**. If approaching this limit, refactor by splitting into modules.
- **Functions should be under 50 lines** with a single, clear responsibility.
- **Classes should be under 100 lines** and represent a single concept or entity.
- **Organize code into clearly separated modules**, grouped by feature or responsibility.
- **Line lenght should be max 100 characters** ruff rule in pyproject.toml

### Project Architecture

Follow strict vertical slice architecture with tests living next to the code they test:

```
src/project/
    __init__.py
    main.py
    tests/
        test_main.py
    conftest.py

    # Core modules
    database/
        __init__.py
        connection.py
        models.py
        tests/
            test_connection.py
            test_models.py

    auth/
        __init__.py
        authentication.py
        authorization.py
        tests/
            test_authentication.py
            test_authorization.py

    # Feature slices
    features/
        user_management/
            __init__.py
            handlers.py
            validators.py
            tests/
                test_handlers.py
                test_validators.py

        payment_processing/
            __init__.py
            processor.py
            gateway.py
            tests/
                test_processor.py
                test_gateway.py
```

## 🛠️ Development Environment

### Traditional Package Management

This project uses requirements.txt files for dependency management with your organization's internal build system.

```bash
# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# or
.venv\Scripts\activate     # Windows

# Install dependencies
pip install -r requirements.txt

# Install development dependencies (if separate file exists)
pip install -r requirements-dev.txt

# Add a new package
# 1. Add package name to requirements.txt
# 2. Install with pip
pip install package_name

# Generate requirements from current environment
pip freeze > requirements.txt

# Use your organization's internal build system for:
# - Dependency resolution and security scanning
# - Environment setup and deployment
# - Testing and CI/CD integration
```

### Development Commands

```bash
# Activate virtual environment first
source .venv/bin/activate  # Linux/Mac
# or
.venv\Scripts\activate     # Windows

# Run all tests
pytest

# Run specific tests with verbose output
pytest tests/test_module.py -v

# Run tests with coverage
pytest --cov=src --cov-report=html

# Format code
ruff format .

# Check linting
ruff check .

# Fix linting issues automatically
ruff check --fix .

# Type checking
mypy src/

# Run pre-commit hooks
pre-commit run --all-files
```

## 📋 Style & Conventions

### Python Style Guide

- **Follow PEP8** with these specific choices:
  - Line length: 100 characters (set by Ruff in pyproject.toml)
  - Use double quotes for strings
  - Use trailing commas in multi-line structures
- **Always use type hints** for function signatures and class attributes
- **Format with `ruff format`** (faster alternative to Black)
- **Use `pydantic` v2** for data validation and settings management

### Docstring Standards

Use Google-style docstrings for all public functions, classes, and modules:

```python
def calculate_discount(
    price: Decimal,
    discount_percent: float,
    min_amount: Decimal = Decimal("0.01")
) -> Decimal:
    """
    Calculate the discounted price for a product.

    Args:
        price: Original price of the product
        discount_percent: Discount percentage (0-100)
        min_amount: Minimum allowed final price

    Returns:
        Final price after applying discount

    Raises:
        ValueError: If discount_percent is not between 0 and 100
        ValueError: If final price would be below min_amount

    Example:
        >>> calculate_discount(Decimal("100"), 20)
        Decimal('80.00')
    """
```

### Naming Conventions

- **Variables and functions**: `snake_case`
- **Classes**: `PascalCase`
- **Constants**: `UPPER_SNAKE_CASE`
- **Private attributes/methods**: `_leading_underscore`
- **Type aliases**: `PascalCase`
- **Enum values**: `UPPER_SNAKE_CASE`

## 🆕 Modern Python Features (3.10+)

### Structural Pattern Matching

```python
# Match statements for complex conditionals
def process_response(response: dict) -> str:
    match response:
        case {"status": 200, "data": data}:
            return f"Success: {data}"
        case {"status": 404}:
            return "Not found"
        case {"status": int(code)} if code >= 500:
            return f"Server error: {code}"
        case _:
            return "Unknown response format"

# Match with guards and capture
def analyze_data(item: Any) -> str:
    match item:
        case [x, y] if x > y:
            return f"Descending pair: {x}, {y}"
        case [x, y]:
            return f"Ascending pair: {x}, {y}"
        case {"name": str(name), "age": int(age)} if age >= 18:
            return f"Adult: {name}"
        case _:
            return "Unknown data structure"
```

### Generic Type Parameters (3.12+)

```python
# Modern generic syntax without TypeVar
from collections.abc import Sequence

def process_items[T](items: Sequence[T]) -> list[T]:
    """Process items of any type."""
    return [item for item in items if item is not None]

# Generic classes with constraints
class Repository[T: BaseModel]:
    """Generic repository for any model type."""
    
    def __init__(self, model_type: type[T]) -> None:
        self.model_type = model_type
    
    def create(self, data: dict) -> T:
        return self.model_type(**data)

# Usage
user_repo = Repository[User](User)
product_repo = Repository[Product](Product)
```

### Enhanced Error Handling

```python
# Exception groups and except* (3.11+)
async def process_multiple_requests() -> None:
    errors = []
    
    try:
        await gather_requests()
    except* ValueError as eg:
        # Handle multiple ValueError instances
        for error in eg.exceptions:
            logger.error(f"Validation error: {error}")
    except* ConnectionError as eg:
        # Handle connection errors separately
        for error in eg.exceptions:
            logger.error(f"Connection failed: {error}")

# Enhanced error messages with add_note()
def validate_user_data(data: dict) -> User:
    try:
        return User(**data)
    except ValidationError as e:
        e.add_note(f"Input data: {data}")
        e.add_note("Check field types and constraints")
        raise

# Context managers with exception handling
async def safe_database_operation():
    try:
        async with database.transaction():
            # Database operations here
            result = await perform_operations()
            return result
    except DatabaseError as e:
        e.add_note("Transaction rolled back automatically")
        raise
```

### Dataclasses for Simple Structures

```python
from dataclasses import dataclass, field
from typing import ClassVar

@dataclass(frozen=True, slots=True)  # Immutable and memory efficient
class Point:
    x: float
    y: float
    _instances: ClassVar[list['Point']] = field(default_factory=list, init=False)
    
    def __post_init__(self) -> None:
        Point._instances.append(self)
    
    def distance_to(self, other: 'Point') -> float:
        return ((self.x - other.x)**2 + (self.y - other.y)**2)**0.5

@dataclass
class APIConfig:
    base_url: str
    timeout: int = 30
    retries: int = 3
    headers: dict[str, str] = field(default_factory=dict)
    
    def __post_init__(self) -> None:
        if not self.base_url.startswith(('http://', 'https://')):
            raise ValueError("base_url must include protocol")

# Use dataclasses for configuration and simple data structures
# Use Pydantic for validation-heavy models and API serialization
```

## 🧪 Testing Strategy

### Test-Driven Development (TDD)

1. **Write the test first** - Define expected behavior before implementation
2. **Watch it fail** - Ensure the test actually tests something
3. **Write minimal code** - Just enough to make the test pass
4. **Refactor** - Improve code while keeping tests green
5. **Repeat** - One test at a time

### Enhanced Testing Best Practices

```python
# Always use pytest fixtures for setup
import pytest
from datetime import datetime
from unittest.mock import AsyncMock, patch
import httpx

@pytest.fixture
def sample_user():
    """Provide a sample user for testing."""
    return User(
        id=123,
        name="Test User",
        email="test@example.com",
        created_at=datetime.now()
    )

# Use descriptive test names
def test_user_can_update_email_when_valid(sample_user):
    """Test that users can update their email with valid input."""
    new_email = "newemail@example.com"
    sample_user.update_email(new_email)
    assert sample_user.email == new_email

# Test edge cases and error conditions
def test_user_update_email_fails_with_invalid_format(sample_user):
    """Test that invalid email formats are rejected."""
    with pytest.raises(ValidationError) as exc_info:
        sample_user.update_email("not-an-email")
    assert "Invalid email format" in str(exc_info.value)

# Parametrized testing for comprehensive coverage
@pytest.mark.parametrize("input_email,expected_valid", [
    ("", False),
    ("user", False),
    ("user@example.com", True),
    ("user@", False),
    ("user@domain", False),
    ("valid.email+tag@domain.co.uk", True),
    ("a" * 255 + "@domain.com", False),  # Too long
])
def test_email_validation_comprehensive(input_email, expected_valid):
    """Test email validation with various inputs."""
    result = is_valid_email(input_email)
    assert result == expected_valid

# Async testing patterns
@pytest.mark.asyncio
async def test_async_user_creation():
    """Test asynchronous user creation with database interaction."""
    user_data = {
        "name": "Async User",
        "email": "async@example.com"
    }
    
    async with AsyncClient() as client:
        response = await client.post("/users/", json=user_data)
        assert response.status_code == 201
        created_user = response.json()
        assert created_user["email"] == user_data["email"]

# Mock external dependencies
@patch('external_service.send_email')
def test_user_registration_sends_welcome_email(mock_send_email):
    """Test that user registration triggers welcome email."""
    mock_send_email.return_value = True
    
    user = User.create({
        "name": "New User",
        "email": "new@example.com"
    })
    
    mock_send_email.assert_called_once_with(
        to="new@example.com",
        template="welcome",
        context={"name": "New User"}
    )

# Property-based testing with Hypothesis
from hypothesis import given, strategies as st

@given(st.text(min_size=1, max_size=100))
def test_user_name_sanitization(name):
    """Test user name sanitization with random inputs."""
    sanitized = sanitize_user_name(name)
    assert len(sanitized) <= 100
    assert not any(char in sanitized for char in '<>"&')

# Test fixtures with database cleanup
@pytest.fixture
async def clean_database():
    """Provide clean database state for each test."""
    # Setup: Create test database
    await create_test_tables()
    
    yield  # Test runs here
    
    # Teardown: Clean up test data
    await cleanup_test_data()

# Integration testing with test client
from fastapi.testclient import TestClient

@pytest.fixture
def test_client():
    """Provide test client for API testing."""
    return TestClient(app)

def test_api_user_crud_workflow(test_client):
    """Test complete user CRUD workflow."""
    # Create
    user_data = {"name": "Test User", "email": "test@example.com"}
    response = test_client.post("/users/", json=user_data)
    assert response.status_code == 201
    user = response.json()
    
    # Read
    response = test_client.get(f"/users/{user['id']}")
    assert response.status_code == 200
    
    # Update
    update_data = {"name": "Updated User"}
    response = test_client.put(f"/users/{user['id']}", json=update_data)
    assert response.status_code == 200
    
    # Delete
    response = test_client.delete(f"/users/{user['id']}")
    assert response.status_code == 204
```

### Test Organization

- Unit tests: Test individual functions/methods in isolation
- Integration tests: Test component interactions
- End-to-end tests: Test complete user workflows
- Keep test files next to the code they test
- Use `conftest.py` for shared fixtures
- Aim for 80%+ code coverage, but focus on critical paths

## 🚨 Error Handling

### Exception Best Practices

```python
# Create custom exceptions for your domain
class PaymentError(Exception):
    """Base exception for payment-related errors."""
    pass

class InsufficientFundsError(PaymentError):
    """Raised when account has insufficient funds."""
    def __init__(self, required: Decimal, available: Decimal):
        self.required = required
        self.available = available
        super().__init__(
            f"Insufficient funds: required {required}, available {available}"
        )

# Use specific exception handling
try:
    process_payment(amount)
except InsufficientFundsError as e:
    logger.warning(f"Payment failed: {e}")
    return PaymentResult(success=False, reason="insufficient_funds")
except PaymentError as e:
    logger.error(f"Payment error: {e}")
    return PaymentResult(success=False, reason="payment_error")

# Use context managers for resource management
from contextlib import contextmanager

@contextmanager
def database_transaction():
    """Provide a transactional scope for database operations."""
    conn = get_connection()
    trans = conn.begin_transaction()
    try:
        yield conn
        trans.commit()
    except Exception:
        trans.rollback()
        raise
    finally:
        conn.close()
```

### Logging Strategy

```python
import logging
from functools import wraps

# Configure structured logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

# Log function entry/exit for debugging
def log_execution(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        logger.debug(f"Entering {func.__name__}")
        try:
            result = func(*args, **kwargs)
            logger.debug(f"Exiting {func.__name__} successfully")
            return result
        except Exception as e:
            logger.exception(f"Error in {func.__name__}: {e}")
            raise
    return wrapper
```

## 🔧 Configuration Management

### Environment Variables and Settings (Pydantic v2)

```python
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field, field_validator
from functools import lru_cache
from typing import Optional

class Settings(BaseSettings):
    """Application settings with validation and security."""
    
    # Required settings
    database_url: str = Field(..., description="Database connection URL")
    api_key: str = Field(..., description="API key for authentication")
    
    # Optional settings with defaults
    app_name: str = Field(default="MyApp", description="Application name")
    debug: bool = Field(default=False, description="Enable debug mode")
    redis_url: str = Field(default="redis://localhost:6379", description="Redis URL")
    max_connections: int = Field(default=100, ge=1, le=1000, description="Max DB connections")
    
    # Environment-specific settings
    environment: str = Field(default="development", description="Runtime environment")
    log_level: str = Field(default="INFO", description="Logging level")
    
    # Security settings
    secret_key: str = Field(..., min_length=32, description="Secret key for encryption")
    allowed_hosts: list[str] = Field(default=["localhost"], description="Allowed hostnames")
    
    # Pydantic v2 configuration
    model_config = SettingsConfigDict(
        env_file='.env',
        env_file_encoding='utf-8',
        case_sensitive=False,
        extra='forbid',  # Fail on unknown environment variables
        validate_default=True
    )
    
    # Validation methods
    @field_validator('database_url')
    @classmethod
    def validate_database_url(cls, v: str) -> str:
        """Ensure database URL has proper format."""
        if not v.startswith(('postgresql://', 'sqlite://', 'mysql://')):
            raise ValueError('database_url must start with supported scheme')
        if 'localhost' in v and 'sslmode=disable' not in v:
            # For local development, allow non-SSL
            pass
        elif 'sslmode' not in v:
            raise ValueError('Production database URL must specify sslmode')
        return v
    
    @field_validator('environment')
    @classmethod
    def validate_environment(cls, v: str) -> str:
        """Validate environment value."""
        allowed = {'development', 'staging', 'production', 'testing'}
        if v.lower() not in allowed:
            raise ValueError(f'environment must be one of: {allowed}')
        return v.lower()
    
    @field_validator('log_level')
    @classmethod
    def validate_log_level(cls, v: str) -> str:
        """Validate log level."""
        allowed = {'DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL'}
        v_upper = v.upper()
        if v_upper not in allowed:
            raise ValueError(f'log_level must be one of: {allowed}')
        return v_upper

@lru_cache()
def get_settings() -> Settings:
    """Get cached settings instance."""
    return Settings()

# Usage with dependency injection
from fastapi import Depends

def get_app_settings() -> Settings:
    """FastAPI dependency for settings."""
    return get_settings()

# Example usage in routes
async def health_check(settings: Settings = Depends(get_app_settings)):
    """Health check endpoint with settings."""
    return {
        "status": "healthy",
        "app_name": settings.app_name,
        "environment": settings.environment,
        "debug": settings.debug
    }

# Settings validation example
try:
    settings = get_settings()
    print(f"App: {settings.app_name} ({settings.environment})")
except ValidationError as e:
    print(f"Configuration error: {e}")
    exit(1)
```

## 🏗️ Data Models and Validation

### Example Pydantic Models strict with pydantic v2

```python
from pydantic import BaseModel, Field, field_validator, EmailStr
from datetime import datetime
from typing import Optional, List
from decimal import Decimal

class ProductBase(BaseModel):
    """Base product model with common fields."""
    name: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = None
    price: Decimal = Field(..., gt=0, decimal_places=2)
    category: str
    tags: List[str] = []

    @field_validator('price')
    @classmethod
    def validate_price(cls, v):
        if v > Decimal('1000000'):
            raise ValueError('Price cannot exceed 1,000,000')
        return v

    model_config = {
        'json_encoders': {
            Decimal: str,
            datetime: lambda v: v.isoformat()
        }
    }

class ProductCreate(ProductBase):
    """Model for creating new products."""
    pass

class ProductUpdate(BaseModel):
    """Model for updating products - all fields optional."""
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    description: Optional[str] = None
    price: Optional[Decimal] = Field(None, gt=0, decimal_places=2)
    category: Optional[str] = None
    tags: Optional[List[str]] = None

class Product(ProductBase):
    """Complete product model with database fields."""
    id: int
    created_at: datetime
    updated_at: datetime
    is_active: bool = True

    model_config = {
        'from_attributes': True  # Enable ORM mode
    }
```

## 🔄 Git Workflow

### Branch Strategy

- `main` - Production-ready code
- `develop` - Integration branch for features
- `feature/*` - New features
- `fix/*` - Bug fixes
- `docs/*` - Documentation updates
- `refactor/*` - Code refactoring
- `test/*` - Test additions or fixes

### Commit Message Format

Never include claude code, or written by claude code in commit messages

```
<type>(<scope>): <subject>

<body>

<footer>
```

Types: feat, fix, docs, style, refactor, test, chore

Example:
```
feat(auth): add two-factor authentication

- Implement TOTP generation and validation
- Add QR code generation for authenticator apps
- Update user model with 2FA fields

Closes #123
```

## 🗄️ Database Naming Standards

### Simplified Primary Key Strategy
Use consistent, simple primary keys across all tables for maintainability:

```sql
-- ✅ RECOMMENDED: Simple, consistent primary keys
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email VARCHAR(255) UNIQUE NOT NULL,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE posts (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id),
    title VARCHAR(500) NOT NULL,
    content TEXT,
    created_at TIMESTAMP DEFAULT NOW()
);
```

### Field Naming Conventions

```sql
-- Primary keys: Always 'id'
id UUID PRIMARY KEY

-- Foreign keys: {referenced_table}_id
user_id, post_id, category_id

-- Timestamps: {action}_at
created_at, updated_at, deleted_at, published_at

-- Booleans: is_{state} or {state}_flag
is_active, is_published, email_verified

-- Counts: {entity}_count
post_count, comment_count, view_count

-- JSON fields: {context}_data
profile_data, settings_data, metadata
```

### Simplified Repository Pattern

Clean repository implementation without entity-specific complexity:

```python
from typing import TypeVar, Generic, Optional, List
from uuid import UUID

T = TypeVar('T', bound=BaseModel)

class BaseRepository(Generic[T]):
    """Simple, consistent repository pattern."""
    
    def __init__(self, model_class: type[T], table_name: str):
        self.model_class = model_class
        self.table_name = table_name
    
    async def get_by_id(self, id: UUID) -> Optional[T]:
        query = f"SELECT * FROM {self.table_name} WHERE id = :id"
        result = await self.db.fetch_one(query, {"id": id})
        return self.model_class(**result) if result else None
    
    async def create(self, data: T) -> T:
        fields = data.model_dump(exclude={"id"})
        columns = ", ".join(fields.keys())
        values = ", ".join(f":{k}" for k in fields.keys())
        
        query = f"""
            INSERT INTO {self.table_name} ({columns}) 
            VALUES ({values}) 
            RETURNING *
        """
        result = await self.db.fetch_one(query, fields)
        return self.model_class(**result)

# Usage
class UserRepository(BaseRepository[User]):
    def __init__(self):
        super().__init__(User, "users")

class PostRepository(BaseRepository[Post]):
    def __init__(self):
        super().__init__(Post, "posts")
```

### Model-Database Alignment

Models use simple, consistent field naming:

```python
class User(BaseModel):
    """User model with simple, consistent fields."""
    id: UUID = Field(default_factory=uuid4)
    email: str = Field(..., max_length=255)
    name: str = Field(..., max_length=100)
    is_active: bool = True
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(UTC))

    model_config = {
        'from_attributes': True,
        'json_encoders': {
            datetime: lambda v: v.isoformat(),
            UUID: str
        }
    }

class Post(BaseModel):
    """Post model with foreign key relationship."""
    id: UUID = Field(default_factory=uuid4)
    user_id: UUID  # Foreign key to users.id
    title: str = Field(..., max_length=500)
    content: str
    is_published: bool = False
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))

    model_config = {'from_attributes': True}
```

### API Route Standards

```python
# ✅ CLEAN: RESTful with simple, consistent naming
from fastapi import APIRouter

users_router = APIRouter(prefix="/api/v1/users", tags=["users"])
posts_router = APIRouter(prefix="/api/v1/posts", tags=["posts"])

@users_router.get("/{id}")              # GET /api/v1/users/{id}
@users_router.put("/{id}")              # PUT /api/v1/users/{id}
@users_router.delete("/{id}")           # DELETE /api/v1/users/{id}

# Sub-resources
@users_router.get("/{id}/posts")        # GET /api/v1/users/{id}/posts
@posts_router.get("/")                  # GET /api/v1/posts?user_id={id}
```

**Benefits of Simplified Approach**:
- ✅ Easier to understand and maintain
- ✅ Consistent across all tables and models
- ✅ Reduced complexity in repository patterns
- ✅ Standard conventions familiar to most developers

## 📝 Documentation Standards

### Code Documentation

- Every module should have a docstring explaining its purpose
- Public functions must have complete docstrings
- Complex logic should have inline comments with `# Reason:` prefix
- Keep README.md updated with setup instructions and examples
- Maintain CHANGELOG.md for version history

### API Documentation

```python
from fastapi import APIRouter, HTTPException, status
from typing import List

router = APIRouter(prefix="/products", tags=["products"])

@router.get(
    "/",
    response_model=List[Product],
    summary="List all products",
    description="Retrieve a paginated list of all active products"
)
async def list_products(
    skip: int = 0,
    limit: int = 100,
    category: Optional[str] = None
) -> List[Product]:
    """
    Retrieve products with optional filtering.

    - **skip**: Number of products to skip (for pagination)
    - **limit**: Maximum number of products to return
    - **category**: Filter by product category
    """
    # Implementation here
```

## 🚀 Performance Considerations

### Optimization Guidelines

- Profile before optimizing - use `cProfile` or `py-spy`
- Use `lru_cache` for expensive computations
- Prefer generators for large datasets
- Use `asyncio` for I/O-bound operations
- Consider `multiprocessing` for CPU-bound tasks
- Cache database queries appropriately

### Example Optimization

```python
from functools import lru_cache
import asyncio
from typing import AsyncIterator

@lru_cache(maxsize=1000)
def expensive_calculation(n: int) -> int:
    """Cache results of expensive calculations."""
    # Complex computation here
    return result

async def process_large_dataset() -> AsyncIterator[dict]:
    """Process large dataset without loading all into memory."""
    async with aiofiles.open('large_file.json', mode='r') as f:
        async for line in f:
            data = json.loads(line)
            # Process and yield each item
            yield process_item(data)
```

## 🛡️ Security Best Practices

### Security Guidelines

- Never commit secrets - use environment variables
- Validate all user input with Pydantic
- Use parameterized queries for database operations
- Implement rate limiting for APIs
- Keep dependencies updated via your organization's internal build system
- Use HTTPS for all external communications
- Implement proper authentication and authorization

### Enhanced Security Implementation (OWASP Aligned)

```python
from passlib.context import CryptContext
import secrets
from html import escape
from urllib.parse import quote
import re
from functools import wraps
import time
from collections import defaultdict

# Password security
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str) -> str:
    """Hash password using bcrypt."""
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a password against its hash."""
    return pwd_context.verify(plain_password, hashed_password)

def generate_secure_token(length: int = 32) -> str:
    """Generate a cryptographically secure random token."""
    return secrets.token_urlsafe(length)

# Input sanitization (OWASP A03: Injection)
def sanitize_html_input(text: str) -> str:
    """Sanitize user input for HTML contexts."""
    return escape(text).replace("'", "&#x27;").replace('"', "&quot;")

def sanitize_sql_identifier(identifier: str) -> str:
    """Validate and sanitize SQL identifiers."""
    if not re.match(r'^[a-zA-Z_][a-zA-Z0-9_]*$', identifier):
        raise ValueError("Invalid SQL identifier")
    return identifier

def validate_email_format(email: str) -> bool:
    """Validate email format with comprehensive regex."""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email)) and len(email) <= 254

# Rate limiting (OWASP A07: Authentication Failures)
request_counts = defaultdict(list)

def rate_limit(max_requests: int = 10, window_minutes: int = 1):
    """Rate limiting decorator."""
    def decorator(func):
        @wraps(func)
        def wrapper(request, *args, **kwargs):
            client_ip = request.client.host
            now = time.time()
            window_start = now - (window_minutes * 60)
            
            # Clean old requests
            request_counts[client_ip] = [
                req_time for req_time in request_counts[client_ip] 
                if req_time > window_start
            ]
            
            if len(request_counts[client_ip]) >= max_requests:
                raise HTTPException(
                    status_code=429,
                    detail="Rate limit exceeded"
                )
            
            request_counts[client_ip].append(now)
            return func(request, *args, **kwargs)
        return wrapper
    return decorator

# SQL injection prevention (OWASP A03: Injection)
from sqlalchemy import text

# ❌ NEVER do this:
def bad_query(user_id: str):
    query = f"SELECT * FROM users WHERE id = {user_id}"
    return conn.execute(query)

# ✅ Always use parameterized queries:
def safe_query(user_id: str):
    query = text("SELECT * FROM users WHERE id = :user_id")
    return conn.execute(query, {"user_id": user_id})

# Content Security Policy headers
def add_security_headers(response):
    """Add comprehensive security headers."""
    response.headers.update({
        'Content-Security-Policy': (
            "default-src 'self'; "
            "script-src 'self' 'unsafe-inline'; "
            "style-src 'self' 'unsafe-inline'; "
            "img-src 'self' data: https:; "
            "connect-src 'self'"
        ),
        'X-Frame-Options': 'DENY',
        'X-Content-Type-Options': 'nosniff',
        'X-XSS-Protection': '1; mode=block',
        'Strict-Transport-Security': 'max-age=31536000; includeSubDomains',
        'Referrer-Policy': 'strict-origin-when-cross-origin'
    })
    return response

# Session security
def create_secure_session(user_id: str) -> dict:
    """Create a secure session with proper attributes."""
    session_data = {
        'user_id': user_id,
        'created_at': time.time(),
        'csrf_token': secrets.token_urlsafe(32),
        'session_id': secrets.token_urlsafe(64)
    }
    return session_data
```

## 🔍 Debugging Tools

### Debugging Commands

```bash
# Interactive debugging with ipdb
pip install ipdb
# Add breakpoint: import ipdb; ipdb.set_trace()

# Memory profiling
pip install memory-profiler
python -m memory_profiler script.py

# Line profiling
pip install line-profiler
# Add @profile decorator to functions

# Debug with rich traceback
pip install rich
# In code: from rich.traceback import install; install()
```

### Complete Pre-commit Configuration

```yaml
# .pre-commit-config.yaml
repos:
  # Ruff - Python linting and formatting
  - repo: https://github.com/astral-sh/ruff-pre-commit
    rev: v0.5.0
    hooks:
      - id: ruff
        name: Ruff linter
        args: [--fix]
      - id: ruff-format
        name: Ruff formatter

  # Type checking with mypy
  - repo: https://github.com/pre-commit/mirrors-mypy
    rev: v1.10.0
    hooks:
      - id: mypy
        additional_dependencies: [pydantic, fastapi, sqlalchemy, types-requests]
        args: [--strict]

  # Security checking
  - repo: https://github.com/PyCQA/bandit
    rev: '1.7.5'
    hooks:
      - id: bandit
        args: ['-r', '.', '-f', 'json', '-o', 'bandit-report.json']

  # Shell script linting
  - repo: https://github.com/shellcheck-py/shellcheck-py
    rev: v0.9.0.5
    hooks:
      - id: shellcheck

  # YAML/JSON formatting
  - repo: https://github.com/pre-commit/pre-commit-hooks
    rev: v4.4.0
    hooks:
      - id: trailing-whitespace
      - id: end-of-file-fixer
      - id: check-yaml
      - id: check-json
      - id: check-merge-conflict
      - id: check-added-large-files
        args: ['--maxkb=500']

  # Custom hooks for project standards
  - repo: local
    hooks:
      - id: no-grep
        name: Use rg instead of grep
        entry: 'grep\s+-[rR]'
        language: pygrep
        types: [shell]
        pass_filenames: false
      - id: no-find-name
        name: Use rg instead of find -name
        entry: 'find\s+\S+\s+-name'
        language: pygrep
        types: [shell]
        pass_filenames: false
      - id: pytest-check
        name: Ensure tests pass
        entry: pytest
        language: system
        pass_filenames: false
        always_run: true
        stages: [commit]
```

### Installation and Setup

```bash
# Install pre-commit
pip install pre-commit

# Install hooks
pre-commit install

# Run hooks on all files (first time)
pre-commit run --all-files

# Update hook versions
pre-commit autoupdate
```

## 📊 Monitoring and Observability

### Structured Logging

```python
import structlog

logger = structlog.get_logger()

# Log with context
logger.info(
    "payment_processed",
    user_id=user.id,
    amount=amount,
    currency="USD",
    processing_time=processing_time
)
```

## 📚 Useful Resources

### Essential Tools

- UV Documentation: https://github.com/astral-sh/uv
- Ruff: https://github.com/astral-sh/ruff
- Pytest: https://docs.pytest.org/
- Pydantic: https://docs.pydantic.dev/
- FastAPI: https://fastapi.tiangolo.com/

### Python Best Practices

- PEP 8: https://pep8.org/
- PEP 484 (Type Hints): https://www.python.org/dev/peps/pep-0484/
- The Hitchhiker's Guide to Python: https://docs.python-guide.org/

## ⚠️ Important Notes

- **NEVER ASSUME OR GUESS** - When in doubt, ask for clarification
- **Always verify file paths and module names** before use
- **Keep CLAUDE.md updated** when adding new patterns or dependencies
- **Test your code** - No feature is complete without tests
- **Document your decisions** - Future developers (including yourself) will thank you

## 🔍 Search Command Requirements

**CRITICAL**: Always use `rg` (ripgrep) instead of traditional `grep` and `find` commands:

```bash
# ❌ Don't use grep
grep -r "pattern" .

# ✅ Use rg instead
rg "pattern"

# ❌ Don't use find with name
find . -name "*.py"

# ✅ Use rg with file filtering
rg --files | rg "\.py$"
# or
rg --files -g "*.py"
```

**Pre-commit Hook Enforcement:**

```yaml
# .pre-commit-config.yaml
repos:
  - repo: local
    hooks:
      - id: no-grep
        name: Use rg instead of grep
        entry: 'grep\s+-[rR]'
        language: pygrep
        types: [shell]
        pass_filenames: false
      - id: no-find-name
        name: Use rg instead of find -name
        entry: 'find\s+\S+\s+-name'
        language: pygrep
        types: [shell]
        pass_filenames: false
```

## 🚀 GitHub Flow Workflow Summary

main (protected) ←── PR ←── feature/your-feature
↓ ↑
deploy development

### Daily Workflow:

1. git checkout main && git pull origin main
2. git checkout -b feature/new-feature
3. Make changes + tests
4. git push origin feature/new-feature
5. Create PR → Review → Merge to main

---

_This document is a living guide. Update it as the project evolves and new patterns emerge._
