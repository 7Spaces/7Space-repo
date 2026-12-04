# API Design Checklist

- Use consistent error envelopes (`code`, `message`, `request_id`).
- Prefer cursor-based pagination for large, frequently updated datasets.
- Version breaking changes explicitly and document deprecation windows.
## Idempotency
- Accept an `Idempotency-Key` header on `POST` endpoints that trigger side effects.
## Rate Limit Headers
- Return `X-RateLimit-Remaining` and `Retry-After` on `429 Too Many Requests` responses.
