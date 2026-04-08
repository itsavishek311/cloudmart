from pydantic import BaseModel
from typing import List


class CartItemRequest(BaseModel):
    product_id: str
    quantity: int


class HealthResponse(BaseModel):
    status: str
    database: str
