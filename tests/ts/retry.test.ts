import test from "node:test";
import assert from "node:assert/strict";
import { withRetry } from "../../tskit/retry.ts";

test("withRetry retries until success", async () => {
  let count = 0;
  const res = await withRetry(
    async () => {
      count++;
      if (count < 3) throw new Error("fail");
      return "done";
    },
    { attempts: 3, delayMs: 1 }
  );
  assert.equal(res, "done");
  assert.equal(count, 3);
});
