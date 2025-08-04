from agent.agent import Agent
from agent.client import ApiClient

class DummyClient(ApiClient):
    def get(self, endpoint, params=None):
        return {"articles": [{"title": "Title 1", "url": "http://example.com"}]}

def test_agent_run_prints_articles(capsys):
    agent = Agent(DummyClient("", None))
    agent.run(topic="test", count=1)

    captured = capsys.readouterr()
    assert "Title 1" in captured.out
