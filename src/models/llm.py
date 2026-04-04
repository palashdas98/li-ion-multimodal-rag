import re

class MockLLM:
    """A mock LLM fallback that extracts answers from provided context."""

    def invoke(self, prompt: str):
        """Extract the question and context and return a context-based answer."""
        question = ""
        context = ""

        if "Context:" in prompt and "Question:" in prompt:
            _, after_context = prompt.split("Context:", 1)
            context, _, question = after_context.partition("Question:")
            context = context.strip()
            question = question.strip()

        answer = self._answer_from_context(question, context)

        class MockResponse:
            def __init__(self, content: str):
                self.content = content

        return MockResponse(answer)

    def _answer_from_context(self, question: str, context: str) -> str:
        if not context:
            return "No context was provided to answer this question. Please ingest a PDF first."

        if not question:
            return context

        question_terms = [t for t in re.findall(r"\w+", question.lower()) if len(t) > 2]
        if not question_terms:
            return context

        sentences = [s.strip() for s in re.split(r"(?<=[.?!])\s+", context) if s.strip()]
        scored = []
        for sentence in sentences:
            lower = sentence.lower()
            score = sum(1 for term in question_terms if term in lower)
            if score > 0:
                scored.append((score, sentence))

        if scored:
            scored.sort(key=lambda item: (-item[0], len(item[1])))
            best = [item[1] for item in scored[:2]]
            return " ".join(best)

        paragraphs = [p.strip() for p in re.split(r"\n{2,}", context) if p.strip()]
        for para in paragraphs:
            lower = para.lower()
            if any(term in lower for term in question_terms):
                return para

        return sentences[0] if sentences else context


def get_llm():
    return MockLLM()