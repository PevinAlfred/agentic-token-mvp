"""LLM summarizer using mistral-small via Mistral's official API."""

import os
import httpx
from dotenv import load_dotenv
from typing import List

load_dotenv()

class LLMPlanner:
    """Summarizes article content using Mistral's hosted API."""

    def __init__(self) -> None:
        self.api_key = os.getenv("MISTRAL_API_KEY")
        self.base_url = "https://api.mistral.ai/v1/chat/completions"
        if not self.api_key:
            raise RuntimeError("Missing MISTRAL_API_KEY in environment.")

    def summarize_articles(self, articles: List[dict]) -> str:
        if not articles:
            return "No articles were found."

        content = "\n\n".join(
            f"{i+1}. {a['title']}\n{a.get('description', '')}"
            for i, a in enumerate(articles)
        )

        messages = [
            {"role": "system", "content": "You are an expert summarizer of tech news."},
            {"role": "user", "content": f"Summarize the following news articles:\n\n{content}"}
        ]

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

        payload = {
            "model": "mistral-small",
            "messages": messages,
            "temperature": 0.7,
            "max_tokens": 300
        }

        try:
            with httpx.Client(timeout=15.0) as client:
                response = client.post(self.base_url, headers=headers, json=payload)
                response.raise_for_status()
                data = response.json()
                return data["choices"][0]["message"]["content"].strip()
        except httpx.HTTPError as e:
            return f"❌ Failed to summarize using Mistral: {str(e)}"
