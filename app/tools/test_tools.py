from app.tools.customer_tools import get_customer
from app.tools.order_tools import get_order, get_customer_orders
from app.tools.product_tools import get_product, check_stock
from app.tools.support_tools import create_ticket, update_ticket


print(get_customer("C001"))

print(get_order("O1001"))

print(get_customer_orders("C001"))

print(get_product("P001"))

print(check_stock("P001"))

ticket = create_ticket(
    "C001",
    "Customer has not received the order."
)

print(ticket)

print(update_ticket(ticket["ticket_id"], "In Progress"))