from day3_4_basic_system import Message
from day5_shards import ShardManager

class ChannelShardManager(ShardManager):
    def get_shard(self, channel_id):
        return self.shards[channel_id % len(self.shards)]

    def send_message(self, message):
        shard = self.get_shard(message.channel_id)
        shard.store(message)

def simulate_viral_channel():
    manager = ChannelShardManager(3)
    print("--- Simulating Channel-Based Sharding (Viral Event Problem) ---")
    
    # normal quiet channels
    for channel_id in range(1, 10):
        for user_id in range(50):
            manager.send_message(Message(user_id, channel_id, "hello"))
            
    # Viral channel (channel_id = 42) gets 5000 messages during a spike
    for _ in range(5000):
        manager.send_message(Message(100, 42, "omg match is crazy!"))
        
    manager.stats()
    print("Observation: The shard hosting the viral channel takes almost all the traffic and becomes a hotspot, while others sit idle.")

if __name__ == "__main__":
    simulate_viral_channel()
