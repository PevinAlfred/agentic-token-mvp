import pytest
from unittest.mock import patch
from agent.client import ApiClient
from agent.exceptions import ApiRequestError
from agent.auth import ApiKeyService

class DummyAuth(ApiKeyService):
    def get_token(self): return "mock-key"

@patch("agent.client.requests.get")
def test_get_success(mock_get):
    mock_get.return_value.json.return_value = {"articles": [{"title": "test", "url": "http://x.com"}]}
    mock_get.return_value.raise_for_status.return_value = None

    client = ApiClient("https://newsapi.org", DummyAuth())
    data = client.get("/v2/everything", {"q": "python"})
    assert "articles" in data

@patch("agent.client.requests.get", side_effect=Exception("fail"))
def test_get_failure(mock_get):
    client = ApiClient("https://newsapi.org", DummyAuth())
    with pytest.raises(ApiRequestError):
        client.get("/v2/everything", {"q": "python"})
