import time
import sys

class Message:
    def __init__(self, user_id, channel_id, content):
        self.user_id = user_id
        self.channel_id = channel_id
        self.content = content

class ChatServer:
    def __init__(self):
        self.messages = []
    
    def send_message(self, message):
        self.messages.append(message)

    def stats(self):
        print("Total messages:", len(self.messages))
        print("Memory size (bytes) of messages list:", sys.getsizeof(self.messages))

def simulate_basic_system():
    server = ChatServer()
    
    print("--- Simulating 10 users ---")
    start = time.time()
    for i in range(10):
        # 10 messages each
        for j in range(10):
            server.send_message(Message(i, 1, "hello"))
    print(f"Time taken: {time.time() - start:.5f}s")
    server.stats()
    
    print("\n--- Simulating 10,000 users (1,000,000 messages) ---")
    start = time.time()
    for i in range(10000):
        for j in range(100):
            server.send_message(Message(i, 1, "hello"))
    print(f"Time taken: {time.time() - start:.5f}s")
    server.stats()
    print("Observation: The memory required grows endlessly and all load is on a single object/server.")

if __name__ == "__main__":
    simulate_basic_system()
