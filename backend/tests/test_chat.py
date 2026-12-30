# Smoke test for the LLM placeholder.
# This verifies the service returns a string even without an API key.

from services.llm import generate_answer

def test_generate_answer_returns_text():
    result = generate_answer("What is a budget?")
    assert isinstance(result, str)
    assert result
