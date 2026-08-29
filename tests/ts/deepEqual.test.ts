import test from "node:test";
import assert from "node:assert/strict";
import { deepEqual } from "../../tskit/deepEqual.ts";

test("deepEqual compares nested objects and arrays", () => {
  assert.equal(deepEqual({ a: [1, { b: 2 }] }, { a: [1, { b: 2 }] }), true);
  assert.equal(deepEqual({ a: [1, 2] }, { a: [1, 3] }), false);
  assert.equal(deepEqual(null, {}), false);
});
