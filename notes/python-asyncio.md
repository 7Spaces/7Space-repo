# Python Asyncio Notes

- Never call blocking I/O (`time.sleep`, `requests.get`) inside an `async def` coroutine.
- Use `asyncio.TaskGroup` (Python 3.11+) for structured concurrency.
- Bound concurrency with `asyncio.Semaphore` when fanning out network calls.
## Cancellation
- Always re-raise `asyncio.CancelledError` after cleanup.
