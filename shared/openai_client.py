import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

MODEL = os.getenv("OPENAI_MODEL", "gpt-5.2")


def get_client() -> OpenAI:
    return OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def call_openai(user_prompt: str) -> str:
    client = get_client()

    response = client.responses.create(
        model=MODEL,
        input=user_prompt,
    )

    return response.output_text.strip()