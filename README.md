# FastAPI-Practice-PermissionLogin
Main goal is use FastAPI to build a user login API with well design architecture.

# Start with uv
uv run fastapi --version
uv run fastapi dev app/main.py

# Router
routers understands https.
we usually put endpoint under it.
don't care about SQL.

# Services
services usually store business rules.
don't care about where the data come from.

# Repo
understands data access.

# Core of DI spirit
DI says:
Don't let the object create what it needs.

Instead:
Give the object what it needs.

# Dev use command
uv run fastapi dev app/main.py

uv run uvicorn app.main:app --reload --port 8001
# 