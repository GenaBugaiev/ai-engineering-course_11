from app.agents.analytics_agent import ask_finance_agent
from app.agents.savings_agent import ask_savings_agent
from app.agents.fraud_agent import ask_fraud_agent


def route_question(user_question: str):

    question_lower = user_question.lower()

    fraud_keywords = [
        "fraud",
        "підозр",
        "не робив",
        "не робила",
        "шахрай",
        "booking",
        "aliexpress",
    ]

    savings_keywords = [
        "зеконом",
        "економ",
        "заощад",
        "підпис",
        "save",
    ]

    for keyword in fraud_keywords:
        if keyword in question_lower:
            return ask_fraud_agent(user_question)

    for keyword in savings_keywords:
        if keyword in question_lower:
            return ask_savings_agent(user_question)

    return ask_finance_agent(user_question)