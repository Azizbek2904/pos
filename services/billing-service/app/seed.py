from sqlalchemy.orm import Session
from app.db import get_db
from app import models
import uuid

def seed_plans():
    db_factory = next(get_db())
    db = db_factory # Since get_db yields the session
    
    # Check if plans already exist
    if db.query(models.Plan).count() > 0:
        print("Plans already seeded.")
        return

    plans = [
        models.Plan(
            id=uuid.uuid4(),
            name_uz="Standard (Oddiy)",
            name_ru="Стандартный",
            price=200000,
            billing_cycle_days=30,
            max_branches=1,
            max_users=3,
            description_uz="Kichik biznes uchun qulay tarif.",
            description_ru="Удобный тариф для малого бизнеса."
        ),
        models.Plan(
            id=uuid.uuid4(),
            name_uz="Professional (Pro)",
            name_ru="Профессиональный",
            price=300000,
            billing_cycle_days=30,
            max_branches=10,
            max_users=50,
            description_uz="Katta tarmoqlar uchun professional yechim.",
            description_ru="Профессиональное решение для крупных сетей."
        )
    ]
    
    db.add_all(plans)
    db.commit()
    print("Standard and Professional plans seeded successfully.")

if __name__ == "__main__":
    seed_plans()
