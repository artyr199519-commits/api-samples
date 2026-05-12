import time
import hashlib
from typing import List
from .base import BaseParser
from ..models import Listing


class CianParser(BaseParser):
    source_name = "Циан"

    async def fetch(self, city: str = "Сургут") -> List[Listing]:
        """
        PRODUCTION: партнёрская XML-автозагрузка Циан для агентств
          - агентство получает feed_id и выкладывает XML по их схеме
          - обратный вариант: партнёрский JSON-API (по договору)
        HTML-скрапинг блокируется Qrator + JS-челленджами.
        """
        now = time.time()
        raw = [
            {"ext": "cn-55210", "title": "1-к квартира, ул. Университетская 5",
             "price": 4200000, "rooms": "1", "area": 38.0, "floor": 12, "floors": 16,
             "district": "мкр. 32"},
            {"ext": "cn-55211", "title": "3-к квартира, ул. Гагарина 14",
             "price": 9200000, "rooms": "3", "area": 85.0, "floor": 2, "floors": 5,
             "district": "Центр"},
        ]
        return [self._normalize(r, now) for r in raw]

    def _normalize(self, r: dict, ts: float) -> Listing:
        uid = hashlib.sha1(f"cian:{r['ext']}".encode()).hexdigest()[:12]
        return Listing(
            id=uid, source="Циан", external_id=r["ext"],
            url=f"https://surgut.cian.ru/sale/flat/{r['ext']}/",
            title=r["title"], price=r["price"], rooms=r["rooms"],
            area=r["area"], floor=r["floor"], floors=r["floors"],
            district=r["district"], fetched_at=ts,
        )
