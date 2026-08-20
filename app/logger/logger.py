import json
from datetime import datetime
from pathlib import Path


# Project root
BASE_DIR = Path(__file__).resolve().parents[2]

# Log file
LOG_FILE = BASE_DIR / "data" / "agent_logs.jsonl"


def log_event(
    customer_id,
    message,
    agent_decision,
    tools_used,
    tool_results,
    final_response,
    approval=None,
    action=None,
):
    """
    Save one complete agent event to the JSONL log file.
    """

    # Make sure data directory exists
    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)

    event = {
        "timestamp": datetime.now().isoformat(),
        "customer_id": customer_id,
        "message": message,
        "agent_decision": agent_decision,
        "tools_used": tools_used,
        "tool_results": tool_results,
        "final_response": final_response,
        "approval": approval,
        "action": action,
    }

    with open(LOG_FILE, "a", encoding="utf-8") as file:
        file.write(json.dumps(event) + "\n")