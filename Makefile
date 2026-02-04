.PHONY: install dev lint format test run docs docker-build

install:
	python -m pip install --upgrade pip
	pip install -r requirements.txt -r requirements-dev.txt

dev:
	pip install -r requirements.txt -r requirements-dev.txt

lint:
	ruff check .

format:
	ruff format .

test:
	pytest

run:
	uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

docs:
	python scripts/gen_openapi.py


docker-build:
	docker build -t fastapi-cicd-demo:local .
