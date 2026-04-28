import test from "node:test";
import assert from "node:assert/strict";
import { SlidingWindowLimiter } from "../../tskit/rateLimiter.ts";

test("SlidingWindowLimiter enforces quota within window", () => {
  const limiter = new SlidingWindowLimiter(2, 1000);
  assert.equal(limiter.allow("ip1", 100), true);
  assert.equal(limiter.allow("ip1", 200), true);
  assert.equal(limiter.allow("ip1", 300), false);
  assert.equal(limiter.allow("ip1", 1200), true);
});
