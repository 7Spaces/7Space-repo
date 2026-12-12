# 7Space-repo

Personal engineering toolkit, algorithm practice, and technical notes.

## Structure

- `pykit/` — lightweight Python utilities (retry, cache, config, validation, etc.)
- `tskit/` — TypeScript utilities for Node.js services & scripts
- `algo/` — data structures & algorithm solutions with test cases
- `notes/` — engineering notes on backend, TypeScript, Python, and infra
- `scripts/` — standalone CLI helpers

## Running Tests

```bash
pytest
npm test
```
## Scripts

- `scripts/log_analyzer.py` — count log levels in service logs
- `scripts/env_diff.py` — diff keys between two `.env` files
- `scripts/port_check.py` — quick TCP port reachability check
- `scripts/json_fmt.py` — sort keys and format JSON files
- `scripts/line_count.py` — count lines of code by extension
## Quick Commands

- `pytest -q` — run Python unit tests
- `npm test` — run TypeScript unit tests
## Notes

Engineering notes live under `notes/`, covering Git, Python typing & asyncio, TypeScript generics, Redis caching, PostgreSQL indexing, rate limiting, and troubleshooting.
