from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func
from .. import models, schemas
from ..database import get_db

router = APIRouter(
    prefix="/inventory",
    tags=["inventory"],
)


@router.post("/", response_model=schemas.Inventory)
def create_inventory(inventory: schemas.InventoryCreate, db: Session = Depends(get_db)):
    db_supplier = db.query(models.Supplier).filter(
        models.Supplier.id == inventory.supplier_id).first()
    if not db_supplier:
        raise HTTPException(status_code=400, detail="Invalid supplier ID")
    if inventory.quantity < 0:
        raise HTTPException(
            status_code=400, detail="Quantity must be non-negative")
    if inventory.price <= 0:
        raise HTTPException(status_code=400, detail="Price must be positive")

    db_inventory = models.Inventory(**inventory.dict())
    db.add(db_inventory)
    db.commit()
    db.refresh(db_inventory)
    return db_inventory


@router.get("/")
def get_inventory(db: Session = Depends(get_db)):
    results = db.query(
        models.Supplier.name,
        func.sum(models.Inventory.quantity *
                 models.Inventory.price).label("total_value")
    ).join(models.Inventory).group_by(models.Supplier.name).order_by(func.sum(models.Inventory.quantity * models.Inventory.price).desc()).all()

    # Convert tuples to dictionaries for JSON serialization
    return [{"name": row[0], "total_value": row[1]} for row in results]
