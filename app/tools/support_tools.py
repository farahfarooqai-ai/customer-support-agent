TICKETS = {}


def create_ticket(customer_id, issue):
    ticket_id = f"T{len(TICKETS) + 1:04d}"

    ticket = {
        "ticket_id": ticket_id,
        "customer_id": customer_id,
        "issue": issue,
        "status": "Open"
    }

    TICKETS[ticket_id] = ticket

    return ticket


def update_ticket(ticket_id, status):
    if ticket_id not in TICKETS:
        return None

    TICKETS[ticket_id]["status"] = status

    return TICKETS[ticket_id]