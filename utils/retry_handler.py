from tenacity import retry, stop_after_attempt, wait_exponential
import random

def agent_retry_decorator(func):
    @retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=2, max=10))
    def wrapper(*args, **kwargs):
        # Simulating intermittent failures for demonstration
        if random.random() < 0.2:
            print(f"  [Retry] Simulating failure for {func.__name__}...")
            raise Exception("Intermittent Agent Connection Error")
        return func(*args, **kwargs)
    return wrapper
