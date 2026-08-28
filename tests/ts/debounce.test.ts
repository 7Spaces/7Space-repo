import test from "node:test";
import assert from "node:assert/strict";
import { debounce, throttle } from "../../tskit/debounce.ts";

test("debounce collapses rapid calls", async () => {
  let count = 0;
  const inc = debounce(() => {
    count++;
  }, 15);
  inc();
  inc();
  inc();
  await new Promise((r) => setTimeout(r, 35));
  assert.equal(count, 1);
});

test("throttle limits invocation rate", () => {
  let count = 0;
  const inc = throttle(() => {
    count++;
  }, 100);
  inc();
  inc();
  assert.equal(count, 1);
});
