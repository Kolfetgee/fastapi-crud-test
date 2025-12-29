from fastapi import FastAPI
from app.routers import items

app = FastAPI(
    title="FastAPI CRUD Test",
    version="1.0.0"
)

app.include_router(items.router)


@app.get("/", tags=["Health"])
def health_check():
    return {"status": "ok"}
