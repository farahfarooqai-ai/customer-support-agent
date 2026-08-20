def can_access_customer(request_customer_id: str, resource_customer_id: str) -> bool:
    if not request_customer_id:
        return False

    if not resource_customer_id:
        return False

    return request_customer_id == resource_customer_id


def can_access_order(customer_id: str, order: dict) -> bool:
    if not order:
        return False

    order_customer_id = order.get("customer_id")

    return can_access_customer(
        customer_id,
        order_customer_id
    )