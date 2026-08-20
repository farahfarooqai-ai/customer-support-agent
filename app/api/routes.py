from fastapi import APIRouter, HTTPException

from app.api.schemas import ChatRequest, ChatResponse
from app.agent.agent import run_agent
from app.tools.customer_tools import get_customer
from app.tools.order_tools import get_customer_orders

from app.approvals.approval_manager import (
    create_approval,
    get_approval,
    approve,
    reject
)


router = APIRouter()


@router.get("/health")
def health():
    return {
        "status": "healthy"
    }


@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    # Validate message
    if not request.message.strip():
        raise HTTPException(
            status_code=400,
            detail="Message cannot be empty"
        )

    if len(request.message) > 2000:
        raise HTTPException(
            status_code=400,
            detail="Message is too long"
        )

    customer = get_customer(request.customer_id)

    if not customer:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    answer = run_agent(
        customer_message=request.message,
        customer_id=request.customer_id
    )

    return ChatResponse(
        answer=answer,
        ticket_id=None
    )


@router.get("/customers/{customer_id}")
def get_customer_api(customer_id: str):

    customer = get_customer(customer_id)

    if not customer:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    return customer


@router.get("/customers/{customer_id}/orders")
def get_orders(customer_id: str):

    customer = get_customer(customer_id)

    if not customer:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    return get_customer_orders(customer_id)


@router.post("/approvals")
def create_approval_api(
    customer_id: str,
    action: str,
    details: dict
):
    approval = create_approval(
        customer_id=customer_id,
        action=action,
        details=details
    )

    return approval


@router.get("/approvals/{approval_id}")
def get_approval_api(approval_id: str):

    approval = get_approval(approval_id)

    if not approval:
        raise HTTPException(
            status_code=404,
            detail="Approval not found"
        )

    return approval


@router.post("/approvals/{approval_id}/approve")
def approve_request(approval_id: str):

    approval = approve(approval_id)

    if not approval:
        raise HTTPException(
            status_code=404,
            detail="Approval not found"
        )

    if approval["status"] != "approved":
        return {
            "message": "Approval was already processed",
            "approval": approval
        }

    # Sensitive action would execute here.
    # Example:
    # request_refund(...)

    return {
        "message": "Approval accepted",
        "approval": approval
    }


@router.post("/approvals/{approval_id}/reject")
def reject_request(approval_id: str):

    approval = reject(approval_id)

    if not approval:
        raise HTTPException(
            status_code=404,
            detail="Approval not found"
        )

    return {
        "message": "Approval rejected",
        "approval": approval
    }