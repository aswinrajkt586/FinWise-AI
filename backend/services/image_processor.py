
import os
from google import genai
from google.genai import types


def extract_image_text(image_bytes: bytes, mime_type: str) -> str:
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("GEMINI_API_KEY is not configured")

    client = genai.Client(api_key=api_key)

    response = client.models.generate_content(
        model=os.getenv("GEMINI_MODEL", "gemini-helium"),
        contents=[
            types.Part.from_bytes(
                data=image_bytes,
                mime_type=mime_type
            ),
            """
            Extract all readable text from this financial image.
            Preserve amounts, dates, merchant names and transaction details.
            Do not invent missing information.
            Return only the extracted information.
            """
        ]
    )

    return response.text or ""
