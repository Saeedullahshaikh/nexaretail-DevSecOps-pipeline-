from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from app.config import settings

app = FastAPI(title="NexaRetail Orders API", version=settings.app_version)


class OrderRequest(BaseModel):
    customer_id: str = Field(min_length=3, max_length=32, pattern=r"^[A-Za-z0-9_-]+$")
    item_sku: str = Field(min_length=3, max_length=40, pattern=r"^[A-Za-z0-9_-]+$")
    quantity: int = Field(gt=0, le=100)


class OrderResponse(BaseModel):
    order_id: str
    customer_id: str
    item_sku: str
    quantity: int
    status: str


@app.get("/health", tags=["operations"])
def health():
    return {"status": "healthy"}


@app.get("/info", tags=["operations"])
def info():
    return {
        "service": settings.app_name,
        "version": settings.app_version,
        "environment": settings.environment,
    }


@app.post("/orders", response_model=OrderResponse, status_code=201, tags=["orders"])
def create_order(payload: OrderRequest):
    if payload.item_sku.upper() == "BLOCKED-SKU":
        raise HTTPException(
            status_code=422, detail="This item is not available for ordering."
        )
    return OrderResponse(
        order_id=f"NR-{payload.customer_id.upper()}-{payload.item_sku.upper()}",
        customer_id=payload.customer_id,
        item_sku=payload.item_sku,
        quantity=payload.quantity,
        status="accepted",
    )
