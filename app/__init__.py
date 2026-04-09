from fastapi import FastAPI
from . import models
from .database import engine
from .routers import supplier, inventory

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(supplier.router)
app.include_router(inventory.router)
