CUSTOMERS = {
    "C001": {
        "id": "C001",
        "name": "Ali Khan",
        "email": "ali@example.com"
    },
    "C002": {
        "id": "C002",
        "name": "Ahmed Raza",
        "email": "ahmed@example.com"
    }
}


def get_customer(customer_id):
    return CUSTOMERS.get(customer_id)