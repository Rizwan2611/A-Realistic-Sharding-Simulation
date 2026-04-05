from day3_4_basic_system import Message

class Shard:
    def __init__(self, shard_id):
        self.id = shard_id
        self.messages = []

    def store(self, message):
        self.messages.append(message)

class ShardManager:
    def __init__(self, num_shards):
        # Shards are independent, avoiding a global continuous storage
        self.shards = [Shard(i) for i in range(num_shards)]

    def send_message(self, message):
        # intentionally incomplete - routing strategy deferred to derived classes
        pass

    def stats(self):
        for shard in self.shards:
            print(f"Shard {shard.id}: {len(shard.messages)} messages")
