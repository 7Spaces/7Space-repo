import test from "node:test";
import assert from "node:assert/strict";
import { ok, err, unwrapOr } from "../../tskit/result.ts";

test("Result helpers handle ok and err branches", () => {
  assert.equal(unwrapOr(ok(10), 0), 10);
  assert.equal(unwrapOr(err("boom"), 0), 0);
});
