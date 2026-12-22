# Inventory Management System

A full-stack product inventory app. A **FastAPI + PostgreSQL** backend exposes a REST API, and a **React** frontend lets you add, edit, delete, search and sort products.

<img width="1916" height="944" alt="image" src="https://github.com/user-attachments/assets/5223e43d-a221-4e60-9415-635e1b310392" />

## Features

- Create, read, update and delete products (full CRUD)
- Live search by id, name or description
- Click-to-sort columns (ID, Name, Price, Quantity)
- Seeds the database with 5 sample products on first run
- Dark glass UI with animations, built with plain CSS

## Tech stack

| Layer    | Technology                                   |
| -------- | -------------------------------------------- |
| Frontend | React 18, Axios, Create React App            |
| Backend  | FastAPI, Uvicorn, Pydantic                   |
| Database | PostgreSQL via SQLAlchemy (`pg8000` driver)  |

## Project structure

```
FastAPI_ProductManagement/
├── main.py               # FastAPI app: routes, CORS, DB seeding
├── models.py             # Pydantic model (request/response validation)
├── database_models.py    # SQLAlchemy model (the `product` table)
├── database_config.py    # DB URL, engine and session factory
├── package.json          # Frontend dependencies and scripts
├── public/               # Static files for React
└── src/
    ├── App.js            # Main UI: form, search, sortable table
    ├── App.css           # Main styles, animations, background
    ├── TaglineSection.js # Tagline card
    ├── TaglineSection.css
    ├── index.js
    └── index.css
```

## Prerequisites

- Python 3.10+
- Node.js 18+ and npm
- A running PostgreSQL server with an empty database (the app creates the table itself)

## Setup

### 1. Database

Create a database in PostgreSQL, for example `Myprojects`, then set the connection URL in [database_config.py](database_config.py):

```python
db_url = "postgresql+pg8000://<user>:<password>@localhost:5432/<database>"
```

> Don't commit real credentials. Prefer reading the URL from an environment variable, for example `os.getenv("DATABASE_URL", ...)`.

### 2. Backend

```powershell
python -m venv MyVirtualEnv
.\MyVirtualEnv\Scripts\Activate.ps1
python -m pip install fastapi "uvicorn[standard]" sqlalchemy pg8000
python -m uvicorn main:app --reload
```

The API runs at http://127.0.0.1:8000 and interactive docs are at http://127.0.0.1:8000/docs.

On startup the app creates the `product` table and, if the table is empty, inserts 5 sample products.

### 3. Frontend

In a second terminal:

```powershell
npm install
npm start
```

The app opens at http://localhost:3000. The backend allows requests from that origin (CORS).

## API reference

Base URL: `http://127.0.0.1:8000`

| Method | Endpoint          | Description                      |
| ------ | ----------------- | -------------------------------- |
| GET    | `/`               | Welcome message                  |
| GET    | `/products`       | List all products                |
| GET    | `/products/{id}`  | Get one product by id            |
| POST   | `/products`       | Create a product                 |
| PUT    | `/products/{id}`  | Update an existing product       |
| DELETE | `/products/{id}`  | Delete a product                 |

### Product object

```json
{
  "id": 1,
  "name": "Laptop",
  "description": "A high-performance laptop",
  "price": 1200.0,
  "quantity": 10
}
```

`GET /products/{id}`, `PUT` and `DELETE` return the text `"Product not found"` when the id doesn't exist.

## Troubleshooting

- **`ModuleNotFoundError: No module named 'psycopg'`**: the URL scheme and the installed driver don't match. Use `postgresql+pg8000://` with `pg8000` installed, or install `psycopg[binary]` for `postgresql+psycopg://`.
- **`An Application Control policy has blocked this file`** (Windows): Smart App Control is blocking a compiled driver DLL. Use the pure-Python `pg8000` driver.
- **Table is empty in pgAdmin**: make sure `init_db()` runs (it is called in [main.py](main.py)) and refresh the `product` table.
- **Frontend shows "Failed to fetch products"**: check that the backend is running on port 8000.

## Ideas for next steps

- Return proper `404` responses with `HTTPException` instead of plain strings
- Move the database URL into a `.env` file
- Add a `requirements.txt` and a `.gitignore` (`MyVirtualEnv/`, `node_modules/`, `__pycache__/`)
- Product images and low-stock highlighting in the UI
