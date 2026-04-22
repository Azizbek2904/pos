import uuid
from datetime import datetime, timedelta
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from app.common.database import create_session # Adjusted path logic for scripts
# For simplicity in this script, we assume the DB is reachable at a local URL or via Docker
DATABASE_URI = "postgresql://postgres:postgres@localhost:5432/pos_db" # Example for local dev

def seed_data():
    engine = create_engine(DATABASE_URI)
    with Session(engine) as db:
        # 1. Create a SaaS Plan
        plan_id = uuid.uuid4()
        db.execute(f"INSERT INTO plans (id, name_uz, name_ru, price, max_branches, max_users) VALUES ('{plan_id}', 'Premium Reja', 'Премиум План', 100.0, 5, 20)")
        
        # 2. Create a Company
        company_id = uuid.uuid4()
        db.execute(f"INSERT INTO companies (id, name, subdomain, plan_id, status) VALUES ('{company_id}', 'Demo Marketplace', 'demo', '{plan_id}', 'active')")
        
        # 3. Create a Branch
        branch_id = uuid.uuid4()
        db.execute(f"INSERT INTO branches (id, company_id, name, is_active) VALUES ('{branch_id}', '{company_id}', 'Toshkent Markaz', true)")
        
        # 4. Create Categories (UZ/RU)
        cat_id = uuid.uuid4()
        db.execute(f"INSERT INTO categories (id, company_id, name_uz, name_ru) VALUES ('{cat_id}', '{company_id}', 'Oziq-ovqat', 'Продукты питания')")
        
        # 5. Create Products (UZ/RU)
        prod_id1 = uuid.uuid4()
        db.execute(f"INSERT INTO products (id, company_id, name_uz, name_ru, barcode, sale_price, cost_price, category_id) VALUES ('{prod_id1}', '{company_id}', 'Non', 'Хлеб', '001', 3000, 2000, '{cat_id}')")
        
        prod_id2 = uuid.uuid4()
        db.execute(f"INSERT INTO products (id, company_id, name_uz, name_ru, barcode, sale_price, cost_price, category_id) VALUES ('{prod_id2}', '{company_id}', 'Sut', 'Молоко', '002', 12000, 8000, '{cat_id}')")
        
        # 6. Seed some mock sales for AI Analytics
        for i in range(10):
            sale_id = uuid.uuid4()
            db.execute(f"INSERT INTO sales (id, company_id, branch_id, cashier_id, receipt_number, total_amount, payable_amount, status, created_at) "
                       f"VALUES ('{sale_id}', '{company_id}', '{branch_id}', '{uuid.uuid4()}', 'R-SEED-{i}', 15000, 15000, 'completed', '{datetime.now() - timedelta(days=i)}')")
            
        db.commit()
        print("Demo ma'lumotlar muvaffaqiyatli yuklandi (UZ/RU).")

if __name__ == "__main__":
    seed_data()
