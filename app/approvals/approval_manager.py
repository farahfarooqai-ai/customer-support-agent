approvals = {}


def create_approval(customer_id, action, details):
    approval_id = f"A{len(approvals) + 1:04d}"

    approval = {
        "approval_id": approval_id,
        "customer_id": customer_id,
        "action": action,
        "details": details,
        "status": "pending"
    }

    approvals[approval_id] = approval

    return approval


def get_approval(approval_id):
    return approvals.get(approval_id)


def approve(approval_id):
    approval = approvals.get(approval_id)

    if not approval:
        return None

    if approval["status"] != "pending":
        return approval

    approval["status"] = "approved"

    return approval


def reject(approval_id):
    approval = approvals.get(approval_id)

    if not approval:
        return None

    if approval["status"] != "pending":
        return approval

    approval["status"] = "rejected"

    return approval