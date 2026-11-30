# Redis Caching Patterns

## Cache-Aside
1. Read from cache.
2. On miss, query DB, write to cache with TTL, return value.

## Pitfalls
- **Cache stampede**: use singleflight / mutex or jittered TTLs.
- **Penetration**: cache empty/null markers with short TTL.
## Eviction
- `allkeys-lru` is a sensible default for pure cache instances.
## Invalidation
- Prefer short TTLs + event-driven `DEL` over complex distributed cache-update schemes.
