export function encodeQuery(params: Record<string, string | number | boolean | undefined>): string {
  const sp = new URLSearchParams();
  for (const [k, v] of Object.entries(params)) {
    if (v !== undefined) sp.set(k, String(v));
  }
  return sp.toString();
}

export function decodeQuery(qs: string): Record<string, string> {
  const sp = new URLSearchParams(qs.startsWith("?") ? qs.slice(1) : qs);
  const out: Record<string, string> = {};
  for (const [k, v] of sp.entries()) {
    out[k] = v;
  }
  return out;
}
