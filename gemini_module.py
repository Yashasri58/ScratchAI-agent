import google.genai as genai
from google.genai.errors import ServerError
import os
import time
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

AVAILABLE_MODELS = ["gemini-2.5-flash", "gemini-2.5-pro", "gemini-1.5"]


def generate_text_basic(prompt, max_retries: int = 3, backoff_seconds: float = 1.0):
    """Generate text with a model fallback when the default model is unavailable."""
    for attempt in range(max_retries):
        model = AVAILABLE_MODELS[min(attempt, len(AVAILABLE_MODELS) - 1)]
        try:
            response = client.models.generate_content(
                model=model,
                contents=prompt
            )
            return response.text
        except ServerError as error:
            if attempt == max_retries - 1:
                raise
            wait = backoff_seconds * (2 ** attempt)
            print(f"Model {model} unavailable ({error}). retrying in {wait:.1f}s...")
            time.sleep(wait)

    raise RuntimeError("Failed to generate text after retries.")