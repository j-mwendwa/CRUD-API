.PHONY: help install format lint type-check test run dev all clean

help:
	@echo "Available commands:"
	@echo "  make install      Install dependencies"
	@echo "  make format       Format code"
	@echo "  make lint         Lint code"
	@echo "  make type-check   Type check code"
	@echo "  make test         Run tests"
	@echo "  make run          Run development server"
	@echo "  make dev          Run all development checks"
	@echo "  make clean        Clean up generated files"

install:
	pip install -r requirements-dev.txt

format:
	black app tests
	isort app tests

lint:
	flake8 app tests
	pylint app

type-check:
	mypy app

test:
	pytest -v --cov=app --cov-report=html

run:
	uvicorn app.main:app --reload

dev: format lint type-check test

clean:
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	rm -rf .pytest_cache
	rm -rf htmlcov
	rm -rf .coverage
	rm -rf .mypy_cache
	rm -rf dist build *.egg-info
