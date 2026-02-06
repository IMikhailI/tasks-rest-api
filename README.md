# Тестовое задание №6 — Простой REST API (Django + DRF + PostgreSQL)

## Стек технологий
- Python 3.12
- Django
- Django REST Framework
- PostgreSQL

## Реализованная функциональность

Сущность: **Task**
- `id` (авто)
- `title` (обязательное)
- `status` (`active` / `done`)
- `created_at` (авто)

API-эндпоинты:
- `POST /api/tasks/` — создать задачу
- `GET /api/tasks/` — получить список задач
- `GET /api/tasks/<id>/` — получить задачу по id
- `PATCH /api/tasks/<id>/` — обновить задачу (дополнительно)
- `DELETE /api/tasks/<id>/` — удалить задачу (дополнительно)

Валидация:
- `title` не должен быть пустым
- `status` должен быть одним из: `active`, `done`

---

## Схема базы данных (логическая)

| Колонка     | Тип                      | Ограничения                         |
|------------|--------------------------|-------------------------------------|
| id         | BIGINT                   | PRIMARY KEY, AUTO INCREMENT         |
| title      | VARCHAR(255)             | NOT NULL                            |
| status     | VARCHAR(10)              | NOT NULL (`active` / `done`)        |
| created_at | TIMESTAMP WITH TIME ZONE | NOT NULL, задаётся автоматически    |

---

## Установка и запуск

### 1) Создать виртуальное окружение
```bash
python3 -m venv venv
source venv/bin/activate
```

### 2) Установить зависимости
```bash
pip install -r requirements.txt
```

### 3) Настроить `.env`
Создай файл `.env` в корне проекта:

```env
SECRET_KEY=django-insecure-change-me
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost

DB_NAME=test_task_db
DB_USER=test_task_user
DB_PASSWORD=test_task_pass_123
DB_HOST=127.0.0.1
DB_PORT=5432
```

### 4) Применить миграции
```bash
python manage.py migrate
```

### 5) Запустить сервер
```bash
python manage.py runserver
```

Базовый URL API:  
`http://127.0.0.1:8000/api/tasks/`

---

## Примеры запросов

### Создание
```bash
curl -X POST http://127.0.0.1:8000/api/tasks/ \
  -H "Content-Type: application/json" \
  -d '{"title":"First task","status":"active"}'
```

### Получить список
```bash
curl http://127.0.0.1:8000/api/tasks/
```

### Получить по id
```bash
curl http://127.0.0.1:8000/api/tasks/1/
```

### Обновление
```bash
curl -X PATCH http://127.0.0.1:8000/api/tasks/1/ \
  -H "Content-Type: application/json" \
  -d '{"status":"done"}'
```

### Удаление
```bash
curl -X DELETE http://127.0.0.1:8000/api/tasks/1/
```

---

## Тесты

Запуск:
```bash
python manage.py test
```

Реализованные API-тесты:
- создание задачи
- валидация при создании (пустой title)
- получение списка задач
- получение задачи по id
- обновление статуса
- удаление задачи
