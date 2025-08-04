"""API key authentication service."""

import os
from agent.exceptions import AuthenticationError

class ApiKeyService:
    """Handles API key retrieval."""

    def __init__(self, api_key_env: str = "NEWSAPI_KEY") -> None:
        self.api_key = os.getenv(api_key_env)
        if not self.api_key:
            raise AuthenticationError("API key not found in environment variables.")

    def get_token(self) -> str:
        """Returns the API key."""
        return self.api_key
