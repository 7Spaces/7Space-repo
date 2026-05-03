export function getEnv(key: string, fallback?: string): string {
  const val = process.env[key];
  if (val !== undefined && val !== "") return val;
  if (fallback !== undefined) return fallback;
  throw new Error(`Missing required env var: ${key}`);
}

export function getEnvNumber(key: string, fallback: number): number {
  const val = process.env[key];
  if (val === undefined || val.trim() === "") return fallback;
  const parsed = Number(val);
  if (Number.isNaN(parsed)) {
    throw new Error(`Env var ${key} is not a valid number: ${val}`);
  }
  return parsed;
}
