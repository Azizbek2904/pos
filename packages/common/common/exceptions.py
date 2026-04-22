from fastapi import Request, status
from fastapi.responses import JSONResponse
from pydantic import ValidationError
import logging

logger = logging.getLogger("pos_platform")

async def global_exception_handler(request: Request, exc: Exception):
    """
    Standardized Error Response for the entire POS Platform.
    Ensures that clients receive clear, actionable error messages.
    """
    logger.error(f"Global Error Catch: {str(exc)} at {request.url}")
    
    if isinstance(exc, ValidationError):
        return JSONResponse(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            content={"detail": "Ma'lumotlar xato (Validation Error)", "errors": exc.errors()},
        )
    
    # Generic production-safe error
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "detail": "Kutilmagan xatolik yuz berdi. Iltimos, keyinroq urinib ko'ring.",
            "error_msg_ru": "Произошла непредвиденная ошибка. Пожалуйста, попробуйте позже."
        },
    )
