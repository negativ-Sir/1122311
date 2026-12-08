from fastapi import APIRouter, HTTPException, status
from beanie import PydanticObjectId
from app.models.inventory import SportItem, SportItemUpdate
from app.database.repository import Database

router = APIRouter(prefix="/api/items", tags=["Каталог инвентаря"])
db = Database(SportItem)

@router.post("/", response_model=SportItem, status_code=status.HTTP_201_CREATED)
async def create_item(item: SportItem):
    await db.save(item)
    return item

@router.get("/", response_model=list[SportItem])
async def list_items():
    return await db.get_all()

@router.get("/{item_id}", response_model=SportItem)
async def get_item(item_id: PydanticObjectId):
    item = await db.get(item_id)
    if not item:
        raise HTTPException(404, "Инвентарь не найден")
    return item

@router.patch("/{item_id}", response_model=SportItem)
async def update_item(item_id: PydanticObjectId, body: SportItemUpdate):
    item = await db.update(item_id, body)
    if not item:
        raise HTTPException(404, "Инвентарь не найден")
    return item

@router.delete("/{item_id}")
async def delete_item(item_id: PydanticObjectId):
    if not await db.delete(item_id):
        raise HTTPException(404, "Инвентарь не найден")
    return {"message": "Позиция инвентаря удалена"}
