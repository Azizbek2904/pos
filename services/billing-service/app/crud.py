from typing import List, Optional, Any
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
import uuid
from . import models, schemas
from .core.qulaypay import QulayPayClient

class CRUDBilling:
    def get_plans(self, db: Session) -> List[models.Plan]:
        return db.query(models.Plan).all()

    def create_plan(self, db: Session, plan_in: schemas.PlanBase) -> models.Plan:
        plan = models.Plan(**plan_in.dict())
        db.add(plan)
        db.commit()
        db.refresh(plan)
        return plan

    async def initiate_subscription(
        self, 
        db: Session, 
        company_id: uuid.UUID, 
        subscribe_in: schemas.SubscribeRequest
    ) -> dict:
        # 1. Get Plan
        plan = db.query(models.Plan).filter(models.Plan.id == subscribe_in.plan_id).first()
        if not plan:
            raise ValueError("Plan not found")
        
        # 2. Create local transaction record
        transaction = models.PaymentTransaction(
            company_id=company_id,
            amount=plan.price,
            provider=subscribe_in.provider
        )
        db.add(transaction)
        db.flush()
        
        # 3. Create QulayPay transaction
        try:
            qulay_res = await QulayPayClient.create_transaction(
                amount=int(plan.price),
                comment=f"Payment for {plan.name_uz} plan",
                provider=subscribe_in.provider
            )
            transaction.external_id = qulay_res["transaction"]["id"]
            transaction.payment_url = qulay_res["transaction"]["payment_url"]
            db.commit()
        except Exception as e:
            db.rollback()
            raise Exception(f"QulayPay error: {str(e)}")
            
        return {
            "transaction_id": transaction.id,
            "payment_url": transaction.payment_url
        }

    def process_payment_success(self, db: Session, external_id: str) -> bool:
        transaction = db.query(models.PaymentTransaction).filter(
            models.PaymentTransaction.external_id == external_id
        ).first()
        
        if not transaction:
            return False

        if transaction.status == models.TransactionStatus.SUCCESS:
            return True

        transaction.status = models.TransactionStatus.SUCCESS
        
        # Update Subscription
        sub = db.query(models.Subscription).filter(models.Subscription.company_id == transaction.company_id).first()
        now = datetime.utcnow()
        new_expiry = (sub.expires_at if sub and sub.expires_at > now else now) + timedelta(days=30)

        if not sub:
            plan = db.query(models.Plan).first()
            sub = models.Subscription(
                company_id=transaction.company_id,
                plan_id=plan.id,
                expires_at=new_expiry,
                last_payment_at=now,
                is_active=True,
                status=models.SubscriptionStatus.ACTIVE
            )
            db.add(sub)
        else:
            sub.expires_at = new_expiry
            sub.last_payment_at = now
            sub.is_active = True
            sub.status = models.SubscriptionStatus.ACTIVE
            
        db.commit()
        return True

    def get_subscription_status(self, db: Session, company_id: uuid.UUID) -> Optional[dict]:
        sub = db.query(models.Subscription).filter(models.Subscription.company_id == company_id).first()
        if not sub:
            return None
        
        days_remaining = (sub.expires_at - datetime.utcnow()).days
        return {
            "id": sub.id,
            "plan_id": sub.plan_id,
            "status": sub.status,
            "is_active": sub.is_active,
            "expires_at": sub.expires_at,
            "last_payment_at": sub.last_payment_at,
            "days_remaining": max(0, days_remaining),
            "is_expiring_soon": 0 < days_remaining <= 3
        }

    def admin_adjust_subscription(self, db: Session, company_id: uuid.UUID, days_to_add: int, is_active: Optional[bool]) -> Optional[models.Subscription]:
        sub = db.query(models.Subscription).filter(models.Subscription.company_id == company_id).first()
        if not sub:
            return None
        
        if days_to_add != 0:
            sub.expires_at += timedelta(days=days_to_add)
        
        if is_active is not None:
            sub.is_active = is_active
            
        db.commit()
        return sub

billing_crud = CRUDBilling()
