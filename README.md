# FastAPI CRUD · inventory items

An in-memory API for practicing validation and partial updates. Use one worker.
Restarting the process clears all items. There is no authentication or persistent storage.

## Local run

From the repository root, activate a Python 3.11+ virtual environment and run

```bash
python -m pip install -r requirements-dev.txt
python -m unittest discover -s tests -v
python -m uvicorn app.main:app
```

Open [Swagger UI](http://127.0.0.1:8000/docs). The Dockerfile uses the smaller runtime dependency list.

## Try a rejected update

1. Send `POST /items/` with `{"name":"Meter","price":12}`. Expect 201 and a generated ID.
2. Send `PUT /items/{id}` with `{"price":null}`. Expect 422. Read the item with GET and verify its original price.
3. Send `{"is_active":false,"description":null}` to the same PUT route. Omitted fields keep their values. Only the description can be cleared.
4. Check `GET /items/?is_active=false&offset=0&limit=10`, then `DELETE /items/{id}`. Expect 204 followed by 404 on GET.
