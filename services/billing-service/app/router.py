from typing import Any, List, Optional
from fastapi import APIRouter, Depends, HTTPException, Header, Request
from sqlalchemy.orm import Session
import uuid
import json

from . import schemas, crud
from .core.qulaypay import QulayPayClient
from .db import get_db

router = APIRouter()

@router.get("/plans", response_model=List[schemas.PlanRead])
def get_plans(db: Session = Depends(get_db)):
    return crud.billing_crud.get_plans(db)

@router.post("/subscribe", response_model=schemas.PaymentInitiated)
async def initiate_subscription(
    *,
    db: Session = Depends(get_db),
    company_id: uuid.UUID,
    subscribe_in: schemas.SubscribeRequest
) -> Any:
    try:
        return await crud.billing_crud.initiate_subscription(db, company_id=company_id, subscribe_in=subscribe_in)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/webhook")
async def qulaypay_webhook(
    request: Request,
    db: Session = Depends(get_db),
    x_qulaypay_signature: str = Header(None)
):
    body_bytes = await request.body()
    try:
        payload = json.loads(body_bytes)
    except:
        raise HTTPException(status_code=400, detail="Invalid JSON")

    if not QulayPayClient.verify_signature(payload, x_qulaypay_signature):
        raise HTTPException(status_code=401, detail="Invalid signature")

    external_id = payload.get("transaction_id")
    success = crud.billing_crud.process_payment_success(db, external_id=external_id)
    
    if not success:
        raise HTTPException(status_code=404, detail="Transaction not found")

    return {"status": "ok"}

@router.get("/subscription/status", response_model=schemas.SubscriptionRead)
def get_subscription_status(
    company_id: uuid.UUID,
    db: Session = Depends(get_db)
):
    status = crud.billing_crud.get_subscription_status(db, company_id=company_id)
    if not status:
        raise HTTPException(status_code=404, detail="Subscription not found")
    return status

# --- ADMIN ENDPOINTS ---

@router.patch("/admin/subscription/{company_id}")
def admin_adjust_subscription(
    company_id: uuid.UUID,
    days_to_add: int = 0,
    is_active: Optional[bool] = None,
    db: Session = Depends(get_db)
):
    sub = crud.billing_crud.admin_adjust_subscription(db, company_id=company_id, days_to_add=days_to_add, is_active=is_active)
    if not sub:
        raise HTTPException(status_code=404, detail="Subscription not found")
    return {"message": "Subscription updated", "new_expiry": sub.expires_at}

@router.post("/admin/plans", response_model=schemas.PlanRead)
def create_plan(plan_in: schemas.PlanBase, db: Session = Depends(get_db)):
    return crud.billing_crud.create_plan(db, plan_in=plan_in)

