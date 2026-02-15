import logging

logger = logging.getLogger(__name__)

class MockLLM:
    def __init__(self, endpoint="http://localhost:11434", model="llama3"):
        self.endpoint = endpoint
        self.model = model
        logger.info(f"Initialized MockLLM with endpoint={endpoint}, model={model}")

    def generate(self, prompt, context=""):
        """
        Simulates an LLM generation.
        """
        logger.info(f"MockLLM generating response for prompt length: {len(prompt)}")
        return f"[MOCK RESPONSE] Analysis of the provided text suggests that this document contains significant information relevant to the case. Key entities extracted: John Doe, Company X. (Source: MockLLM)"

    def extract_entities(self, text):
        """
        Simulates entity extraction.
        """
        return {
            "PERSON": ["John Doe", "Jane Smith"],
            "ORG": ["Acme Corp", "Globex"],
            "DATE": ["2023-01-01", "2023-12-31"]
        }
