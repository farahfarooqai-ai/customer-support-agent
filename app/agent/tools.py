from app.tools.customer_tools import get_customer
from app.tools.order_tools import get_order, get_customer_orders
from app.tools.product_tools import get_product, check_stock
from app.tools.support_tools import create_ticket, update_ticket


TOOLS = {
    "get_customer": get_customer,
    "get_order": get_order,
    "get_customer_orders": get_customer_orders,
    "get_product": get_product,
    "check_stock": check_stock,
    "create_ticket": create_ticket,
    "update_ticket": update_ticket,
}