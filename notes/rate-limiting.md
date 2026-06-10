# Rate Limiting Algorithms

- **Token Bucket**: allows controlled bursts up to bucket capacity.
- **Sliding Window**: avoids boundary spikes of fixed-window counters.
- **Leaky Bucket**: smooths output rate at a constant pace.
## Distributed Limits
- Use Redis Lua scripts to make read-check-increment atomic.
