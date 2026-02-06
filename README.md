# Test Task #6 — Simple REST API (Django + DRF + PostgreSQL)

## Stack
- Python 3.12
- Django
- Django REST Framework
- PostgreSQL

## Implemented functionality

Entity: **Task**
- `id` (auto)
- `title` (required)
- `status` (`active` / `done`)
- `created_at` (auto)

API endpoints:
- `POST /api/tasks/` — create task
- `GET /api/tasks/` — list all tasks
- `GET /api/tasks/<id>/` — get task by id
- `PATCH /api/tasks/<id>/` — update task (extra)
- `DELETE /api/tasks/<id>/` — delete task (extra)

Validation:
- `title` must not be empty
- `status` must be one of: `active`, `done`

---

## Database schema (logical)

| Column      | Type                     | Constraints                         |
|------------|--------------------------|-------------------------------------|
| id         | BIGINT                   | PRIMARY KEY, AUTO INCREMENT         |
| title      | VARCHAR(255)             | NOT NULL                            |
| status     | VARCHAR(10)              | NOT NULL (`active` / `done`)        |
| created_at | TIMESTAMP WITH TIME ZONE | NOT NULL, set automatically         |


---

## Setup & Run

### 1) Create virtual environment
```bash
python3 -m venv venv
source venv/bin/activate
```

### 2) Install dependencies
```bash
pip install -r requirements.txt
```

### 3) Configure `.env`
Create `.env` in project root:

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

### 4) Apply migrations
```bash
python manage.py migrate
```

### 5) Run server
```bash
python manage.py runserver
```

API base URL:  
`http://127.0.0.1:8000/api/tasks/`

---

## Example requests

### Create
```bash
curl -X POST http://127.0.0.1:8000/api/tasks/ \
  -H "Content-Type: application/json" \
  -d '{"title":"First task","status":"active"}'
```

### Get list
```bash
curl http://127.0.0.1:8000/api/tasks/
```

### Get by id
```bash
curl http://127.0.0.1:8000/api/tasks/1/
```

### Update
```bash
curl -X PATCH http://127.0.0.1:8000/api/tasks/1/ \
  -H "Content-Type: application/json" \
  -d '{"status":"done"}'
```

### Delete
```bash
curl -X DELETE http://127.0.0.1:8000/api/tasks/1/
```

---

## Tests

Run:
```bash
python manage.py test
```

Implemented API tests:
- create task
- create task validation (empty title)
- get task list
- get task by id
- patch status
- delete task
