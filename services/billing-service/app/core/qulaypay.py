import hmac
import hashlib
import json
import httpx
from common.config import settings

class QulayPayClient:
    BASE_URL = "https://api.qulaypay.uz"

    @classmethod
    async def create_transaction(
        cls, 
        amount: int, 
        comment: str, 
        redirect_url: str = None,
        provider: str = None
    ):
        """
        Creates a transaction in QulayPay.
        """
        url = f"{cls.BASE_URL}/transaction/create"
        headers = {
            "Authorization": f"Bearer {settings.QULAYPAY_PUBLIC_KEY}",
            "Content-Type": "application/json"
        }
        payload = {
            "amount": amount,
            "comment": comment,
        }
        if redirect_url:
            payload["redirect_url"] = redirect_url
        if provider:
            payload["provider"] = provider

        async with httpx.AsyncClient() as client:
            response = await client.post(url, headers=headers, json=payload)
            response.raise_for_status()
            return response.json()

    @staticmethod
    def verify_signature(payload: dict, signature: str) -> bool:
        """
        Verifies the X-QulayPay-Signature.
        Formula: sha256_hmac(transaction_id + amount + net_amount + status, API_KEY)
        """
        data_string = (
            str(payload.get("transaction_id", "")) +
            str(payload.get("amount", "")) +
            str(payload.get("net_amount", "")) +
            str(payload.get("status", ""))
        )
        
        computed_sig = hmac.new(
            settings.QULAYPAY_SECRET_KEY.encode(),
            data_string.encode(),
            hashlib.sha256
        ).hexdigest()
        
        return hmac.compare_digest(computed_sig, signature)
