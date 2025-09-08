"""
API Integration Pattern

This demonstrates the standard pattern for adding API integrations to existing projects:
- Structured HTTP client
- Error handling and retries
- Response parsing and validation
- Configuration management
"""

import asyncio
import json
import time
from typing import Dict, Any, Optional, Union, List
from dataclasses import dataclass
from enum import Enum
import httpx
from pydantic import BaseModel, Field, ValidationError


class HTTPMethod(Enum):
    """Supported HTTP methods."""
    GET = "GET"
    POST = "POST"
    PUT = "PUT"
    DELETE = "DELETE"
    PATCH = "PATCH"


@dataclass
class APIConfig:
    """Configuration for API client."""
    base_url: str
    api_key: Optional[str] = None
    timeout: int = 30
    max_retries: int = 3
    retry_delay: float = 1.0


class APIResponse(BaseModel):
    """Structured API response."""
    success: bool
    status_code: int
    data: Any = None
    error: Optional[str] = None
    metadata: Dict[str, Any] = Field(default_factory=dict)


class APIError(Exception):
    """Custom exception for API errors."""
    
    def __init__(self, message: str, status_code: Optional[int] = None, response_data: Any = None):
        super().__init__(message)
        self.status_code = status_code
        self.response_data = response_data


class HTTPClient:
    """HTTP client with standard patterns for API integration."""
    
    def __init__(self, config: APIConfig):
        self.config = config
        self.session = httpx.AsyncClient(
            base_url=config.base_url,
            timeout=config.timeout,
            headers=self._get_default_headers()
        )
    
    def _get_default_headers(self) -> Dict[str, str]:
        """Get default headers for all requests."""
        headers = {
            "Content-Type": "application/json",
            "User-Agent": "API-Client/1.0"
        }
        
        if self.config.api_key:
            headers["Authorization"] = f"Bearer {self.config.api_key}"
        
        return headers
    
    async def _make_request_with_retry(
        self,
        method: HTTPMethod,
        endpoint: str,
        **kwargs
    ) -> httpx.Response:
        """Make HTTP request with retry logic."""
        last_exception = None
        
        for attempt in range(self.config.max_retries + 1):
            try:
                response = await self.session.request(
                    method.value,
                    endpoint,
                    **kwargs
                )
                
                # Don't retry on client errors (4xx), only server errors (5xx)
                if response.status_code < 500:
                    return response
                
                if attempt < self.config.max_retries:
                    await asyncio.sleep(self.config.retry_delay * (2 ** attempt))
                    continue
                
                return response
                
            except (httpx.TimeoutException, httpx.ConnectError) as e:
                last_exception = e
                if attempt < self.config.max_retries:
                    await asyncio.sleep(self.config.retry_delay * (2 ** attempt))
                    continue
        
        # If we get here, all retries failed
        raise APIError(f"Request failed after {self.config.max_retries} retries: {last_exception}")
    
    async def request(
        self,
        method: HTTPMethod,
        endpoint: str,
        params: Optional[Dict[str, Any]] = None,
        json_data: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, str]] = None
    ) -> APIResponse:
        """Make API request with standardized response handling."""
        try:
            # Prepare request parameters
            request_kwargs = {}
            if params:
                request_kwargs["params"] = params
            if json_data:
                request_kwargs["json"] = json_data
            if headers:
                request_kwargs["headers"] = {**self._get_default_headers(), **headers}
            
            # Make request with retry
            response = await self._make_request_with_retry(method, endpoint, **request_kwargs)
            
            # Parse response
            response_data = None
            try:
                if response.content:
                    response_data = response.json()
            except json.JSONDecodeError:
                response_data = response.text
            
            # Handle different status codes
            if response.is_success:
                return APIResponse(
                    success=True,
                    status_code=response.status_code,
                    data=response_data,
                    metadata={
                        "endpoint": endpoint,
                        "method": method.value,
                        "response_time": response.elapsed.total_seconds()
                    }
                )
            else:
                error_message = self._extract_error_message(response_data, response.status_code)
                return APIResponse(
                    success=False,
                    status_code=response.status_code,
                    error=error_message,
                    data=response_data,
                    metadata={"endpoint": endpoint, "method": method.value}
                )
        
        except Exception as e:
            return APIResponse(
                success=False,
                status_code=0,
                error=str(e),
                metadata={"endpoint": endpoint, "method": method.value}
            )
    
    def _extract_error_message(self, response_data: Any, status_code: int) -> str:
        """Extract error message from response data."""
        if isinstance(response_data, dict):
            # Common error message fields
            for field in ["error", "message", "detail", "error_description"]:
                if field in response_data:
                    return str(response_data[field])
        
        return f"HTTP {status_code}: {response_data if response_data else 'Unknown error'}"
    
    async def get(self, endpoint: str, params: Optional[Dict[str, Any]] = None) -> APIResponse:
        """GET request convenience method."""
        return await self.request(HTTPMethod.GET, endpoint, params=params)
    
    async def post(self, endpoint: str, json_data: Optional[Dict[str, Any]] = None) -> APIResponse:
        """POST request convenience method."""
        return await self.request(HTTPMethod.POST, endpoint, json_data=json_data)
    
    async def put(self, endpoint: str, json_data: Optional[Dict[str, Any]] = None) -> APIResponse:
        """PUT request convenience method."""
        return await self.request(HTTPMethod.PUT, endpoint, json_data=json_data)
    
    async def delete(self, endpoint: str) -> APIResponse:
        """DELETE request convenience method."""
        return await self.request(HTTPMethod.DELETE, endpoint)
    
    async def close(self) -> None:
        """Close the HTTP client session."""
        await self.session.aclose()


