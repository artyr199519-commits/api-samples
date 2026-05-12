from pydantic import BaseModel, Field
from typing import Literal, Optional


class Listing(BaseModel):
    """Единая нормализованная модель объекта недвижимости."""
    id: str                           # стабильный хэш: source + external_id
    source: Literal['Avito', 'Циан', 'Домклик', 'Яндекс']
    external_id: str                  # id на площадке
    url: str                          # исходная ссылка

    title: str
    price: int                        # в рублях
    rooms: str                        # "1" | "2" | "3" | "4+" | "studio"
    area: float                       # м²
    floor: int
    floors: int                       # этажность дома

    district: str                     # микрорайон / район Сургута
    address: Optional[str] = None

    photo: Optional[str] = None
    lat: Optional[float] = None
    lon: Optional[float] = None

    fetched_at: float = Field(description="unix ts сбора")


class Lead(BaseModel):
    name: str
    phone: str
    goal: Optional[str] = None
    comment: Optional[str] = None
