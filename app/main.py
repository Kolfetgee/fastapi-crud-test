from fastapi import FastAPI

app = FastAPI(title="FastAPI CRUD Test")

@app.get("/", tags=["Health"])
def health_check():
    return {"status": "ok"}