class APIService:
    """High-level API service with domain-specific methods."""
    
    def __init__(self, config: APIConfig):
        self.client = HTTPClient(config)
    
    async def get_user(self, user_id: str) -> APIResponse:
        """Get user by ID - example domain method."""
        return await self.client.get(f"/users/{user_id}")
    
    async def create_user(self, user_data: Dict[str, Any]) -> APIResponse:
        """Create new user - example domain method."""
        # Validate input data (example)
        required_fields = ["name", "email"]
        for field in required_fields:
            if field not in user_data:
                return APIResponse(
                    success=False,
                    status_code=400,
                    error=f"Missing required field: {field}"
                )
        
        return await self.client.post("/users", json_data=user_data)
    
    async def search_users(self, query: str, limit: int = 10) -> APIResponse:
        """Search users - example domain method with parameters."""
        params = {"q": query, "limit": limit}
        return await self.client.get("/users/search", params=params)
    
    async def bulk_operation(self, operations: List[Dict[str, Any]]) -> List[APIResponse]:
        """Example of bulk operations with concurrency control."""
        semaphore = asyncio.Semaphore(5)  # Limit concurrent requests
        
        async def execute_operation(operation: Dict[str, Any]) -> APIResponse:
            async with semaphore:
                method = HTTPMethod(operation.get("method", "GET"))
                endpoint = operation["endpoint"]
                data = operation.get("data")
                
                return await self.client.request(method, endpoint, json_data=data)
        
        # Execute all operations concurrently (with semaphore limit)
        tasks = [execute_operation(op) for op in operations]
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        # Convert exceptions to error responses
        processed_results = []
        for result in results:
            if isinstance(result, Exception):
                processed_results.append(APIResponse(
                    success=False,
                    status_code=0,
                    error=str(result)
                ))
            else:
                processed_results.append(result)
        
        return processed_results
    
    async def close(self) -> None:
        """Close the API service."""
        await self.client.close()


# Usage example
async def main():
    """Example of how to use the API integration pattern."""
    
    # Configure API client
    config = APIConfig(
        base_url="https://api.example.com/v1",
        api_key="your-api-key-here",
        timeout=30,
        max_retries=3
    )
    
    # Create service
    api_service = APIService(config)
    
    try:
        # Example API calls
        user_response = await api_service.get_user("123")
        if user_response.success:
            print(f"User data: {user_response.data}")
        else:
            print(f"Error getting user: {user_response.error}")
        
        # Create new user
        new_user_data = {
            "name": "John Doe",
            "email": "john@example.com"
        }
        create_response = await api_service.create_user(new_user_data)
        if create_response.success:
            print(f"User created: {create_response.data}")
        
        # Search users
        search_response = await api_service.search_users("john", limit=5)
        if search_response.success:
            print(f"Search results: {search_response.data}")
        
    finally:
        # Always clean up resources
        await api_service.close()


if __name__ == "__main__":
    asyncio.run(main())