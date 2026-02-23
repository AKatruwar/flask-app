# Task Tracker API

A simple REST API for managing tasks, built with Flask.

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/` | API info |
| GET | `/tasks` | List all tasks |
| POST | `/tasks` | Create a task |
| PATCH | `/tasks/:id` | Update a task |
| GET | `/health` | Health check |

## Run Locally

```bash
pip install -r requirements.txt
python app.py
```

## Run with Docker

```bash
docker compose up --build
```

## Test

```bash
pip install pytest
pytest tests/ -v
```
