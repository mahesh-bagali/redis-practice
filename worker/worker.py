
import redis

redis_client = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True,
    socket_timeout=None,
    socket_connect_timeout=5
)

print("Worker started. Waiting for tasks...")

while True:
    result = redis_client.brpop("practice:tasks", timeout=0)

    task = result[1]

    print(f"Processing task: {task}")
    print(f"Task completed: {task}")
