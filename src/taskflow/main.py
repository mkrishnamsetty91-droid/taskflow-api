"""TaskFlow API entry point.

Run locally:
    uvicorn taskflow.main:app --reload --app-dir src
"""


from fastapi import FastAPI

from taskflow.api.users import router as users_router

app = FastAPI()

app.include_router(users_router)

@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
