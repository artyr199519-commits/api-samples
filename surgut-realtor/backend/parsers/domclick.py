import time
import hashlib
from typing import List
from .base import BaseParser
from ..models import Listing


class DomclickParser(BaseParser):
    source_name = "Домклик"

    async def fetch(self, city: str = "Сургут") -> List[Listing]:
        """
        PRODUCTION: XML-фид для агентств Домклик (кабинет агентства)
          https://domclick.ru/ → партнёрский раздел → загрузка/выгрузка XML
        Формат близок к YRL, но со своими расширениями.
        """
        now = time.time()
        raw = [
            {"ext": "dc-7812", "title": "3-к квартира, ул. Мира 38",
             "price": 8750000, "rooms": "3", "area": 78.0, "floor": 4, "floors": 9,
             "district": "Центр"},
            {"ext": "dc-7813", "title": "1-к квартира, ул. Маяковского 19",
             "price": 4800000, "rooms": "1", "area": 42.0, "floor": 8, "floors": 10,
             "district": "мкр. 23"},
        ]
        return [self._normalize(r, now) for r in raw]

    def _normalize(self, r: dict, ts: float) -> Listing:
        uid = hashlib.sha1(f"domclick:{r['ext']}".encode()).hexdigest()[:12]
        return Listing(
            id=uid, source="Домклик", external_id=r["ext"],
            url=f"https://surgut.domclick.ru/card/sale__flat__{r['ext']}",
            title=r["title"], price=r["price"], rooms=r["rooms"],
            area=r["area"], floor=r["floor"], floors=r["floors"],
            district=r["district"], fetched_at=ts,
        )
