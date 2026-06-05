# Python Typing Notes

- Prefer `collections.abc` (`Sequence`, `Mapping`, `Iterator`) for function parameters.
- Use `TypeVar` and `Generic` for reusable containers.
- Avoid `Any` at module boundaries when `object` or a `Protocol` works.
