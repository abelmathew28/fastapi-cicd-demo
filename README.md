# FastAPI CI/CD Demo

Recruiter-friendly FastAPI project that demonstrates:
- Linting, formatting, type checks, and tests in CI
- Docker image builds pushed to GHCR
- OpenAPI docs published to GitHub Pages

## Local Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt -r requirements-dev.txt
```

Run the API:

```bash
uvicorn app.main:app --reload
```

Open:
- API docs: `http://127.0.0.1:8000/docs`
- Health: `http://127.0.0.1:8000/health`

## Tests and Quality

```bash
ruff check .
ruff format --check .
mypy app tests
pytest
```

## GitHub Pages UI + Docs

```bash
python scripts/gen_openapi.py
```

The UI and docs are served from `docs/` via GitHub Pages.
In the repository settings, set Pages source to **GitHub Actions**.

## Docker

```bash
docker build -t fastapi-cicd-demo:local .
docker run -p 8000:8000 fastapi-cicd-demo:local
```

## CI/CD Overview

- **CI**: `.github/workflows/ci.yml` runs lint, format checks, mypy, and pytest.
- **Docs**: `.github/workflows/pages.yml` builds OpenAPI and deploys `docs/` to GitHub Pages.
- **Docker**: `.github/workflows/docker.yml` builds and pushes `ghcr.io/<owner>/<repo>` on `main`.
