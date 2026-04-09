from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import models, schemas
from ..database import get_db

router = APIRouter(
    prefix="/supplier",
    tags=["suppliers"],
)


@router.post("/", response_model=schemas.Supplier)
def create_supplier(supplier: schemas.SupplierCreate, db: Session = Depends(get_db)):
    db_supplier = models.Supplier(name=supplier.name, city=supplier.city)
    db.add(db_supplier)
    db.commit()
    db.refresh(db_supplier)
    return db_supplier
