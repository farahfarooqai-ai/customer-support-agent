from typing import TypedDict


class AgentState(TypedDict):
    customer_message: str
    customer_id: str
    conversation_history: str
    rag_context: str
    tool_results: str
    response: str