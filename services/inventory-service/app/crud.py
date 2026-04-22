from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import asc
from datetime import datetime
import uuid
from . import models, schemas

class CRUDInventory:
    def create_batch(self, db: Session, batch_in: schemas.StockBatchBase) -> models.StockBatch:
        # 1. Create Batch
        batch = models.StockBatch(**batch_in.dict())
        db.add(batch)
        db.flush()
        
        # 2. Update overall balance
        balance = db.query(models.StockBalance).filter(
            models.StockBalance.branch_id == batch_in.branch_id,
            models.StockBalance.product_id == batch_in.product_id
        ).first()
        
        if balance:
            balance.total_quantity += batch_in.quantity
        else:
            balance = models.StockBalance(
                branch_id=batch_in.branch_id,
                product_id=batch_in.product_id,
                total_quantity=batch_in.quantity
            )
            db.add(balance)
        
        # 3. Log entry
        ledger = models.InventoryLedger(
            branch_id=batch_in.branch_id,
            product_id=batch_in.product_id,
            batch_id=batch.id,
            quantity_change=batch_in.quantity,
            transaction_type=models.InventoryTransactionType.PURCHASE
        )
        db.add(ledger)
        
        db.commit()
        db.refresh(batch)
        return batch

    def update_stock(self, db: Session, update_in: schemas.StockUpdate) -> dict:
        # 1. Update overall balance
        balance = db.query(models.StockBalance).filter(
            models.StockBalance.branch_id == update_in.branch_id,
            models.StockBalance.product_id == update_in.product_id
        ).first()
        
        if not balance or (update_in.quantity_change < 0 and balance.total_quantity < abs(update_in.quantity_change)):
            if update_in.quantity_change < 0:
                raise ValueError("Insufficient stock")
        
        quantity_to_deduct = abs(update_in.quantity_change)
        
        # 2. FIFO Batch Deduction
        if update_in.quantity_change < 0:
            batches = db.query(models.StockBatch).filter(
                models.StockBatch.branch_id == update_in.branch_id,
                models.StockBatch.product_id == update_in.product_id,
                models.StockBatch.quantity > 0,
                models.StockBatch.expiry_date > datetime.utcnow()
            ).order_by(asc(models.StockBatch.production_date), asc(models.StockBatch.expiry_date)).all()
            
            for batch in batches:
                if quantity_to_deduct <= 0:
                    break
                
                deduction = min(batch.quantity, quantity_to_deduct)
                batch.quantity -= deduction
                quantity_to_deduct -= deduction
                
                ledger = models.InventoryLedger(
                    branch_id=update_in.branch_id,
                    product_id=update_in.product_id,
                    batch_id=batch.id,
                    quantity_change=-float(deduction),
                    transaction_type=update_in.transaction_type,
                    reference_id=update_in.reference_id
                )
                db.add(ledger)
                
            if quantity_to_deduct > 0:
                db.rollback()
                raise ValueError("Insufficient non-expired stock in batches")
        
        # Update aggregate
        if not balance:
            # Handle case where stock is added for the first time without a batch (though unlikely with current design)
            balance = models.StockBalance(
                branch_id=update_in.branch_id,
                product_id=update_in.product_id,
                total_quantity=update_in.quantity_change
            )
            db.add(balance)
        else:
            balance.total_quantity += update_in.quantity_change
            
        db.commit()
        return {"status": "success", "new_total": balance.total_quantity}

    def get_expiry_alerts(self, db: Session, branch_id: uuid.UUID, days: int) -> List[dict]:
        now = datetime.utcnow()
        import datetime as dt
        future = now + dt.timedelta(days=days)
        
        batches = db.query(models.StockBatch).filter(
            models.StockBatch.branch_id == branch_id,
            models.StockBatch.expiry_date <= future,
            models.StockBatch.quantity > 0
        ).all()
        
        return [{
            "product_id": b.product_id,
            "batch_id": b.id,
            "expiry_date": b.expiry_date,
            "days_until_expiry": (b.expiry_date - now).days,
            "quantity": b.quantity
        } for b in batches]

inventory_crud = CRUDInventory()
