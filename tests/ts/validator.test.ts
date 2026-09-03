import test from "node:test";
import assert from "node:assert/strict";
import { isNonEmptyString, isPositiveInt, assertDefined } from "../../tskit/validator.ts";

test("validator guards work as expected", () => {
  assert.equal(isNonEmptyString(" ok "), true);
  assert.equal(isNonEmptyString("   "), false);
  assert.equal(isPositiveInt(5), true);
  assert.equal(isPositiveInt(0), false);
  assert.equal(assertDefined("x"), "x");
  assert.throws(() => assertDefined(null, "item"), /item must be defined/);
});
