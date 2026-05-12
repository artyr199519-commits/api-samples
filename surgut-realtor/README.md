# Этажи.Сургут — лендинг риелтора + агрегатор объявлений

Сайт под ключ в стиле чёрно-красного минимализма. Backend собирает объявления со всех площадок (Avito, Циан, Домклик, Яндекс Недвижимость), дедуплицирует и отдаёт на фронт.

## Структура

```
surgut-realtor/
├── frontend/         статика: index.html + styles.css + script.js
└── backend/          FastAPI + парсеры источников
    ├── main.py
    ├── aggregator.py
    ├── models.py
    ├── parsers/      avito / cian / domclick / yandex
    └── requirements.txt
```

## Запуск

### Фронт отдельно (без backend)
Открой `frontend/index.html` в браузере — сайт работает на fallback-данных.

### Full-stack локально
```bash
cd surgut-realtor
pip install -r backend/requirements.txt
uvicorn backend.main:app --reload --port 8000
```
Открой http://localhost:8000 — FastAPI раздаёт и фронт, и API.

## Эндпоинты

- `GET  /listings` — все объявления (JSON), кэш 15 мин
- `POST /refresh` — принудительно обновить кэш
- `POST /lead` — приём заявки с формы

## Про "парсинг всех платформ" — важно

Скрапинг HTML у Avito / Циан / Домклик нарушает их ToS и технически блокируется (Qrator, JS-челленджи, fingerprinting). Легальный и стабильный путь:

| Источник | Канал получения данных |
|---|---|
| **Avito** | [Avito API](https://developers.avito.ru/) (OAuth client_credentials) либо XML-автовыгрузка для агентств |
| **Циан** | Партнёрский XML-feed для агентств (кабинет агентства) |
| **Домклик** | XML-фид в кабинете агентства |
| **Яндекс Недвижимость** | Официальный [YRL XML-feed](https://yandex.ru/support/realty/requirements/requirements-data.html) |

В коде каждого парсера в `parsers/*.py` это описано в docstring. Сейчас они возвращают моковые карточки по Сургуту — интерфейс готов, останется заменить тело `fetch()` на реальный вызов после подключения.

## Что ещё докрутить под продакшн

- Интеграция заявок с CRM (amoCRM / Bitrix24) или Telegram-ботом
- Планировщик обновления кэша (APScheduler / cron)
- БД вместо in-memory кэша (Postgres + SQLAlchemy)
- Полная карточка объекта: фото-галерея, карта, история цены
- SEO: мета-теги по микрорайонам, sitemap, schema.org/Apartment
- Аналитика: Яндекс.Метрика + цели на форму
