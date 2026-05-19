from app.tools.finance_tools import get_available_categories


MONTHS = {
    "січ": 1,
    "лют": 2,
    "бер": 3,
    "квіт": 4,
    "трав": 5,
    "чер": 6,
    "лип": 7,
    "сер": 8,
    "вер": 9,
    "жов": 10,
    "лист": 11,
    "груд": 12,
}


def detect_category(question: str):

    question_lower = question.lower()
    print(question_lower)		
    keyword_map = {
        "кав": "coffee",
        "достав": "delivery",
        "підпис": "subscriptions",
        "транспорт": "transport",
        "рест": "restaurants",
        "магаз": "shopping",
    }

    for keyword, category in keyword_map.items():
        if keyword in question_lower:
            return category

    return None


def detect_month(question: str):

    question_lower = question.lower()

    for month_text, month_number in MONTHS.items():
        if month_text in question_lower:
            return month_number

    return 11