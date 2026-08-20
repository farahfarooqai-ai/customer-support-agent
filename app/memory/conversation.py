conversations = {}


def get_conversation(customer_id):
    return conversations.get(
        customer_id,
        {
            "messages": [],
            "tool_results": [],
            "tickets": []
        }
    )


def add_message(customer_id, role, content):
    conversation = get_conversation(customer_id)

    conversation["messages"].append({
        "role": role,
        "content": content
    })

    conversations[customer_id] = conversation


def add_tool_result(customer_id, result):
    conversation = get_conversation(customer_id)

    conversation["tool_results"].append(result)

    conversations[customer_id] = conversation


def add_ticket(customer_id, ticket):
    conversation = get_conversation(customer_id)

    conversation["tickets"].append(ticket)

    conversations[customer_id] = conversation

def get_history_text(customer_id):
    conversation = get_conversation(customer_id)

    messages = conversation["messages"]

    return "\n".join(
        f'{message["role"]}: {message["content"]}'
        for message in messages
    )