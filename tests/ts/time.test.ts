import test from "node:test";
import assert from "node:assert/strict";
import { sleep, withTimeout } from "../../tskit/time.ts";

test("withTimeout resolves fast promises and rejects slow ones", async () => {
  const ok = await withTimeout(Promise.resolve(42), 50);
  assert.equal(ok, 42);
  await assert.rejects(() => withTimeout(sleep(50), 5), /Timed out/);
});
