from app.agents.main_agent import route_question

questions = [
    "Скільки я витратив на доставку в листопаді?",
    "Де я можу зекономити 200 доларів?",
    "Я не робив покупку на Booking.com",
]

for q in questions:
    print("=" * 50)
    print("QUESTION:", q)
    print()

    response = route_question(q)

    print(response)
    print()