from app.llm.response import generate_response

answer = generate_response(
    customer_message="What is your refund policy?",
    rag_context="""
    Refunds are allowed within 30 days.
    Customers must provide their order number.
    """,
    tool_results="",
    conversation_history=""
)

print(answer)