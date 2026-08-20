from app.agent.decision import decide_action

questions = [
    "What is your return policy?",
    "Where is order 1001?",
    "How much does the Laptop Pro 15 cost?",
    "I want a refund.",
    "I need help with my account."
]

for question in questions:
    decision = decide_action(question)

    print(f"\nQuestion: {question}")
    print(f"Decision: {decision}")