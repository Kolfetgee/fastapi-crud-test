# FastAPI CRUD Test

Simple CRUD API built with FastAPI and Pydantic.

## Features
- Create, read, update and delete items
- In-memory data storage
- Request validation with Pydantic
- Automatic API documentation (Swagger)

## Requirements
- Python 3.10+
- pip

## Installation

Clone the repository:

```bash 
git clone https://github.com/Kolfetgee/fastapi-crud-test.git
```

```bash 
cd fastapi-crud-test
```

## Create virtual environment:
```bash 
python -m venv .venv
```

## Activate virtual environment:
# Windows:
```bash 
.venv\Scripts\activate
```

# Linux / macOS:
```bash 
source .venv/bin/activate
```

## Install dependencies:
```bash 
pip install -r requirements.txt
```

## Run application
```bash 
uvicorn app.main:app --reload
```
## Application will be available at:

- http://127.0.0.1:8000

- Swagger UI: http://127.0.0.1:8000/docs

## API Endpoints

GET /items — get list of items

GET /items/{id} — get item by id

POST /items — create new item

PUT /items/{id} — update item

DELETE /items/{id} — delete item


## Notes

Data is stored in memory and will be lost after server restart.