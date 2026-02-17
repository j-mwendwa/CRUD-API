# FastAPI CRUD API Development Guide

## Quick Start

1. **Setup virtual environment:**
```bash
python -m venv venv
source venv/bin/activate
```

2. **Install dependencies:**
```bash
bash dev.sh install
```

3. **Run development server:**
```bash
bash dev.sh run
```

Server will be available at `http://localhost:8000`

## Development Workflow

### Format Code
```bash
bash dev.sh format
```

### Lint Code
```bash
bash dev.sh lint
```

### Type Checking
```bash
bash dev.sh type-check
```

### Run Tests
```bash
bash dev.sh test
```

### Run All Checks
```bash
bash dev.sh all
```

## API Endpoints

### Items
- `POST /items` - Create item
- `GET /items` - List items
- `GET /items/{id}` - Get item by ID
- `PUT /items/{id}` - Update item
- `DELETE /items/{id}` - Delete item

### Health
- `GET /health` - Health check
- `GET /` - Root endpoint

### Documentation
- `GET /docs` - Swagger UI
- `GET /redoc` - ReDoc

## Project Structure

```
app/
├── api/              # API routes
├── core/             # Configuration and logging
├── crud/             # Database operations
├── db/               # Database setup
├── models/           # SQLAlchemy models
├── schemas/          # Pydantic schemas
├── services/         # Business logic
└── main.py           # Application factory

tests/               # Test suite
logs/                # Application logs
```

## Environment Variables

Create `.env` file:
```env
DATABASE_URL=sqlite:///./crud.db
API_TITLE=CRUD API
API_VERSION=1.0.0
DEBUG=False
HOST=0.0.0.0
PORT=8000
LOG_LEVEL=INFO
```

## Database

### SQLite (Default)
- Database file: `crud.db`
- URL: `sqlite:///./crud.db`

### PostgreSQL
Update `.env`:
```env
DATABASE_URL=postgresql://user:password@localhost/crud_db
```

## Testing

Run all tests:
```bash
bash dev.sh test
```

Run specific test:
```bash
pytest tests/test_items.py::test_create_item -v
```

View coverage report:
```bash
# Generate HTML report
bash dev.sh test
# Open htmlcov/index.html in browser
```

## Docker (Optional)

Create `Dockerfile`:
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

Build and run:
```bash
docker build -t crud-api .
docker run -p 8000:8000 crud-api
```

## Troubleshooting

### Import errors
Ensure you're in the virtual environment:
```bash
source venv/bin/activate
```

### Database errors
Reset database:
```bash
rm crud.db
```

### Port already in use
Use different port:
```bash
uvicorn app.main:app --reload --port 8001
```

## Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [SQLAlchemy Documentation](https://docs.sqlalchemy.org/)
- [Pydantic Documentation](https://docs.pydantic.dev/)
- [Uvicorn Documentation](https://www.uvicorn.org/)

