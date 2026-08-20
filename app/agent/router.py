from app.agent.decision import decide_action

from app.rag.retriever import get_retriever

from app.tools.customer_tools import get_customer
from app.tools.order_tools import get_order
from app.tools.product_tools import get_product
from app.tools.support_tools import create_ticket


def route_request(message, customer_id=None, order_id=None, product_id=None):

    action = decide_action(message)

    if action == "SEARCH_KNOWLEDGE":
        retriever = get_retriever()
        return retriever.invoke(message)

    if action == "GET_CUSTOMER":
        return get_customer(customer_id)

    if action == "GET_ORDER":
        return get_order(order_id)

    if action == "GET_PRODUCT":
        return get_product(product_id)

    if action == "CREATE_TICKET":
        return create_ticket(customer_id, message)

    if action == "HUMAN_APPROVAL":
        return {
            "status": "approval_required",
            "message": "Human approval is required."
        }

    return {
        "status": "answer",
        "message": message
    }