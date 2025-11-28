"""
HTTP client wrapper with retry, timeout, and trace_id support
HTTP 客户端封装：支持重试、超时、trace_id 透传
"""
from typing import Optional, Any, Dict
import httpx
from tenacity import retry, stop_after_attempt, wait_exponential

from app.core.logging import get_logger, get_request_id
from app.core.config import settings
from app.core.exceptions import ExternalServiceException

logger = get_logger(__name__)


class HTTPClient:
    """
    HTTP client with built-in retry and timeout

    Features:
    - Automatic retry on failure (exponential backoff)
    - Timeout control
    - Request ID propagation
    - Error handling and logging

    Usage:
        client = HTTPClient()

        # GET request
        response = await client.get("https://api.example.com/users")

        # POST request with JSON body
        response = await client.post(
            "https://api.example.com/users",
            json={"name": "Zhang San"}
        )

        # Custom headers
        response = await client.get(
            "https://api.example.com/data",
            headers={"Authorization": "Bearer token"}
        )
    """

    def __init__(
        self,
        timeout: float = 30.0,
        max_retries: int = 3,
        base_url: Optional[str] = None,
    ):
        """
        Initialize HTTP client

        Args:
            timeout: Request timeout in seconds (default: 30)
            max_retries: Maximum number of retries (default: 3)
            base_url: Base URL for all requests (optional)
        """
        self.timeout = timeout
        self.max_retries = max_retries
        self.base_url = base_url

    def _get_headers(self, custom_headers: Optional[Dict[str, str]] = None) -> Dict[str, str]:
        """
        Get request headers with trace ID

        Args:
            custom_headers: Custom headers to merge

        Returns:
            Complete headers dict
        """
        headers = {
            "X-Request-ID": get_request_id(),
            "User-Agent": f"{settings.app_name}/{settings.app_version}",
        }

        if custom_headers:
            headers.update(custom_headers)

        return headers

    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=1, max=10),
        reraise=True,
    )
    async def get(
        self,
        url: str,
        params: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, str]] = None,
        timeout: Optional[float] = None,
    ) -> httpx.Response:
        """
        Send GET request

        Args:
            url: Request URL
            params: Query parameters
            headers: Custom headers
            timeout: Request timeout (override default)

        Returns:
            Response object

        Raises:
            ExternalServiceException: On request failure
        """
        headers = self._get_headers(headers)
        timeout = timeout or self.timeout

        try:
            async with httpx.AsyncClient(base_url=self.base_url, timeout=timeout) as client:
                logger.info(f"GET {url}")
                response = await client.get(url, params=params, headers=headers)
                response.raise_for_status()
                return response

        except httpx.HTTPStatusError as e:
            logger.error(f"HTTP error: {e.response.status_code} - {url}")
            raise ExternalServiceException(
                f"HTTP {e.response.status_code}: {url}",
                data={"status_code": e.response.status_code, "url": url},
            )
        except Exception as e:
            logger.error(f"Request failed: {url} - {str(e)}")
            raise ExternalServiceException(f"Request failed: {str(e)}")

    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=1, max=10),
        reraise=True,
    )
    async def post(
        self,
        url: str,
        json: Optional[Dict[str, Any]] = None,
        data: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, str]] = None,
        timeout: Optional[float] = None,
    ) -> httpx.Response:
        """
        Send POST request

        Args:
            url: Request URL
            json: JSON body
            data: Form data
            headers: Custom headers
            timeout: Request timeout (override default)

        Returns:
            Response object

        Raises:
            ExternalServiceException: On request failure
        """
        headers = self._get_headers(headers)
        timeout = timeout or self.timeout

        try:
            async with httpx.AsyncClient(base_url=self.base_url, timeout=timeout) as client:
                logger.info(f"POST {url}")
                response = await client.post(url, json=json, data=data, headers=headers)
                response.raise_for_status()
                return response

        except httpx.HTTPStatusError as e:
            logger.error(f"HTTP error: {e.response.status_code} - {url}")
            raise ExternalServiceException(
                f"HTTP {e.response.status_code}: {url}",
                data={"status_code": e.response.status_code, "url": url},
            )
        except Exception as e:
            logger.error(f"Request failed: {url} - {str(e)}")
            raise ExternalServiceException(f"Request failed: {str(e)}")

    async def put(
        self,
        url: str,
        json: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, str]] = None,
        timeout: Optional[float] = None,
    ) -> httpx.Response:
        """Send PUT request"""
        headers = self._get_headers(headers)
        timeout = timeout or self.timeout

        try:
            async with httpx.AsyncClient(base_url=self.base_url, timeout=timeout) as client:
                logger.info(f"PUT {url}")
                response = await client.put(url, json=json, headers=headers)
                response.raise_for_status()
                return response

        except Exception as e:
            logger.error(f"PUT request failed: {url} - {str(e)}")
            raise ExternalServiceException(f"Request failed: {str(e)}")

    async def delete(
        self,
        url: str,
        headers: Optional[Dict[str, str]] = None,
        timeout: Optional[float] = None,
    ) -> httpx.Response:
        """Send DELETE request"""
        headers = self._get_headers(headers)
        timeout = timeout or self.timeout

        try:
            async with httpx.AsyncClient(base_url=self.base_url, timeout=timeout) as client:
                logger.info(f"DELETE {url}")
                response = await client.delete(url, headers=headers)
                response.raise_for_status()
                return response

        except Exception as e:
            logger.error(f"DELETE request failed: {url} - {str(e)}")
            raise ExternalServiceException(f"Request failed: {str(e)}")


# Global HTTP client instance
http_client = HTTPClient()
