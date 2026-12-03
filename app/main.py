
from fastapi import FastAPI
import redis

app = FastAPI()

redis_client = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)


@app.get("/")
def home():
    return {"message": "Redis Message Queue API"}


@app.post("/send-task")
def send_task(task: str):
    redis_client.lpush("practice:tasks", task)

    return {
        "message": "Task added to queue",
        "task": task
    }
