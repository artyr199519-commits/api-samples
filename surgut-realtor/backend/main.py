from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pathlib import Path

from .models import Lead
from .aggregator import Aggregator

app = FastAPI(title="Этажи.Сургут API", version="1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

aggregator = Aggregator(ttl_seconds=900)  # 15 минут кэш


@app.get("/listings")
async def listings():
    """Все объявления со всех источников, дедуплицированные."""
    items = await aggregator.get()
    return [
        {
            "id": i.id, "source": i.source, "url": i.url,
            "title": i.title, "price": i.price, "rooms": i.rooms,
            "area": i.area, "floor": i.floor, "floors": i.floors,
            "district": i.district,
        }
        for i in items
    ]


@app.post("/refresh")
async def refresh():
    """Принудительно обновить кэш (по cron или руками)."""
    items = await aggregator.refresh()
    return {"ok": True, "count": len(items)}


@app.post("/lead")
async def lead(data: Lead):
    """Заявка с формы. В проде → CRM / Telegram / email."""
    # TODO: интеграция с Bitrix24 / amoCRM / Telegram-бот
    print(f"[LEAD] {data.name} {data.phone} — {data.goal}")
    return {"ok": True}


# раздача статики фронта (удобно для single-server деплоя)
frontend_dir = Path(__file__).resolve().parent.parent / "frontend"
if frontend_dir.exists():
    app.mount("/", StaticFiles(directory=str(frontend_dir), html=True), name="frontend")
