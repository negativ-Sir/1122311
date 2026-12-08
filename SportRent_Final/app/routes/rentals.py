from datetime import datetime
from fastapi import APIRouter, HTTPException, status
from beanie import PydanticObjectId
from pydantic import BaseModel, Field
from app.models.inventory import Rental, SportItem
from app.database.repository import Database

router = APIRouter(prefix="/api/rentals", tags=["Аренда"])
db = Database(Rental)
class RentalCreate(BaseModel):
    item_id: PydanticObjectId
    customer_name: str = Field(min_length=2)
    start_date: datetime
    end_date: datetime

@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_rental(body: RentalCreate):
    if body.end_date <= body.start_date:
        raise HTTPException(400, "Дата окончания должна быть позже даты начала")
    item = await SportItem.get(body.item_id)
    if not item or not item.available:
        raise HTTPException(404, "Инвентарь недоступен")
    days = max(1, (body.end_date.date() - body.start_date.date()).days)
    rental = Rental(item=item, customer_name=body.customer_name,
                    start_date=body.start_date, end_date=body.end_date,
                    total_price=days * item.daily_price, status="awaiting_payment")
    await db.save(rental)
    item.available = False
    await item.save()
    return {"message": "Аренда оформлена", "rental_id": str(rental.id), "total_price": rental.total_price}

@router.get("/", response_model=list[Rental])
async def list_rentals():
    return await db.get_all()

@router.patch("/{rental_id}/return")
async def return_rental(rental_id: PydanticObjectId):
    rental = await db.get(rental_id)
    if not rental:
        raise HTTPException(404, "Аренда не найдена")
    rental.status = "returned"
    await rental.save()
    item = await rental.item.fetch()
    item.available = True
    await item.save()
    return {"message": "Возврат зарегистрирован", "status": rental.status}
