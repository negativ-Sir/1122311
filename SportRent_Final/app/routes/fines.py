from fastapi import APIRouter, HTTPException, status
from beanie import PydanticObjectId
from pydantic import BaseModel, Field
from app.models.fines import Fine
from app.models.inventory import Rental
from app.database.repository import Database

router = APIRouter(prefix="/api/fines", tags=["Штрафы"])
db = Database(Fine)
class FineCreate(BaseModel):
    rental_id: PydanticObjectId
    reason: str = Field(min_length=3)
    amount: float = Field(gt=0)

@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_fine(body: FineCreate):
    rental = await Rental.get(body.rental_id)
    if not rental:
        raise HTTPException(404, "Аренда не найдена")
    fine = Fine(rental=rental, reason=body.reason, amount=body.amount)
    await db.save(fine)
    return {"message": "Штраф начислен", "fine_id": str(fine.id), "status": fine.status}

@router.get("/", response_model=list[Fine])
async def list_fines():
    return await db.get_all()

@router.patch("/{fine_id}/pay")
async def pay_fine(fine_id: PydanticObjectId):
    fine = await db.get(fine_id)
    if not fine:
        raise HTTPException(404, "Штраф не найден")
    fine.status = "paid"
    await fine.save()
    return {"message": "Штраф оплачен", "status": fine.status}
