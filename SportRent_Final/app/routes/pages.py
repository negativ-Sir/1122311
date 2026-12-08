from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pathlib import Path
from app.models.inventory import SportItem, Rental
from app.models.fines import Fine

router = APIRouter(tags=["Пользовательский интерфейс"])
templates = Jinja2Templates(directory=str(Path(__file__).resolve().parents[1] / "templates"))

@router.get("/", response_class=HTMLResponse)
async def home(request: Request):
    items = await SportItem.find_all().to_list()
    return templates.TemplateResponse("index.html", {"request": request, "items": items})

@router.get("/rentals", response_class=HTMLResponse)
async def rentals_page(request: Request):
    rentals = await Rental.find_all(fetch_links=True).to_list()
    return templates.TemplateResponse("rentals.html", {"request": request, "rentals": rentals})

@router.get("/fines", response_class=HTMLResponse)
async def fines_page(request: Request):
    fines = await Fine.find_all(fetch_links=True).to_list()
    return templates.TemplateResponse("fines.html", {"request": request, "fines": fines})

@router.get("/admin", response_class=HTMLResponse)
async def admin_page(request: Request):
    items = await SportItem.find_all().to_list()
    return templates.TemplateResponse("admin.html", {"request": request, "items": items})
