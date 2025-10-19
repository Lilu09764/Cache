import os
import redis

REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
REDIS_PORT = int(os.getenv("REDIS_PORT", 6379))

r = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, decode_responses=True)

def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

def cache_decorator(func):
    def wrapper(n):
        cached = r.get(str(n))
        if cached is not None:
            print(f"cache hit: {n}")
            return int(cached)
        result = func(n)
        r.set(str(n), str(result), ex=30)
        return result
    return wrapper

@cache_decorator
def fibonacci(n):
    return fib(n)

if __name__ == "__main__":
    for i in range(1, 35):
        print(f"F({i}) = {fibonacci(i)}")
