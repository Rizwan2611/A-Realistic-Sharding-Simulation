# Day 1-2: System Failure Analysis

## Situation Overview
Our platform became popular because of a major cricket final. As a result:
- 50,000 users join in 5 minutes.
- A single channel starts receiving thousands of messages per second.
- 1 channel gets 80% of the traffic.

## Single Server Bottlenecks: What Fails First?
If the entire system runs on a single server, failure is imminent due to the following bottlenecks:

### 1. Memory Exhaustion (The Fastest Growing Data)
The fastest growing data is **messages** in memory (and corresponding connections/sockets for the 50,000 users). If we store messages in a single list or memory block as they arrive (like in our naive ChatServer setup), thousands of messages per second will rapidly degrade the application's available memory space until an Out of Memory (OOM) error occurs.

### 2. Connection and Thread Hotspots
To support 50,000 concurrent joins within a highly active channel, the server has to establish and maintain WebSocket (or HTTP) connections. A single server has a max limit on open file descriptors and available threads. We will likely hit a network bottleneck or run out of file descriptors before memory if standard OS settings aren't scaled.

### 3. CPU and Lock Contention
Since 80% of traffic goes to ONE channel, there will be massive contention on updating that channel's state. When a message is posted, it needs to be broadcast to all thousands of users viewing that channel. The single process trying to loop over 40,000 users (80% of 50k) to broadcast every single message will max out the CPU. 
