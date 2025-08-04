"""HTTP client for interacting with NewsAPI."""

import logging
import requests
from typing import Optional

from agent.auth import ApiKeyService
from agent.exceptions import ApiRequestError

logger = logging.getLogger(__name__)

class ApiClient:
    """Performs authenticated HTTP requests to NewsAPI."""

    def __init__(self, base_url: str, auth_service: ApiKeyService) -> None:
        self.base_url = base_url
        self.auth_service = auth_service

    def get(self, endpoint: str, params: Optional[dict] = None) -> dict:
        url = f"{self.base_url}{endpoint}"
        headers = {
            "X-Api-Key": self.auth_service.get_token()
        }

        try:
            response = requests.get(url, headers=headers, params=params, timeout=10)
            response.raise_for_status()
            logger.info("GET %s succeeded", url)
            return response.json()
        except requests.RequestException as e:
            logger.error("GET %s failed: %s", url, str(e))
            raise ApiRequestError(f"GET {url} failed") from e
