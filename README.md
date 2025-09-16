Task Manager API (Django + DRF)

Quick start

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

API Docs

- Swagger UI: `/api/docs/`
- ReDoc: `/api/redoc/`
- OpenAPI schema: `/api/schema/`

Auth

- Register: `POST /api/auth/register/` { username, email, password }
- JWT create: `POST /api/auth/jwt/create/` { username, password }
- JWT refresh: `POST /api/auth/jwt/refresh/` { refresh }

Include `Authorization: Bearer <access>` for protected endpoints.

Tasks Endpoints

- GET `/api/tasks/`
- POST `/api/tasks/`
- GET `/api/tasks/{id}/`
- PUT `/api/tasks/{id}/`
- DELETE `/api/tasks/{id}/`

Query params:

- `completed=true|false` filter by completion
- `page=` pagination

Tests

```bash
pytest --cov
```
