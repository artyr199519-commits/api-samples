import time
import hashlib
from typing import List
from .base import BaseParser
from ..models import Listing


class AvitoParser(BaseParser):
    source_name = "Avito"

    async def fetch(self, city: str = "Сургут") -> List[Listing]:
        """
        PRODUCTION: использовать Avito API (https://developers.avito.ru/)
          1. OAuth client_credentials → access_token
          2. GET /core/v1/items?category=realty&locationId=<Сургут>
          3. Для каждого item — /core/v1/items/{id}
        Скрапинг HTML запрещён ToS и ловится антиботом Avito.

        Ниже — заглушка с реалистичными моковыми данными для Сургута.
        """
        now = time.time()
        raw = [
            {"ext": "av-10001", "title": "2-к квартира, пр. Ленина 28",
             "price": 5900000, "rooms": "2", "area": 54.0, "floor": 7, "floors": 16,
             "district": "мкр. 30"},
            {"ext": "av-10002", "title": "1-к квартира, ул. Университетская 23",
             "price": 4200000, "rooms": "1", "area": 38.0, "floor": 12, "floors": 16,
             "district": "мкр. 32"},
            {"ext": "av-10003", "title": "Студия, ул. Профсоюзов 11",
             "price": 2800000, "rooms": "studio", "area": 22.0, "floor": 3, "floors": 9,
             "district": "мкр. 25"},
        ]
        return [self._normalize(r, now) for r in raw]

    def _normalize(self, r: dict, ts: float) -> Listing:
        uid = hashlib.sha1(f"avito:{r['ext']}".encode()).hexdigest()[:12]
        return Listing(
            id=uid, source="Avito", external_id=r["ext"],
            url=f"https://www.avito.ru/surgut/kvartiry/{r['ext']}",
            title=r["title"], price=r["price"], rooms=r["rooms"],
            area=r["area"], floor=r["floor"], floors=r["floors"],
            district=r["district"], fetched_at=ts,
        )
