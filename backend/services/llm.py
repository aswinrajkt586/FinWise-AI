# Gemini integration belongs in this service.
# A placeholder response keeps the API runnable before adding an API key.
# Never commit the Gemini API key; load it from an environment variable.

import os

def generate_answer(question: str) -> str:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        return f"Gemini is not configured yet. Received: {question}"

    # TODO: initialise the Google GenAI client and request a model response.
    # We will implement and test this when the backend foundation is working.
    return "Gemini integration is the next implementation step."
