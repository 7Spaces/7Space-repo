# CI/CD Patterns

- Keep PR checks fast (< 5 min) by caching package managers and running unit tests in parallel.
- Separate build/test from deploy jobs with explicit environment approvals.
