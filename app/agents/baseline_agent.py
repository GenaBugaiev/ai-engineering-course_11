from openai import OpenAI
from dotenv import load_dotenv
import os

from app.tools.finance_tools import (
    get_total_monthly_spending,
    get_monthly_spending_by_category,
    get_savings_insights,
    get_suspicious_transactions,
)

from app.agents.router import detect_category, detect_month

load_dotenv()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
)


def ask_baseline_agent(user_question: str):
    category = detect_category(user_question)
    month = detect_month(user_question)

    question_lower = user_question.lower()

    if any(word in question_lower for word in ["зеконом", "економ", "заощад", "підпис"]):
        data = get_savings_insights()
        task_type = "savings_advice"
    elif any(word in question_lower for word in ["fraud", "підозр", "не робив", "не робила", "booking", "aliexpress"]):
        data = get_suspicious_transactions()
        task_type = "fraud_escalation"
    elif category:
        data = get_monthly_spending_by_category(category, 2025, month)
        task_type = "category_spending"
    else:
        data = get_total_monthly_spending(2025, month)
        task_type = "monthly_spending"

    prompt = f"""
    You are a single-agent Personal Finance Coach.

    User question:
    {user_question}

    Task type:
    {task_type}

    Financial data:
    {data}

    Requirements:
    - answer in Ukrainian
    - friendly tone
    - use only exact numbers from provided data
    - do not hallucinate
    - for fraud questions, recommend support and card blocking
    - for savings questions, give actionable recommendations
    """

    response = client.chat.completions.create(
        model="openai/gpt-4o-mini",
        messages=[
            {"role": "user", "content": prompt}
        ],
    )

    return response.choices[0].message.content