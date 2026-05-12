class MockRedis:
    def __init__(self):
        self.store = {}
    def set(self, key, value):
        self.store[key] = value
        print(f"  [Redis] Memory Persisted: {key}")
    def get(self, key):
        return self.store.get(key)

class MockKafka:
    def emit(self, topic, message):
        print(f"  [Kafka] Event Published to {topic}: {message[:50]}...")

# Global instances
memory = MockRedis()
event_bus = MockKafka()
