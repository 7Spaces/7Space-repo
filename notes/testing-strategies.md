# Testing Strategies

- Unit tests: fast, deterministic, no network or real clock sleeps.
- Integration tests: verify DB queries, serialization, and boundary contracts.
- Test edge cases: empty inputs, boundary values, and error paths.
## Flaky Tests
- Replace arbitrary sleeps with explicit polling/events or injected clocks.
