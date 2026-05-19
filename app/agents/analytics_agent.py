from openai import OpenAI
from dotenv import load_dotenv
import os

from app.tools.finance_tools import (
    get_monthly_spending_by_category,
    get_total_monthly_spending,
)

from app.agents.router import (
    detect_category,
    detect_month,
)

load_dotenv()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
)


def ask_finance_agent(user_question: str):

    category = detect_category(user_question)
    month = detect_month(user_question)

    if not category:

        tool_result = get_total_monthly_spending(
            year=2025,
            month=month,
        )

    else:

        tool_result = get_monthly_spending_by_category(
            category=category,
            year=2025,
            month=month,
    )

    prompt = f"""
    User question:
    {user_question}

    Financial data:
    {tool_result}

    Answer in friendly Ukrainian.
    Use exact numbers from the data.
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