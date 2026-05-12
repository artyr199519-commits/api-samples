import time
import hashlib
from typing import List
from .base import BaseParser
from ..models import Listing


class YandexParser(BaseParser):
    source_name = "Яндекс"

    async def fetch(self, city: str = "Сургут") -> List[Listing]:
        """
        PRODUCTION: официальный YRL XML-feed
          https://yandex.ru/support/realty/requirements/requirements-data.html
        Агентство публикует XML по URL, Яндекс его подтягивает.
        Мы же можем читать YRL-фиды партнёров-застройщиков Сургута и
        подмешивать в нашу базу.
        """
        now = time.time()
        raw = [
            {"ext": "yd-33101", "title": "Студия, ул. Югорская 30",
             "price": 3100000, "rooms": "studio", "area": 24.0, "floor": 5, "floors": 17,
             "district": "мкр. 35"},
            {"ext": "yd-33102", "title": "2-к квартира, ул. Быстринская 6",
             "price": 7100000, "rooms": "2", "area": 62.0, "floor": 14, "floors": 16,
             "district": "мкр. 31"},
            {"ext": "yd-33103", "title": "2-к квартира, пр. Набережный 70",
             "price": 6400000, "rooms": "2", "area": 58.0, "floor": 10, "floors": 18,
             "district": "Энергетиков"},
        ]
        return [self._normalize(r, now) for r in raw]

    def _normalize(self, r: dict, ts: float) -> Listing:
        uid = hashlib.sha1(f"yandex:{r['ext']}".encode()).hexdigest()[:12]
        return Listing(
            id=uid, source="Яндекс", external_id=r["ext"],
            url=f"https://realty.yandex.ru/offer/{r['ext']}",
            title=r["title"], price=r["price"], rooms=r["rooms"],
            area=r["area"], floor=r["floor"], floors=r["floors"],
            district=r["district"], fetched_at=ts,
        )
