# Docker Notes

- Always use multi-stage builds to keep runtime images small.
- Copy `package-lock.json` / `pyproject.toml` before source code to maximize layer caching.
- Run containers as a non-root user in production.
## Debugging
- `docker stats` for quick CPU/memory checks.
- `docker logs --tail 200 -f <container>` for live tailing.
## Multi-arch Builds
- Use `docker buildx build --platform linux/amd64,linux/arm64` when shipping images from Apple Silicon to x86 servers.
