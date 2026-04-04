class MockLLM:
    """A mock LLM that returns predefined responses for testing."""

    def invoke(self, prompt: str):
        """Simple invoke method that returns a mock response."""
        class MockResponse:
            def __init__(self, content: str):
                self.content = content

        return MockResponse("Based on the Li-ion battery documentation, this topic covers battery chemistry, common chemistries like LiFePO4 (LFP), NMC, NCA, and lithium cobalt oxide, energy density measurements in Wh/kg, and C-rate specifications for safe discharge rates.")

def get_llm():
    return MockLLM()