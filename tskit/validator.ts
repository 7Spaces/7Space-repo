export function isNonEmptyString(val: unknown): val is string {
  return typeof val === "string" && val.trim().length > 0;
}

export function isPositiveInt(val: unknown): val is number {
  return typeof val === "number" && Number.isInteger(val) && val > 0;
}

export function assertDefined<T>(val: T | null | undefined, name = "value"): T {
  if (val === null || val === undefined) {
    throw new Error(`${name} must be defined`);
  }
  return val;
}
