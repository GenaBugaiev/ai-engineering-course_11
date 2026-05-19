from app.agents.baseline_agent import ask_baseline_agent

questions = [
    "Скільки я витратив на доставку в січні 2025 року?",
    "Де я можу зекономити 200 доларів?",
    "Я не робив покупку на Booking.com",
]

for q in questions:
    print("=" * 50)
    print(q)
    print()
    print(ask_baseline_agent(q))
    print()