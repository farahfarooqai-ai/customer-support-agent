ORDERS = {
    "O1001": {
        "order_id": "O1001",
        "customer_id": "C001",
        "status": "Shipped",
        "total": 999
    },
    "O1002": {
        "order_id": "O1002",
        "customer_id": "C002",
        "status": "Processing",
        "total": 149
    }
}


def get_order(order_id):
    return ORDERS.get(order_id)


def get_customer_orders(customer_id):
    return [
        order
        for order in ORDERS.values()
        if order["customer_id"] == customer_id
    ]

