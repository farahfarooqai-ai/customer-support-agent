from app.agent.tools import TOOLS
from app.rag.retriever import get_retriever
from app.llm.response import generate_response
from app.security.security_prompt import SECURITY_RULES

from app.memory.conversation import (
    get_history_text,
    add_message,
    add_tool_result,
    add_ticket,
)


def run_agent(customer_message, customer_id):

    # 1. Get conversation history
    history = get_history_text(customer_id)

    tool_results = []

    # 2. Get customer information
    customer = TOOLS["get_customer"](customer_id)

    if customer:
        tool_results.append(customer)

        # Store customer tool result
        add_tool_result(customer_id, customer)

    # 3. Get customer's orders
    orders = TOOLS["get_customer_orders"](customer_id)

    if orders:
        tool_results.append(orders)

        # Store order tool result
        add_tool_result(customer_id, orders)

    # 4. Retrieve relevant knowledge
    retriever = get_retriever()

    documents = retriever.invoke(customer_message)

    rag_context = "\n".join(
        document.page_content
        for document in documents
    )

    # 5. Generate final response
    response = generate_response(
        customer_message=customer_message,
        rag_context=rag_context,
        tool_results="\n".join(
            str(result) for result in tool_results
        ),
        conversation_history=history
    )

    # 6. Store customer message
    add_message(
        customer_id,
        "customer",
        customer_message
    )

    # 7. Store assistant response
    add_message(
        customer_id,
        "assistant",
        response
    )

    return response

system_prompt = f"""
You are an AI customer support agent.

{SECURITY_RULES}
"""