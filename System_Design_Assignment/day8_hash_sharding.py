import hashlib
from day3_4_basic_system import Message
from day5_shards import ShardManager

class HashShardManager(ShardManager):
    def get_shard(self, key):
        h = int(hashlib.md5(str(key).encode()).hexdigest(), 16)
        return self.shards[h % len(self.shards)]

    def send_message(self, message):
        # We hash the message's unique pseudo-ID. By hashing a unique message ID 
        # (or a combination of user_id, channel_id, and time) rather than user/channel, 
        # writes are perfectly distributed across all shards evenly.
        # This solves the write hotspot problem, but makes reading harder.
        message_pseudo_id = f"{message.channel_id}_{message.user_id}_{id(message)}" 
        shard = self.get_shard(message_pseudo_id)
        shard.store(message)

def simulate_hash_sharding():
    manager = HashShardManager(3)
    print("--- Simulating Hash-Based Sharding (Message ID Key) ---")
    
    # Simulate the same viral channel traffic (5000 messages)
    for _ in range(5000):
        manager.send_message(Message(100, 42, "omg match is crazy!"))
        
    manager.stats()
    print("Observation: Load is distributed much more evenly despite the entire traffic hitting one channel.")
    print("Reasoning: We chose to hash on a generic compound message identifier. If we hashed channel_id, we'd still get hotspots.")

if __name__ == "__main__":
    simulate_hash_sharding()
