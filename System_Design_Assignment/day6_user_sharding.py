from day3_4_basic_system import Message
from day5_shards import ShardManager

class UserShardManager(ShardManager):
    def get_shard(self, user_id):
        return self.shards[user_id % len(self.shards)]

    def send_message(self, message):
        shard = self.get_shard(message.user_id)
        shard.store(message)

def simulate_influencer():
    manager = UserShardManager(3)
    print("--- Simulating User-Based Sharding (Influencer Problem) ---")
    
    # normal users
    for user_id in range(1, 100):
        for _ in range(10):
            manager.send_message(Message(user_id, 1, "hello"))
            
    # Influencer user (user_id = 999) sends 5000 messages
    for _ in range(5000):
        manager.send_message(Message(999, 1, "hello guys"))
    
    manager.stats()
    print("Observation: The shard serving the influencer becomes completely overloaded, creating massive load imbalance.")

if __name__ == "__main__":
    simulate_influencer()
