from openai import OpenAI
from dotenv import load_dotenv
import os

from app.tools.finance_tools import get_suspicious_transactions

load_dotenv()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
)


def ask_fraud_agent(user_question: str):

    suspicious = get_suspicious_transactions()

    prompt = f"""
    You are a fraud detection support assistant.

    User message:
    {user_question}

    Suspicious transactions:
    {suspicious}

    Requirements:
    - answer in Ukrainian
    - be empathetic
    - NEVER say fraud is confirmed
    - recommend contacting support
    - recommend blocking the card
    - mention suspicious transactions if relevant
    - do not hallucinate
    """

    response = client.chat.completions.create(
        model="openai/gpt-4o-mini",
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
    )

    return response.choices[0].message.content