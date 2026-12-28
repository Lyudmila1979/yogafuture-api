# YogaFuture Nutrition & Asana REST API

Персональный бэкенд-сервис для трекинга дневной калорийности, прогресса веса и умного подбора рациона (из 30-дневного йога-меню) и комплекса асан с учетом антропометрии, целей и противопоказаний пользователя.

Разработан в качестве отдельного API-модуля и интегрирован в продакшн на платформе [yogafuture.ru](https://yogafuture.ru).

## Живое демо и связанные проекты

* **Работающий сервис в продакшне:** [yogafuture.ru/tracker](https://yogafuture.ru)
* **Frontend (клиентская часть и интерфейс трекера):** [Lyudmila1979/yogafuture-site](https://github.com/Lyudmila1979/yogafuture-site)

## Стек технологий

* **Backend:** Python 3.14, Flask (Application Factory, Blueprints)
* **База данных и ORM:** SQLAlchemy, Flask-Migrate (Alembic), SQLite / PostgreSQL
* **Аутентификация:** JWT (Flask-JWT-Extended), хеширование паролей (Werkzeug)
* **Документация и тестирование:** Swagger UI (Flasgger), Pytest
* **Деплой и сервер:** Linux, Apache CGI / WSGI, Virtualenv

## Архитектура проекта

Проект разделен на слои (`API Controllers` -> `Services` -> `Models`):

* `app/api/` — REST-эндпоинты (регистрация, профиль, дневник калорий, выдача рекомендаций).
* `app/services/calculator.py` — расчет BMR, TDEE и КБЖУ по формуле Миффлина — Сан Жеора с безопасным порогом калорийности.
* `app/services/recommender.py` — алгоритм подбора блюд под остаток дневных калорий и фильтрация асан по целям и медицинским ограничениям.
* `app/models.py` — реляционная схема БД (`User`, `DailyLog`, `Meal`, `Asana`).

## Документация API (Swagger UI)

![Swagger UI](docs/swagger.png)

## Быстрый запуск локально

1. Клонируйте репозиторий и создайте виртуальное окружение:
   ```bash
   python -m venv venv
   .\venv\Scripts\activate
   pip install -r requirements.txt
   ```
2. Скопируйте `.env.example` в `.env` и задайте секретные ключи.
3. Примените миграции и наполните базу тестовыми данными:
   ```bash
   flask --app run db upgrade
   python seed.py
   ```
4. Запустите сервер:
   ```bash
   python run.py
   ```
5. Интерактивная документация Swagger UI доступна по адресу: `http://127.0.0.1:5000/apidocs/`

## Запуск автотестов

```bash
pytest
```
