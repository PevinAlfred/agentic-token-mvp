"""Entry point for the Agentic AI system."""

import logging
import os

from agent.auth import ApiKeyService
from agent.client import ApiClient
from agent.agent import Agent

def main() -> None:
    from dotenv import load_dotenv
    load_dotenv()
    import logging
    
    logging.basicConfig(level=logging.INFO)
    auth = ApiKeyService()
    client = ApiClient("https://newsapi.org", auth)
    agent = Agent(client)

    # Human-like input
    user_input = "Find the latest breakthroughs in AI and robotics"
    agent.run(user_input=user_input)

if __name__ == "__main__":
    main()
