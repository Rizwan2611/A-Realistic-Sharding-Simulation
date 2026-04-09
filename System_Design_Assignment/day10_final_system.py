import hashlib
from day3_4_basic_system import Message
from day5_shards import ShardManager

class AdvancedShardManager(ShardManager):
    def get_shard(self, key):
        h = int(hashlib.md5(str(key).encode()).hexdigest(), 16)
        return self.shards[h % len(self.shards)]

    def send_message(self, message):
        # Using hash-based sharding for writes to prevent hotspots
        shard = self.get_shard(id(message))
        
        # Simulated failure check
        if hasattr(shard, 'is_down') and shard.is_down:
            print(f"Error: Shard {shard.id} is down! Message lost/rejected.")
            return
            
        shard.store(message)
        self.detect_hotspots()
        
    def detect_hotspots(self):
        # Print warning if one shard has >50% load
        total_messages = sum(len(s.messages) for s in self.shards)
        if total_messages < 100:
            return  # skip for low volume noise
            
        for shard in self.shards:
            if len(shard.messages) / total_messages > 0.5:
                # Add attribute to avoid printing same warning endlessly
                if not hasattr(shard, 'hotspot_warned'):
                    print(f"WARNING: Hotspot detected! Shard {shard.id} holds over 50% of overall traffic.")
                    shard.hotspot_warned = True

    def query_last_10_messages(self, channel_id):
        """Cross-Shard Query: Fetch last 10 messages of a channel"""
        results = []
        shards_checked = 0
        
        for shard in self.shards:
            if hasattr(shard, 'is_down') and shard.is_down:
                print(f"System Warning: Shard {shard.id} is down. Results will be incomplete!")
                continue
                
            shards_checked += 1
            # Filter messages by channel_id
            channel_msgs = [m for m in shard.messages if m.channel_id == channel_id]
            results.extend(channel_msgs)
        
        # Sort results by something like timestamp if it existed.
        # Since we use append, insertion order loosely reflects time,
        # but cross-shard sorting accurately requires timestamps.
        # Returning last 10 we collected.
        
        print(f"Cross-Shard Query Details: Cost us {shards_checked} shard reads. Efficiency matters.")
        return results[-10:]

def simulate_day_10():
    manager = AdvancedShardManager(3)
    
    print("\n--- Simulating Load & Hotspot Detection ---")
    # This loop injects 200 random messages, our hash distribution
    # should prevent a >50% hotspot unless we're very unlucky/small sample.
    for i in range(200):
        manager.send_message(Message(1, 42, f"hello {i}"))
        
    # To force a hotspot, let's inject manually into shard 2
    for i in range(500):
        manager.shards[2].store(Message(2, 42, "forcing hotspot"))
    manager.detect_hotspots()
    
    print("\n--- Simulating Cross-Shard Query ---")
    last_10 = manager.query_last_10_messages(42)
    print(f"Fetched {len(last_10)} final combined messages for channel 42")
    
    print("\n--- Simulating Node Failure ---")
    # Taking shard 0 offline permanently!
    manager.shards[0].is_down = True
    print(">> Node Shard 0 has been disabled!! <<")
    
    # Send some traffic
    for i in range(20):
        manager.send_message(Message(3, 42, "traffic while failure"))
        
    print("\nAttempting Cross-Shard Query after Node offline:")
    post_failure = manager.query_last_10_messages(42)
    
if __name__ == "__main__":
    simulate_day_10()
