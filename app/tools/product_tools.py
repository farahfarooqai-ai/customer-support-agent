PRODUCTS = {
    "P001": {
        "id": "P001",
        "name": "Laptop Pro 15",
        "price": 999,
        "stock": 5
    },
    "P002": {
        "id": "P002",
        "name": "Wireless Headphones X1",
        "price": 149,
        "stock": 20
    }
}


def get_product(product_id):
    return PRODUCTS.get(product_id)


def check_stock(product_id):
    product = PRODUCTS.get(product_id)

    if not product:
        return None

    return {
        "product_id": product_id,
        "product": product["name"],
        "stock": product["stock"],
        "available": product["stock"] > 0
    }