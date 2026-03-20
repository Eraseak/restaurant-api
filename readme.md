# Restaurant REST API

REST API приложение на FastAPI с двумя связанными таблицами:
- Restaurant
- MenuItem

## Технологии
- FastAPI
- SQLAlchemy
- PostgreSQL
- Alembic
- Uvicorn

## Архитектура
- api
- business_logic
- data_access

## Запуск

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python -m alembic upgrade head
python -m app.db.seed
python -m uvicorn app.main:app --reload