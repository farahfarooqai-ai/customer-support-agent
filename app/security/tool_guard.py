NORMAL_TOOLS = {
    "get_customer",
    "get_order",
    "get_product",
    "check_stock",
}

SENSITIVE_TOOLS = {
    "request_refund",
    "cancel_order",
}


def is_tool_allowed(tool_name: str, approved: bool = False) -> bool:
    if tool_name in NORMAL_TOOLS:
        return True

    if tool_name in SENSITIVE_TOOLS:
        return approved

    return False


def is_sensitive_tool(tool_name: str) -> bool:
    return tool_name in SENSITIVE_TOOLS