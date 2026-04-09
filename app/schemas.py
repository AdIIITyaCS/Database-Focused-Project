from pydantic import BaseModel


class InventoryBase(BaseModel):
    product_name: str
    quantity: int
    price: float


class InventoryCreate(InventoryBase):
    supplier_id: int


class Inventory(InventoryBase):
    id: int
    supplier_id: int

    class Config:
        orm_mode = True


class SupplierBase(BaseModel):
    name: str
    city: str


class SupplierCreate(SupplierBase):
    pass


class Supplier(SupplierBase):
    id: int
    inventory: list[Inventory] = []

    class Config:
        orm_mode = True
