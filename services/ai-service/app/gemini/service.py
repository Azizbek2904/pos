import google.generativeai as genai
from typing import List, Dict
import os

class GeminiService:
    def __init__(self, api_key: str):
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-1.5-flash')
        
    async def get_pos_assistant_response(self, context_data: str, user_query: str) -> str:
        """
        AI Assistant context-locked to POS data.
        """
        system_instruction = (
            "Siz professional POS (Point of Sale) tizimi yordamchisiz. "
            "Sizga berilgan savollarga faqat tizimdagi savdo, ombor va billing ma'lumotlariga "
            "asoslanib javob bering. Agar savol POS tizimiga tegishli bo'lmasa, "
            "muloyimlik bilan faqat tizim haqida javob bera olishingizni ayting. "
            "Javoblarni o'zbek yoki rus tilida (savolga qarab) bering."
        )
        
        prompt = (
            f"Tizim ma'lumotlari: {context_data}\n\n"
            f"Foydalanuvchi savoli: {user_query}\n"
        )
        
        response = self.model.generate_content(
            f"{system_instruction}\n\n{prompt}"
        )
        return response.text

    async def forecast_stockout(self, sales_history: List[Dict]) -> str:
        """
        Forecasting logic using Gemini to analyze trend.
        """
        prompt = (
            "Quyidagi savdo tarixini tahlil qiling va qaysi tovarlar tez orada tugashi "
            "mumkinligini taxmin qiling. Faqat aniq ma'lumotlarga tayaning:\n"
            f"{sales_history}"
        )
        response = self.model.generate_content(prompt)
        return response.text
