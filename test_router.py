from app.agents.router import detect_category, detect_month

question = "Скільки я витратив на каву в листопаді?"

print(detect_category(question))
print(detect_month(question))