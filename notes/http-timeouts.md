# HTTP Timeouts & Retries

- Always set separate connect and read timeouts on outbound HTTP clients.
- Only retry idempotent operations (`GET`, `PUT`, `DELETE`, or requests with an idempotency key).
- Use exponential backoff with jitter to avoid synchronized retry storms.
