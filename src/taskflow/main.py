"""TaskFlow API entry point.

Run locally:
    uvicorn taskflow.main:app --reload --app-dir src
"""


from fastapi import FastAPI

from taskflow.api.comments import router as comments_router
from taskflow.api.health import router as health_router
from taskflow.api.projects import router as projects_router
from taskflow.api.tasks import router as tasks_router
from taskflow.api.users import router as users_router

app = FastAPI()

app.include_router(users_router)
app.include_router(projects_router)
app.include_router(tasks_router)
app.include_router(comments_router)
app.include_router(health_router)
