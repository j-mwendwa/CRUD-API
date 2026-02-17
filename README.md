# CRUD API

A professional FastAPI-based CRUD API with comprehensive project structure, database integration, and testing.

## Features

- ✅ FastAPI with async support
- ✅ SQLAlchemy ORM with SQLite/PostgreSQL support
- ✅ Pydantic data validation
- ✅ Database migrations with Alembic
- ✅ Comprehensive test suite
- ✅ Environment configuration
- ✅ Professional project structure

## Project Structure

```
crud/
├── app/
│   ├── api/
│   │   ├── __init__.py
│   │   └── routes/
│   │       ├── __init__.py
│   │       └── items.py
│   ├── core/
│   │   ├── __init__.py
│   │   ├── config.py
│   │   └── logger.py
│   ├── db/
│   │   ├── __init__.py
│   │   ├── database.py
│   │   └── base.py
│   ├── models/
│   │   ├── __init__.py
│   │   └── item.py
│   ├── schemas/
│   │   ├── __init__.py
│   │   └── item.py
│   ├── crud/
│   │   ├── __init__.py
│   │   └── item.py
│   ├── services/
│   │   ├── __init__.py
│   │   └── item_service.py
│   └── main.py
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   └── test_items.py
├── logs/
├── .env.example
├── .gitignore
├── requirements.txt
├── requirements-dev.txt
├── pyproject.toml
└── README.md
```

## Installation

1. Clone the repository
2. Create and activate virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements-dev.txt
```

4. Copy environment file:
```bash
cp .env.example .env
```

## Running the Application

```bash
uvicorn app.main:app --reload
```

Access the API at `http://localhost:8000`
API documentation: `http://localhost:8000/docs`

## Running Tests

```bash
pytest
pytest --cov  # With coverage report
```

## Database Setup

To initialize the database:
```bash
python -m app.db.database
```

## Code Quality

Format code:
```bash
black app tests
isort app tests
```

Lint:
```bash
flake8 app tests
pylint app
```

Type checking:
```bash
mypy app
```

## License

MIT
