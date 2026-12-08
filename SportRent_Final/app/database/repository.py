from typing import Any
from beanie import PydanticObjectId
from pydantic import BaseModel

class Database:
    def __init__(self, model):
        self.model = model
    async def save(self, document) -> None:
        await document.insert()
    async def get(self, doc_id: PydanticObjectId) -> Any:
        return await self.model.get(doc_id)
    async def get_all(self) -> list[Any]:
        return await self.model.find_all().to_list()
    async def update(self, doc_id: PydanticObjectId, body: BaseModel):
        doc = await self.get(doc_id)
        if not doc:
            return None
        changes = body.model_dump(exclude_none=True)
        if changes:
            await doc.set(changes)
        return doc
    async def delete(self, doc_id: PydanticObjectId) -> bool:
        doc = await self.get(doc_id)
        if not doc:
            return False
        await doc.delete()
        return True
