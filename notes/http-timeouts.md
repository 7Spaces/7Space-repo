# HTTP Timeouts & Retries

- Always set separate connect and read timeouts on outbound HTTP clients.
- Only retry idempotent operations (`GET`, `PUT`, `DELETE`, or requests with an idempotency key).
- Use exponential backoff with jitter to avoid synchronized retry storms.
## Circuit Breakers
- Fail fast when downstream error rates cross a threshold to protect worker pools.
