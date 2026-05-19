from app.agents.fraud_agent import ask_fraud_agent

response = ask_fraud_agent(
    "Я не робив покупку на Booking.com"
)

print(response)