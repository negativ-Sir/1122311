from beanie import Document, Link
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class SportItem(Document):
    name: str
    category: str
    description: str
    daily_price: float = Field(gt=0)
    available: bool = True
    image_name: str = "equipment.svg"
    class Settings:
        name = "sport_items"

class Rental(Document):
    item: Link[SportItem]
    customer_name: str
    start_date: datetime
    end_date: datetime
    total_price: float = Field(ge=0)
    status: str = "created"
    class Settings:
        name = "rentals"

class SportItemUpdate(BaseModel):
    name: Optional[str] = None
    category: Optional[str] = None
    description: Optional[str] = None
    daily_price: Optional[float] = None
    available: Optional[bool] = None

class RentalCreate(BaseModel):
    item_id: str
    customer_name: str = Field(min_length=2)
    start_date: datetime
    end_date: datetime
