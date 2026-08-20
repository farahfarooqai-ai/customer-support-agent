from app.database.database import Base, SessionLocal, engine
from app.database.models import (
    Customer,
    Product,
    Order,
    OrderItem,
)


def seed_database():
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()

    try:
        # Customers
        customer1 = Customer(
            name="John Smith",
            email="john@example.com"
        )

        customer2 = Customer(
            name="Sarah Wilson",
            email="sarah@example.com"
        )

        db.add_all([customer1, customer2])
        db.flush()

        # Products
        product1 = Product(
            name="Wireless Headphones",
            description="Bluetooth wireless headphones with noise cancellation.",
            price=79.99,
            stock=25
        )

        product2 = Product(
            name="Mechanical Keyboard",
            description="RGB mechanical keyboard with blue switches.",
            price=59.99,
            stock=15
        )

        product3 = Product(
            name="Wireless Mouse",
            description="Ergonomic wireless mouse.",
            price=29.99,
            stock=40
        )

        db.add_all([product1, product2, product3])
        db.flush()

        # Orders
        order1 = Order(
            customer_id=customer1.id,
            status="shipped",
            total_amount=79.99
        )

        order2 = Order(
            customer_id=customer1.id,
            status="delivered",
            total_amount=89.98
        )

        order3 = Order(
            customer_id=customer2.id,
            status="processing",
            total_amount=59.99
        )

        db.add_all([order1, order2, order3])
        db.flush()

        # Order items
        item1 = OrderItem(
            order_id=order1.id,
            product_id=product1.id,
            quantity=1
        )

        item2 = OrderItem(
            order_id=order2.id,
            product_id=product2.id,
            quantity=1
        )

        item3 = OrderItem(
            order_id=order2.id,
            product_id=product3.id,
            quantity=1
        )

        item4 = OrderItem(
            order_id=order3.id,
            product_id=product2.id,
            quantity=1
        )

        db.add_all([item1, item2, item3, item4])

        db.commit()

        print("Sample data inserted successfully.")

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


if __name__ == "__main__":
    seed_database()