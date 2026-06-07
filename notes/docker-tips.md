# Docker Notes

- Always use multi-stage builds to keep runtime images small.
- Copy `package-lock.json` / `pyproject.toml` before source code to maximize layer caching.
- Run containers as a non-root user in production.
