# Observability Notes

- **Logs**: structured JSON with `trace_id`, `level`, and `service`.
- **Metrics**: track RED (Rate, Errors, Duration) for every service boundary.
- **Traces**: propagate W3C `traceparent` headers across async queues and HTTP calls.
