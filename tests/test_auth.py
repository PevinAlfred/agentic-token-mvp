import pytest
from agent.auth import ApiKeyService
from agent.exceptions import AuthenticationError

def test_valid_api_key(dummy_api_key):
    assert dummy_api_key.get_token() == "test-key"

def test_missing_api_key(monkeypatch):
    monkeypatch.delenv("NEWSAPI_KEY", raising=False)
    with pytest.raises(AuthenticationError):
        ApiKeyService()
