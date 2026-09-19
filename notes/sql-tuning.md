# SQL Query Tuning

- Avoid `SELECT *` in hot paths; fetch only needed columns.
- Watch out for N+1 queries in ORM loops; batch with `IN (...)` or joins.
- Prefer keyset pagination (`WHERE id > ? ORDER BY id LIMIT ?`) over large `OFFSET`.
