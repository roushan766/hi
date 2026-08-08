class MockQueueClient:
    def publish(self, queue: str, payload: dict):
        print(f"\n[Mock Queue] Published to {queue}: {payload}\n")

class QueueClient(MockQueueClient):
    pass