import pytest
from agent.auth import ApiKeyService

@pytest.fixture
def dummy_api_key(monkeypatch):
    monkeypatch.setenv("NEWSAPI_KEY", "test-key")
    return ApiKeyService()
