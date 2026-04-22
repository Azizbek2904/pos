from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
import google.generativeai as genai
from .core.config import settings

router = APIRouter()

# Setup Google Gemini
genai.configure(api_key=settings.GOOGLE_API_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')

@router.post("/analyze/business-strategy")
async def analyze_business(
    sales_data: List[dict],
    inventory_data: List[dict],
    expiry_alerts: List[dict]
) -> Any:
    """
    Advanced AI Consultant: Analyzes the intersection of sales, current stock, and expiry dates.
    """
    prompt = f"""
    You are a professional Retail Business Strategy Consultant. 
    Analyze the following data for a POS system and provide actionable insights in Uzbek and Russian.
    
    DATA:
    Recent Sales Performance: {sales_data}
    Current Inventory Levels: {inventory_data}
    Products Expiring Soon: {expiry_alerts}
    
    TASKS:
    1. Identify products that are overstocked and suggest promotions.
    2. Identify products nearing expiry with low sales and suggest immediate clearance prices.
    3. Predict which products will run out based on sales velocity.
    4. Suggested discounts and bundle offers.
    
    RESPONSE FORMAT:
    Provide the response as a clear, professional report with bullet points.
    """
    
    try:
        response = model.generate_content(prompt)
        return {"consultant_report": response.text}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"AI generation failed: {str(e)}")

@router.post("/forecast/demand")
async def forecast_demand(historical_sales: List[dict]) -> Any:
    # Existing forecasting logic enhanced
    prompt = f"Analyze these historical sales and forecast demand for the next 30 days. Data: {historical_sales}"
    try:
        response = model.generate_content(prompt)
        return {"forecast": response.text}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Forecasting failed: {str(e)}")
