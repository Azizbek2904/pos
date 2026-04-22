from datetime import timedelta
from typing import Any
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from common.config import settings
from ..db import get_db
from common.security import create_access_token
from .. import schemas, crud

router = APIRouter()

@router.post("/login", response_model=schemas.Token)
def login_access_token(
    db: Session = Depends(get_db), form_data: OAuth2PasswordRequestForm = Depends()
) -> Any:
    user = crud.user_crud.authenticate(db, username=form_data.username, password=form_data.password)
    if not user:
        raise HTTPException(status_code=401, detail="Incorrect username or password")
    
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    return {
        "access_token": create_access_token(user.id, settings.SECRET_KEY, expires_delta=access_token_expires),
        "token_type": "bearer",
        "role": user.role.name if user.role else "USER",
        "company_id": user.company_id,
        "branch_id": user.branch_id
    }

@router.post("/register", response_model=schemas.UserRead)
def register_user(
    *, db: Session = Depends(get_db), user_in: schemas.UserCreate
) -> Any:
    user = crud.user_crud.get_by_username(db, username=user_in.username)
    if user:
        raise HTTPException(status_code=400, detail="The user with this username already exists")
    
    return crud.user_crud.create(db, obj_in=user_in)

