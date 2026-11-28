# PostgreSQL Indexing

- B-Tree covers equality and range queries (`=`, `<`, `>`, `BETWEEN`).
- Composite index column order matters: put equality columns before range columns.
- Use `EXPLAIN (ANALYZE, BUFFERS)` to verify index scans vs sequential scans.
## Partial Indexes
- `CREATE INDEX idx_active ON orders(created_at) WHERE status = 'pending';` keeps index size tiny.
## Connection Pooling
- Keep pool size modest (e.g. `2 * cpu_cores + spindles`) and use PgBouncer in transaction mode for high-concurrency services.
