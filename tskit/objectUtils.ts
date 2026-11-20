export function pick<T extends object, K extends keyof T>(obj: T, keys: readonly K[]): Pick<T, K> {
  const out = {} as Pick<T, K>;
  for (const k of keys) {
    if (k in obj) out[k] = obj[k];
  }
  return out;
}

export function omit<T extends object, K extends keyof T>(obj: T, keys: readonly K[]): Omit<T, K> {
  const exclude = new Set<keyof T>(keys);
  const out = {} as Record<string, unknown>;
  for (const [k, v] of Object.entries(obj)) {
    if (!exclude.has(k as K)) out[k] = v;
  }
  return out as Omit<T, K>;
}
export function mapValues<T extends Record<string, unknown>, R>(
  obj: T,
  fn: (val: T[keyof T], key: keyof T) => R
): Record<keyof T, R> {
  const out = {} as Record<keyof T, R>;
  for (const k of Object.keys(obj) as Array<keyof T>) {
    out[k] = fn(obj[k], k);
  }
  return out;
}
