export interface RetryOptions {
  attempts?: number;
  delayMs?: number;
  factor?: number;
}

export async function withRetry<T>(
  fn: () => Promise<T>,
  options: RetryOptions = {}
): Promise<T> {
  const attempts = options.attempts ?? 3;
  let delay = options.delayMs ?? 10;
  const factor = options.factor ?? 2;

  let lastErr: unknown;
  for (let i = 0; i < attempts; i++) {
    try {
      return await fn();
    } catch (err) {
      lastErr = err;
      if (i < attempts - 1 && delay > 0) {
        await new Promise((r) => setTimeout(r, delay));
        delay *= factor;
      }
    }
  }
  throw lastErr;
}
