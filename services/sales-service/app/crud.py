from typing import List, Optional, Any
from sqlalchemy.orm import Session
from datetime import datetime
import uuid
from . import models, schemas
from .clients.inventory import InventoryClient

class CRUDSales:
    # --- SHIFT MANAGEMENT ---
    def get_active_shift(self, db: Session, cashier_id: uuid.UUID) -> Optional[models.Shift]:
        return db.query(models.Shift).filter(
            models.Shift.cashier_id == cashier_id,
            models.Shift.status == models.ShiftStatus.OPEN
        ).first()

    def open_shift(self, db: Session, cashier_id: uuid.UUID, shift_in: schemas.ShiftCreate) -> models.Shift:
        shift = models.Shift(
            branch_id=shift_in.branch_id,
            register_id=shift_in.register_id,
            cashier_id=cashier_id,
            initial_cash=shift_in.initial_cash
        )
        db.add(shift)
        db.commit()
        db.refresh(shift)
        return shift

    def close_shift(self, db: Session, shift_id: uuid.UUID, final_cash: float) -> Optional[models.Shift]:
        shift = db.query(models.Shift).filter(models.Shift.id == shift_id).first()
        if not shift or shift.status == models.ShiftStatus.CLOSED:
            return None
        
        shift.status = models.ShiftStatus.CLOSED
        shift.closed_at = datetime.utcnow()
        shift.final_cash = final_cash
        db.commit()
        db.refresh(shift)
        return shift

    # --- HELD SALES ---
    def hold_sale(self, db: Session, cashier_id: uuid.UUID, held_in: schemas.HeldSaleCreate) -> models.HeldSale:
        held = models.HeldSale(
            branch_id=held_in.branch_id,
            cashier_id=cashier_id,
            customer_name=held_in.customer_name,
            cart_data=held_in.cart_data
        )
        db.add(held)
        db.commit()
        db.refresh(held)
        return held

    def get_held_sales(self, db: Session, cashier_id: uuid.UUID) -> List[models.HeldSale]:
        return db.query(models.HeldSale).filter(models.HeldSale.cashier_id == cashier_id).all()

    # --- CHECKOUT ---
    async def create_sale(
        self, 
        db: Session, 
        company_id: uuid.UUID, 
        cashier_id: uuid.UUID, 
        sale_in: schemas.SaleCreate
    ) -> models.Sale:
        # 1. Verify Active Shift
        shift = db.query(models.Shift).filter(
            models.Shift.id == sale_in.shift_id,
            models.Shift.status == models.ShiftStatus.OPEN
        ).first()
        if not shift:
            raise ValueError("A valid open shift is required for checkout")

        # 2. Calculate Totals
        total_amount = sum(item.quantity * item.unit_price for item in sale_in.items)
        
        # 3. Create Sale
        sale_id = uuid.uuid4()
        receipt_number = f"R-{datetime.now().strftime('%y%m%d%H%M%S')}"
        
        sale = models.Sale(
            id=sale_id,
            company_id=company_id,
            branch_id=sale_in.branch_id,
            register_id=sale_in.register_id,
            cashier_id=cashier_id,
            shift_id=sale_in.shift_id,
            receipt_number=receipt_number,
            total_amount=total_amount,
            payable_amount=total_amount - sale_in.discount_amount,
            payment_method=sale_in.payment_method
        )
        db.add(sale)
        
        # 4. Create Sale Items
        for item in sale_in.items:
            si = models.SaleItem(
                sale_id=sale_id,
                product_id=item.product_id,
                quantity=item.quantity,
                unit_price=item.unit_price
            )
            db.add(si)
            
            # 5. Deduct Stock via Inventory Service
            await InventoryClient.update_stock(
                company_id=company_id,
                branch_id=sale_in.branch_id,
                product_id=item.product_id,
                quantity_change=-item.quantity,
                transaction_type="sale",
                reference_id=sale_id
            )
            
        db.commit()
        db.refresh(sale)
        return sale

    def get_sale_receipt(self, db: Session, sale_id: uuid.UUID) -> Optional[dict]:
        sale = db.query(models.Sale).filter(models.Sale.id == sale_id).first()
        if not sale:
            return None
        
        items = db.query(models.SaleItem).filter(models.SaleItem.sale_id == sale_id).all()
        
        return {
            "header": {
                "receipt_no": sale.receipt_number,
                "date": sale.created_at.isoformat(),
                "cashier_id": str(sale.cashier_id)
            },
            "items": [
                {
                    "id": str(i.product_id),
                    "qty": i.quantity,
                    "price": i.unit_price,
                    "total": i.quantity * i.unit_price
                } for i in items
            ],
            "totals": {
                "total": sale.total_amount,
                "discount": sale.total_amount - sale.payable_amount,
                "payable": sale.payable_amount,
                "payment_method": sale.payment_method
            },
            "qr_code_content": f"https://verify.pos.uz/receipt/{sale.receipt_number}"
        }

sales_crud = CRUDSales()

class CRUDRegister:
    def get(self, db: Session, id: uuid.UUID) -> Optional[models.Register]:
        return db.query(models.Register).filter(models.Register.id == id).first()

    def get_by_branch(self, db: Session, branch_id: uuid.UUID) -> List[models.Register]:
        return db.query(models.Register).filter(models.Register.branch_id == branch_id).all()

    def create(self, db: Session, company_id: uuid.UUID, obj_in: schemas.RegisterCreate) -> models.Register:
        db_obj = models.Register(
            **obj_in.dict(),
            company_id=company_id
        )
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def delete(self, db: Session, id: uuid.UUID) -> bool:
        db_obj = db.query(models.Register).filter(models.Register.id == id).first()
        if db_obj:
            db.delete(db_obj)
            db.commit()
            return True
        return False

register_crud = CRUDRegister()
