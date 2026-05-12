from abc import ABC, abstractmethod
from typing import List
from ..models import Listing


class BaseParser(ABC):
    """
    Единый интерфейс источника.

    Реальная реализация должна идти через ЛЕГАЛЬНЫЙ канал:
      - Avito:      партнёрский API (Avito for Business) или XML-автовыгрузка
      - Циан:       партнёрский фид / автозагрузка агентств
      - Домклик:    XML-фид для агентств недвижимости
      - Яндекс:     YRL XML-feed (feeds.yandex.ru/realty) - официальный формат
    Скрапинг публичных страниц нарушает ToS площадок и блокируется антиботами.
    """
    source_name: str = ""

    @abstractmethod
    async def fetch(self, city: str = "Сургут") -> List[Listing]:
        """Возвращает список нормализованных объявлений."""
        ...
