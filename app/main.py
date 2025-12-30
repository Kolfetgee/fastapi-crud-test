from fastapi import FastAPI
from app.routers import items

app = FastAPI(
    title="FastAPI CRUD Test",
    description="Simple CRUD API built with FastAPI and Pydantic",
    version="1.0.0"
)

app.include_router(items.router)


@app.get(
    "/",
    tags=["Health"],
    summary="Health check",
    description="Simple endpoint to verify that the API is running"
)
def health_check():
    return {"status": "ok"}
