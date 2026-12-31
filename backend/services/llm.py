
# Gemini integration belongs in this service.
# The API key is loaded from an environment variable.

import os
from google import genai


def generate_answer(question: str) -> str:

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        return f"Gemini is not configured yet. Received: {question}"

    client = genai.Client(api_key=api_key)

    response = client.models.generate_content(
        model="gemini-helium",
        contents=question
    )

    if not response or not response.text:
        return "Gemini did not return a valid response."

    return response.text
