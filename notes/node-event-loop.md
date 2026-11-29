# Node.js Event Loop

- Microtasks (`Promise.then`, `queueMicrotask`) drain completely between phases.
- Avoid heavy synchronous CPU work on the main thread; offload to `worker_threads`.
## Streams
- Prefer `stream.pipeline` over `.pipe()` so errors and backpressure propagate cleanly.
## Graceful Shutdown
- Handle `SIGTERM` and `SIGINT`: stop accepting new connections, drain in-flight requests, and close DB pools.
