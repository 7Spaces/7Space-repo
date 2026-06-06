# TypeScript Generics & Narrowing

- Constrain keys with `K extends keyof T` for type-safe event emitters and pickers.
- Use discriminated unions (`kind: "ok" | "err"`) for exhaustive `switch` checks.
## Utility Types
- `Readonly<T>`, `Partial<T>`, `Record<K, V>`, and `Awaited<T>` cover most API wrapper needs.
