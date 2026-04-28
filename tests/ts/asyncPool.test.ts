import test from "node:test";
import assert from "node:assert/strict";
import { asyncPool } from "../../tskit/asyncPool.ts";

test("asyncPool preserves order and bounds concurrency", async () => {
  let active = 0;
  let maxActive = 0;
  const out = await asyncPool(2, [1, 2, 3, 4, 5], async (n) => {
    active++;
    maxActive = Math.max(maxActive, active);
    await new Promise((r) => setTimeout(r, 5));
    active--;
    return n * 2;
  });
  assert.deepEqual(out, [2, 4, 6, 8, 10]);
  assert.ok(maxActive <= 2);
});
