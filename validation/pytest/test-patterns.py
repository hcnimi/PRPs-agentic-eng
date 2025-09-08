"""
Standard pytest patterns for unit testing.

This demonstrates the recommended structure and patterns for unit tests
that can be referenced in PRPs for validation gates.
"""

import pytest
import asyncio
from unittest.mock import Mock, patch, AsyncMock
from typing import Dict, Any, List
from pathlib import Path
import tempfile
import json


class TestBasicPatterns:
    """Basic test patterns and structures."""
    
    def test_simple_function(self):
        """Test a simple pure function."""
        def add_numbers(a: int, b: int) -> int:
            return a + b
        
        # Test expected behavior
        assert add_numbers(2, 3) == 5
        assert add_numbers(-1, 1) == 0
        assert add_numbers(0, 0) == 0
    
    def test_with_fixture(self, sample_data):
        """Test using a fixture."""
        assert isinstance(sample_data, dict)
        assert "name" in sample_data
        assert sample_data["name"] == "test_user"
    
    def test_exception_handling(self):
        """Test that exceptions are raised correctly."""
        def divide(a: int, b: int) -> float:
            if b == 0:
                raise ValueError("Cannot divide by zero")
            return a / b
        
        # Test normal case
        assert divide(6, 2) == 3.0
        
        # Test exception case
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            divide(5, 0)
    
    @pytest.mark.parametrize("input_val,expected", [
        (0, "zero"),
        (1, "positive"),
        (-1, "negative"),
        (100, "positive"),
        (-50, "negative")
    ])
    def test_parametrized(self, input_val: int, expected: str):
        """Test using parametrization for multiple inputs."""
        def classify_number(n: int) -> str:
            if n == 0:
                return "zero"
            elif n > 0:
                return "positive"
            else:
                return "negative"
        
        assert classify_number(input_val) == expected


class TestMockingPatterns:
    """Patterns for mocking external dependencies."""
    
    def test_mock_external_api(self):
        """Test mocking external API calls."""
        def fetch_user_data(user_id: str) -> Dict[str, Any]:
            # This would normally make an HTTP request
            import requests
            response = requests.get(f"https://api.example.com/users/{user_id}")
            return response.json()
        
        # Mock the requests.get call
        with patch('requests.get') as mock_get:
            # Set up mock response
            mock_response = Mock()
            mock_response.json.return_value = {"id": "123", "name": "John Doe"}
            mock_get.return_value = mock_response
            
            # Test the function
            result = fetch_user_data("123")
            
            # Verify results
            assert result["id"] == "123"
            assert result["name"] == "John Doe"
            
            # Verify the mock was called correctly
            mock_get.assert_called_once_with("https://api.example.com/users/123")
    
    def test_mock_database_query(self):
        """Test mocking database operations."""
        class UserRepository:
            def get_user_by_id(self, user_id: str) -> Dict[str, Any]:
                # This would normally query a database
                pass
        
        class UserService:
            def __init__(self, repo: UserRepository):
                self.repo = repo
            
            def get_user_info(self, user_id: str) -> str:
                user = self.repo.get_user_by_id(user_id)
                return f"User: {user['name']} ({user['email']})"
        
        # Create mock repository
        mock_repo = Mock(spec=UserRepository)
        mock_repo.get_user_by_id.return_value = {
            "name": "Jane Doe",
            "email": "jane@example.com"
        }
        
        # Test the service
        service = UserService(mock_repo)
        result = service.get_user_info("456")
        
        assert result == "User: Jane Doe (jane@example.com)"
        mock_repo.get_user_by_id.assert_called_once_with("456")


class TestAsyncPatterns:
    """Patterns for testing async functions."""
    
    @pytest.mark.asyncio
    async def test_simple_async_function(self):
        """Test a simple async function."""
        async def async_multiply(a: int, b: int) -> int:
            await asyncio.sleep(0.01)  # Simulate async work
            return a * b
        
        result = await async_multiply(4, 5)
        assert result == 20
    
    @pytest.mark.asyncio
    async def test_async_with_mock(self):
        """Test async function with mocked dependencies."""
        async def fetch_and_process_data(data_id: str) -> Dict[str, Any]:
            # This would normally make async HTTP request
            import httpx
            async with httpx.AsyncClient() as client:
                response = await client.get(f"https://api.example.com/data/{data_id}")
                data = response.json()
                return {"processed": True, "original": data}
        
        # Mock httpx.AsyncClient
        with patch('httpx.AsyncClient') as mock_client_class:
            mock_client = AsyncMock()
            mock_client_class.return_value.__aenter__.return_value = mock_client
            
            mock_response = AsyncMock()
            mock_response.json.return_value = {"value": 42}
            mock_client.get.return_value = mock_response
            
            result = await fetch_and_process_data("test_id")
            
            assert result["processed"] is True
            assert result["original"]["value"] == 42
            mock_client.get.assert_called_once_with("https://api.example.com/data/test_id")


