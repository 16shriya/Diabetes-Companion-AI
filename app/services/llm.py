import os
import requests
from dotenv import load_dotenv

load_dotenv()

AIPIPE_API_KEY = os.getenv("AIPIPE_API_KEY")
AIPIPE_ENDPOINT = os.getenv("AIPIPE_ENDPOINT")
DEFAULT_MODEL = "openai/gpt-4o-mini"


class LLMService:
    @staticmethod
    def generate_response(prompt, model=DEFAULT_MODEL):
        headers = {
            "Authorization": f"Bearer {AIPIPE_API_KEY}",
            "Content-Type": "application/json",
        }

        payload = {
            "model": model,
            "messages": [
                {
                    "role": "system",
                    "content": (
                        "You are Diabetes Companion AI, a helpful "
                        "health education assistant. "
                        "Do not provide medical diagnosis. "
                        "Provide educational and supportive explanations."
                    ),
                },
                {"role": "user", "content": prompt},
            ],
        }

        try:
            response = requests.post(
                AIPIPE_ENDPOINT, headers=headers, json=payload, timeout=60
            )
            response.raise_for_status()
            result = response.json()
            return result["choices"][0]["message"]["content"]

        except Exception as e:
            print(f"LLM Error: {e}")
            return "Sorry, I am unable to generate a response " "at the moment."
