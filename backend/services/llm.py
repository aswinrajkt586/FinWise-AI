
import os
import time

from google import genai
from google.genai import errors


def generate_answer(
    question: str,
    context: list[dict] | None = None
) -> str:

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("GEMINI_API_KEY is not configured.")

    client = genai.Client(api_key=api_key)

    # Prepare document context
    if context:
        document_context = "\n\n".join(
            [
                f"Source: {item['filename']}\n{item['text']}"
                for item in context
            ]
        )

        prompt = f"""
You are FinWise, a personal finance assistant.

Answer the user's question using the uploaded financial documents below.

Instructions:
- Summarize the information clearly.
- Include relevant amounts, dates and vendor names.
- Do not invent financial information.
- If information is missing, say so.
- Mention the source filenames where relevant.
- If the documents do not contain the answer, explain that.

Uploaded documents:
{document_context}

User question:
{question}
"""

    else:
        prompt = question

    # Retry temporary Gemini availability errors
    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model=os.getenv("GEMINI_MODEL", "gemini-helium"),
                contents=prompt
            )

            if not response or not response.text:
                return "Gemini did not return a valid response."

            return response.text

        except errors.ServerError as error:
            if error.code != 503 or attempt == 2:
                raise

            time.sleep(2 ** attempt)

    raise RuntimeError("Gemini could not generate a response.")
