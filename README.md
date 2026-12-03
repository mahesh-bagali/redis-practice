# Redis Practice

Hands-on Redis practice using Python, FastAPI, and Docker.

## Topics Covered
- Redis Fundamentals
- API Caching
- Rate Limiting
- Message Queues (Producer, Queue, Consumer)

## Tech Stack
- Python
- FastAPI
- Redis
- Docker
- Docker Compose

## Run Locally

```bash
docker compose up -d
pip install -r requirements.txt
python worker/worker.py
```

In another terminal:

```bash
python -m uvicorn app.main:app --reload --port 8003
```

API Documentation: `http://127.0.0.1:8003/docs`

## Purpose

Created for hands-on practice of Redis concepts in Python backend development.