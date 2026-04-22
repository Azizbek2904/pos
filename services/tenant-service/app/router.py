from typing import List, Any
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import uuid
from . import models, schemas, crud
from .db import get_db

router = APIRouter()

@router.post("/", response_model=schemas.TenantRead)
def create_tenant(
    *,
    db: Session = Depends(get_db),
    tenant_in: schemas.TenantCreate
) -> Any:
    existing = crud.tenant_crud.get_by_domain(db, domain=tenant_in.domain)
    if existing:
        raise HTTPException(status_code=400, detail="Domain already registered")
    return crud.tenant_crud.create(db, obj_in=tenant_in)

@router.get("/", response_model=List[schemas.TenantRead])
def list_tenants(db: Session = Depends(get_db)):
    return crud.tenant_crud.get_all(db)

@router.patch("/{tenant_id}/status", response_model=schemas.TenantRead)
def update_tenant_status(
    tenant_id: uuid.UUID,
    status: models.TenantStatus,
    db: Session = Depends(get_db)
):
    tenant = crud.tenant_crud.get(db, id=tenant_id)
    if not tenant:
        raise HTTPException(status_code=404, detail="Tenant not found")
    return crud.tenant_crud.update_status(db, db_obj=tenant, status=status)

@router.get("/{tenant_id}", response_model=schemas.TenantRead)
def get_tenant(
    tenant_id: uuid.UUID,
    db: Session = Depends(get_db)
) -> Any:
    tenant = crud.tenant_crud.get(db, id=tenant_id)
    if not tenant:
        raise HTTPException(status_code=404, detail="Tenant not found")
    return tenant

@router.get("/owner/{owner_id}", response_model=List[schemas.TenantRead])
def get_tenants_by_owner(
    owner_id: uuid.UUID,
    db: Session = Depends(get_db)
) -> Any:
    return crud.tenant_crud.get_by_owner(db, owner_id=owner_id)

@router.put("/{tenant_id}", response_model=schemas.TenantRead)
def update_tenant(
    tenant_id: uuid.UUID,
    tenant_in: schemas.TenantUpdate,
    db: Session = Depends(get_db)
) -> Any:
    tenant = crud.tenant_crud.get(db, id=tenant_id)
    if not tenant:
        raise HTTPException(status_code=404, detail="Tenant not found")
    return crud.tenant_crud.update(db, db_obj=tenant, obj_in=tenant_in)

# Branch Endpoints

@router.post("/branches", response_model=schemas.BranchRead)
def create_branch(
    *,
    db: Session = Depends(get_db),
    branch_in: schemas.BranchCreate
) -> Any:
    tenant = crud.tenant_crud.get(db, id=branch_in.tenant_id)
    if not tenant:
        raise HTTPException(status_code=404, detail="Tenant not found")
    return crud.branch_crud.create(db, obj_in=branch_in)

@router.get("/{tenant_id}/branches", response_model=List[schemas.BranchRead])
def list_tenant_branches(
    tenant_id: uuid.UUID,
    db: Session = Depends(get_db)
):
    return crud.branch_crud.get_by_tenant(db, tenant_id=tenant_id)

@router.get("/branches/{branch_id}", response_model=schemas.BranchRead)
def get_branch(
    branch_id: uuid.UUID,
    db: Session = Depends(get_db)
) -> Any:
    branch = crud.branch_crud.get(db, id=branch_id)
    if not branch:
        raise HTTPException(status_code=404, detail="Branch not found")
    return branch

@router.patch("/branches/{branch_id}", response_model=schemas.BranchRead)
def update_branch(
    branch_id: uuid.UUID,
    branch_in: schemas.BranchUpdate,
    db: Session = Depends(get_db)
) -> Any:
    branch = crud.branch_crud.get(db, id=branch_id)
    if not branch:
        raise HTTPException(status_code=404, detail="Branch not found")
    return crud.branch_crud.update(db, db_obj=branch, obj_in=branch_in)

@router.delete("/branches/{branch_id}")
def delete_branch(
    branch_id: uuid.UUID,
    db: Session = Depends(get_db)
):
    success = crud.branch_crud.delete(db, id=branch_id)
    if not success:
        raise HTTPException(status_code=404, detail="Branch not found")
    return {"status": "success"}
