# SportRent — итоговый учебный проект

Проект продолжает исходную реализацию FastAPI + MongoDB + Beanie. Добавлены Jinja2-страницы, API для каталога/аренд/штрафов, тесты, Dockerfile и docker-compose.

## Запуск локально (Windows PowerShell)
1. Установить Python 3.11+ и MongoDB либо запустить контейнеры через Docker Desktop.
2. Создать окружение: `py -m venv .venv`
3. Активировать: `.\.venv\Scripts\Activate.ps1`
4. Установить зависимости: `pip install -r requirements.txt`
5. Скопировать `.env.example` в `.env`, указать `DATABASE_URL=mongodb://localhost:27017/sport_rental`.
6. Запустить MongoDB.
7. Запустить приложение: `uvicorn app.main:app --reload --host 127.0.0.1 --port 8000`.
8. Открыть сайт `http://127.0.0.1:8000`, Swagger `http://127.0.0.1:8000/docs`.

## Запуск через Docker
`docker compose up --build` — сайт будет доступен на `http://localhost:8000`, Swagger — `/docs`.

## Основные API endpoints
- `GET/POST /api/items/` — список и добавление инвентаря.
- `GET/PATCH/DELETE /api/items/{item_id}` — карточка, изменение, удаление.
- `GET/POST /api/rentals/` — список и оформление аренды.
- `PATCH /api/rentals/{rental_id}/return` — регистрация возврата.
- `GET/POST /api/fines/` — список и начисление штрафов.
- `PATCH /api/fines/{fine_id}/pay` — оплата штрафа.
- `GET /health` — состояние API.

## Страницы Jinja2
`/` каталог, `/rentals` мои аренды, `/fines` штрафы, `/admin` панель инвентаря.

## Тесты
`pytest -q`. Текущие автоматические тесты проверяют health-check, OpenAPI-схему и наличие основных HTML-маршрутов. Интеграционные операции с MongoDB следует дополнительно проверить после запуска контейнеров.

## Ограничения учебного прототипа
В интерфейсе показаны страницы чтения данных; оформление аренды и оплата демонстрируются через Swagger. Полноценная авторизация, платёжный шлюз, конкурентная блокировка инвентаря и проверка пересечения периодов аренды требуют отдельной реализации.
