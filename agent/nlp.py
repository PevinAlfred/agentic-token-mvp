"""Natural language understanding for topic extraction."""

from transformers import pipeline

class TopicExtractor:
    """Uses zero-shot classification to extract topic from user query."""

    def __init__(self) -> None:
        self.classifier = pipeline("zero-shot-classification")

    def extract_topic(self, user_input: str, candidate_topics: list[str]) -> str:
        result = self.classifier(user_input, candidate_topics)
        return result["labels"][0]  # top-ranked topic