class TestFileSystemPatterns:
    """Patterns for testing file system operations."""
    
    def test_file_operations_with_tempdir(self):
        """Test file operations using temporary directory."""
        def save_config(config: Dict[str, Any], filepath: Path) -> None:
            with open(filepath, 'w') as f:
                json.dump(config, f, indent=2)
        
        def load_config(filepath: Path) -> Dict[str, Any]:
            with open(filepath, 'r') as f:
                return json.load(f)
        
        with tempfile.TemporaryDirectory() as temp_dir:
            config_path = Path(temp_dir) / "config.json"
            test_config = {"setting1": "value1", "setting2": 42}
            
            # Test saving
            save_config(test_config, config_path)
            assert config_path.exists()
            
            # Test loading
            loaded_config = load_config(config_path)
            assert loaded_config == test_config
    
    def test_file_error_handling(self):
        """Test file operation error handling."""
        def read_file_safe(filepath: Path) -> str:
            try:
                return filepath.read_text()
            except FileNotFoundError:
                return "File not found"
            except PermissionError:
                return "Permission denied"
        
        # Test with non-existent file
        non_existent = Path("/non/existent/file.txt")
        result = read_file_safe(non_existent)
        assert result == "File not found"


class TestClassPatterns:
    """Patterns for testing classes and objects."""
    
    def test_class_initialization(self):
        """Test class initialization and basic methods."""
        class Calculator:
            def __init__(self, initial_value: int = 0):
                self.value = initial_value
            
            def add(self, n: int) -> 'Calculator':
                self.value += n
                return self
            
            def multiply(self, n: int) -> 'Calculator':
                self.value *= n
                return self
            
            def result(self) -> int:
                return self.value
        
        calc = Calculator(5)
        result = calc.add(3).multiply(2).result()
        assert result == 16
    
    def test_class_with_dependencies(self):
        """Test class that depends on other services."""
        class EmailService:
            def send_email(self, to: str, subject: str, body: str) -> bool:
                # Would send actual email
                return True
        
        class UserNotificationService:
            def __init__(self, email_service: EmailService):
                self.email_service = email_service
            
            def notify_user(self, user_email: str, message: str) -> bool:
                return self.email_service.send_email(
                    user_email, 
                    "Notification", 
                    message
                )
        
        # Mock the email service
        mock_email_service = Mock(spec=EmailService)
        mock_email_service.send_email.return_value = True
        
        # Test the notification service
        notification_service = UserNotificationService(mock_email_service)
        result = notification_service.notify_user("test@example.com", "Hello!")
        
        assert result is True
        mock_email_service.send_email.assert_called_once_with(
            "test@example.com", 
            "Notification", 
            "Hello!"
        )


# Fixtures
@pytest.fixture
def sample_data() -> Dict[str, Any]:
    """Sample data fixture for tests."""
    return {
        "name": "test_user",
        "email": "test@example.com",
        "age": 30,
        "active": True
    }


@pytest.fixture
def sample_list() -> List[int]:
    """Sample list fixture."""
    return [1, 2, 3, 4, 5]


@pytest.fixture
async def async_sample_data() -> Dict[str, Any]:
    """Async fixture for async tests."""
    await asyncio.sleep(0.01)  # Simulate async setup
    return {"async_data": "value"}


@pytest.fixture
def temp_config_file():
    """Fixture that provides a temporary config file."""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
        config = {"test_setting": "test_value"}
        json.dump(config, f)
        temp_path = Path(f.name)
    
    yield temp_path
    
    # Cleanup
    if temp_path.exists():
        temp_path.unlink()


# Pytest configuration examples that would go in conftest.py
def pytest_configure(config):
    """Configure pytest with custom markers."""
    config.addinivalue_line(
        "markers", "slow: marks tests as slow (deselect with '-m \"not slow\"')"
    )
    config.addinivalue_line(
        "markers", "integration: marks tests as integration tests"
    )
    config.addinivalue_line(
        "markers", "unit: marks tests as unit tests"
    )