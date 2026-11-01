# Tasks REST API

<p align="center">
  Небольшой REST API для создания и управления задачами.
</p>

<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white">
  <img alt="Django" src="https://img.shields.io/badge/Django-092E20?logo=django&logoColor=white">
  <img alt="DRF" src="https://img.shields.io/badge/API-Django%20REST%20Framework-A30000">
  <img alt="PostgreSQL" src="https://img.shields.io/badge/Database-PostgreSQL-4169E1?logo=postgresql&logoColor=white">
</p>

API работает с задачами: заголовок, статус **active/done** и время создания. Для заголовка и статуса предусмотрена валидация.

## Маршруты

| Метод | Путь | Действие |
|---|---|---|
| POST | **/api/tasks/** | Создать задачу |
| GET | **/api/tasks/** | Получить список |
| GET | **/api/tasks/{id}/** | Получить задачу |
| PATCH | **/api/tasks/{id}/** | Изменить задачу |
| DELETE | **/api/tasks/{id}/** | Удалить задачу |

## Локальный запуск

Нужны Python 3.12, PostgreSQL и зависимости из **requirements.txt**.

~~~bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
~~~

Создайте локальный **.env** с параметрами подключения к PostgreSQL и Django, затем выполните миграции и запустите сервер:

~~~bash
python manage.py migrate
python manage.py runserver
~~~

Базовый адрес API: **http://127.0.0.1:8000/api/tasks/**. Подробная схема, примеры запросов и таблица данных описаны в исходниках проекта.