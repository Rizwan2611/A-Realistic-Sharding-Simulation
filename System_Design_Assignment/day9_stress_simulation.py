import random
from day3_4_basic_system import Message
from day6_user_sharding import UserShardManager
from day7_channel_sharding import ChannelShardManager
from day8_hash_sharding import HashShardManager

def simulate(manager, num_users=1000, num_messages=5000, scenario="Normal"):
    print(f"\n--- [{manager.__class__.__name__}] Scenario: {scenario} ---")
    for _ in range(num_messages):
        user_id = random.randint(1, num_users)
        channel_id = random.randint(1, 50)

        if scenario == "Viral Event":
            # 80% to one channel (channel 999)
            if random.random() < 0.8:
                channel_id = 999
        elif scenario == "Extreme Spike":
            # 90% to one channel, simulating massive simultaneous burst
            if random.random() < 0.9:
                channel_id = 999
                
        msg = Message(user_id, channel_id, "hello")
        manager.send_message(msg)

    manager.stats()

def run_stress_test():
    for ManagerClass in [UserShardManager, ChannelShardManager, HashShardManager]:
        # Normal Day
        manager = ManagerClass(3)
        simulate(manager, num_messages=5000, scenario="Normal Day")
        
        # Viral Event
        manager = ManagerClass(3)
        simulate(manager, num_messages=15000, scenario="Viral Event")
        
        # Extreme Spike
        manager = ManagerClass(3)
        simulate(manager, num_messages=50000, scenario="Extreme Spike")

if __name__ == "__main__":
    run_stress_test()
