from agent.client import ApiClient
from agent.nlp import TopicExtractor
from agent.planner import LLMPlanner
import logging

logger = logging.getLogger(__name__)

class Agent:
    def __init__(self, client: ApiClient) -> None:
        self.client = client
        self.extractor = TopicExtractor()
        self.planner = LLMPlanner()

    def run(self, user_input: str) -> None:
        logger.info("Received user input: %s", user_input)

        # Step 1: Extract topic
        topic = self.extractor.extract_topic(
            user_input,
            ["technology", "ai", "sports", "politics", "finance", "health", "science"]
        )
        logger.info("Topic selected by model: %s", topic)

        # Step 2: Fetch articles
        params = {
            "q": topic,
            "pageSize": 5,
            "language": "en"
        }
        data = self.client.get("/v2/everything", params)
        articles = data.get("articles", [])

        # Step 3: Print summaries
        for article in articles:
            print(f"\n📰 {article['title']}\n🔗 {article['url']}")

        # Step 4: LLM summarization
        summary = self.planner.summarize_articles(articles)
        print("\n📊 Summary of Findings:\n")
        print(summary)
