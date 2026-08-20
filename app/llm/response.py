from langchain_core.messages import SystemMessage, HumanMessage

from app.llm.provider import get_llm
from app.llm.prompts import SYSTEM_PROMPT


def generate_response(
    customer_message,
    rag_context="",
    tool_results="",
    conversation_history=""
):
    llm = get_llm()

    prompt = f"""
Relevant company information:
{rag_context}

Tool results:
{tool_results}

Conversation history:
{conversation_history}

Customer message:
{customer_message}
"""

    messages = [
        SystemMessage(content=SYSTEM_PROMPT),
        HumanMessage(content=prompt)
    ]

    response = llm.invoke(messages)

    return response.content