from openai import OpenAI
from dotenv import load_dotenv
import os

from app.tools.finance_tools import get_savings_insights

load_dotenv()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
)


def ask_savings_agent(user_question: str):

    insights = get_savings_insights()

    prompt = f"""
    You are a personal finance savings advisor.

    User question:
    {user_question}

    Financial insights:
    {insights}

    Requirements:
    - answer in friendly Ukrainian
    - use exact numbers from data
    - give actionable recommendations
    - avoid generic advice
    - explain where savings come from
    - period is exactly 3 months: 2025-09-01 to 2025-11-30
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