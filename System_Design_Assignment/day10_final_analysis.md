# Day 10: Final Analysis

## 1. Which shard failed first and why?
Under load, the shard that handled the viral event failed first. 
- In **User-Based Sharding**, the shard that handled the massive "influencer" was overloaded while the other shards were near idle.
- In **Channel-Based Sharding**, the shard that hosted the "cricket final" channel took 80% of the traffic and failed under the extreme spike, making this strategy highly susceptible to hotspots.

## 2. Which strategy looked good but failed under spike?
**Channel-Based Sharding** seemed highly logical at first. Since users typically fetch messages by channel, placing each channel in its own shard initially guarantees that a query goes to exactly one shard, preventing slow cross-shard queries.
**However**, it failed completely under the spike event (the cricket final). When one channel became extremely viral, the shard hosting that channel received 80% of all traffic, overloading it entirely while other shards sat idle. It failed to distribute the load.

## 3. What happens if shards increase from 3 to 10?
If we simply change the modulus (`num_shards`) from 3 to 10 in our hash-based or ID-based routing algorithms (e.g., `id % 3` becomes `id % 10`), **data consistency breaks** completely. 
Almost every user, channel, or hashed ID will map to a totally different shard than it did before. The system won't know where old messages live. This is why standard modulo hashing fails for dynamic scaling, and systems typically must use mechanisms like **Consistent Hashing**.

## 4. What breaks when one shard goes down?
When one shard goes down in a distributed but non-replicated layout:
- **Data Loss:** Any messages strictly routed to that shard are lost. Writes meant for that shard will fail.
- **Inconsistent Reads:** Cross-shard queries (e.g. fetching the last 10 messages of a channel scattered across all shards) will silently miss data from the down shard, leading to an incomplete chat history. Users will experience messages randomly disappearing.
