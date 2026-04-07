# FastAPI Boilerplate

A clean, minimal, and reusable FastAPI boilerplate. .

## Features

📦 **Minimal Setup** - Simple, easy to understand structure
🔄 **Reusable** - Use as a template for multiple projects
📚 **Well-Organized** - Modular route structure
📝 **Pydantic Validation** - Type-safe request/response validation
🌐 **CORS Enabled** - Cross-origin requests ready
📖 **Auto Documentation** - Built-in Swagger UI

## Project Structure

```
.
├── main.py           # FastAPI app entry point
├── schemas.py        # Pydantic models
├── database.py       # Data storage (mock/modifiable)
├── routes/
│   ├── health.py     # Health check endpoints
│   └── users.py      # User endpoints (example)
├── requirements.txt  # Dependencies
└── README.md        # This file
```

## Installation

1. **Create virtual environment**
   ```bash
   python -m venv venv
   ```

2. **Activate it**
   - Windows: `venv\Scripts\activate`
   - macOS/Linux: `source venv/bin/activate`

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## Running

```bash
python main.py
```

API available at: `http://localhost:8000`
Docs at: `http://localhost:8000/docs`

## API Endpoints

### Health
- `GET /health` - Health check

### Users (Example)
- `GET /api/users` - List all users
- `GET /api/users/{user_id}` - Get user by ID
- `POST /api/users` - Create new user
- `PUT /api/users/{user_id}` - Update user
- `DELETE /api/users/{user_id}` - Delete user

## How to Use as Boilerplate

1. **Copy the project structure** to a new folder
2. **Rename "users" route** to your feature name
3. **Update schemas.py** with your data models
4. **Update database.py** to use real database when ready (SQLAlchemy, MongoDB, etc.)
5. **Create new routes** in `routes/` folder
6. **Import routes** in `main.py`

## Example: Adding a New Route

1. Create `routes/products.py`:
```python
from fastapi import APIRouter

router = APIRouter(prefix="/products", tags=["Products"])

@router.get("/")
def get_products():
    return {"products": []}
```

2. Import in `main.py`:
```python
from routes import products
app.include_router(products.router, prefix="/api")
```

## Next Steps

- Add database (SQLAlchemy, MongoDB, etc.)
- Add authentication (JWT, OAuth2)
- Add request logging
- Add error handling middleware
- Add data validation exceptions
- Add unit tests
- Deploy with Docker

---

