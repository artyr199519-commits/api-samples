import asyncio
import time
from typing import List, Dict
from .models import Listing
from .parsers import ALL_PARSERS


class Aggregator:
    """
    Собирает объявления со всех источников, дедуплицирует и кэширует.
    Дедуп: по (нормализованный адрес/title, площадь, этаж) — одна и та же
    квартира часто постится сразу на 3-4 площадках.
    """
    def __init__(self, ttl_seconds: int = 900):
        self.ttl = ttl_seconds
        self._cache: List[Listing] = []
        self._fetched_at: float = 0

    async def get(self) -> List[Listing]:
        if self._cache and (time.time() - self._fetched_at) < self.ttl:
            return self._cache
        return await self.refresh()

    async def refresh(self) -> List[Listing]:
        results = await asyncio.gather(
            *[p.fetch() for p in ALL_PARSERS],
            return_exceptions=True,
        )
        merged: List[Listing] = []
        for r in results:
            if isinstance(r, Exception):
                # в проде — structured log + метрика ошибок по источнику
                continue
            merged.extend(r)

        self._cache = self._dedupe(merged)
        self._fetched_at = time.time()
        return self._cache

    @staticmethod
    def _dedupe(items: List[Listing]) -> List[Listing]:
        seen: Dict[tuple, Listing] = {}
        # приоритет источника: у кого чище карточка — тот остаётся
        priority = {"Домклик": 0, "Яндекс": 1, "Циан": 2, "Avito": 3}
        for it in items:
            key = (round(it.area), it.floor, it.floors, it.district, it.rooms)
            if key not in seen or priority[it.source] < priority[seen[key].source]:
                seen[key] = it
        return sorted(seen.values(), key=lambda x: x.price)
