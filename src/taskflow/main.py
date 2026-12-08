"""TaskFlow API entry point.

Run locally:
    uvicorn taskflow.main:app --reload --app-dir src
"""


from fastapi import FastAPI

app = FastAPI()


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
