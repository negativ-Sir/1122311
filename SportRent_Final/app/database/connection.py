import os
from dotenv import load_dotenv
from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie
from app.models.inventory import SportItem, Rental
from app.models.users import User
from app.models.fines import Fine

load_dotenv()
_client = None

async def initialize_database():
    global _client
    database_url = os.getenv("DATABASE_URL", "mongodb://localhost:27017/sport_rental")
    _client = AsyncIOMotorClient(database_url)
    await init_beanie(
        database=_client.get_default_database(),
        document_models=[SportItem, Rental, User, Fine],
    )

async def close_database():
    global _client
    if _client is not None:
        _client.close()
        _client = None
