import httpx
import uuid
import os

INVENTORY_SERVICE_URL = os.getenv("INVENTORY_SERVICE_URL", "http://inventory-service:8000")

class InventoryClient:
    @staticmethod
    async def update_stock(
        company_id: uuid.UUID,
        branch_id: uuid.UUID,
        product_id: uuid.UUID,
        quantity_change: float,
        transaction_type: str,
        reference_id: uuid.UUID
    ):
        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"{INVENTORY_SERVICE_URL}/api/v1/inventory/update",
                json={
                    "company_id": str(company_id),
                    "branch_id": str(branch_id),
                    "product_id": str(product_id),
                    "quantity_change": quantity_change,
                    "transaction_type": transaction_type,
                    "reference_id": str(reference_id)
                }
            )
            response.raise_for_status()
            return response.json()
