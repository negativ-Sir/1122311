from beanie import Document, Link
from pydantic import Field
from app.models.inventory import Rental

class Fine(Document):
    rental: Link[Rental]
    reason: str
    amount: float = Field(gt=0)
    status: str = "unpaid"
    class Settings:
        name = "fines"
