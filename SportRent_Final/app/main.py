import os
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from app.database.connection import initialize_database, close_database
from app.routes.items import router as items_router
from app.routes.rentals import router as rentals_router
from app.routes.fines import router as fines_router
from app.routes.pages import router as pages_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    if os.getenv("APP_ENV") != "test":
        await initialize_database()
    yield
    if os.getenv("APP_ENV") != "test":
        await close_database()

def create_app():
    app = FastAPI(title="SportRent — платформа аренды спортивного инвентаря", version="2.0.0", lifespan=lifespan)
    app.mount("/static", StaticFiles(directory="app/static"), name="static")
    app.include_router(pages_router)
    app.include_router(items_router)
    app.include_router(rentals_router)
    app.include_router(fines_router)
    @app.get("/health", tags=["Состояние системы"])
    async def health():
        return {"status": "ok", "service": "SportRent API"}
    return app

app = create_app()
