from langchain_core.messages import SystemMessage, HumanMessage

from app.llm.provider import get_llm
from app.llm.decision_prompt import DECISION_PROMPT


def decide_action(customer_message):
    llm = get_llm()

    messages = [
        SystemMessage(content=DECISION_PROMPT),
        HumanMessage(content=customer_message)
    ]

    response = llm.invoke(messages)

    return response.content.strip().upper()