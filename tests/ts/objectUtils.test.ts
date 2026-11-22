import test from "node:test";
import assert from "node:assert/strict";
import { pick, omit } from "../../tskit/objectUtils.ts";

test("pick and omit select or exclude keys", () => {
  const user = { id: 1, name: "Jio", role: "admin" };
  assert.deepEqual(pick(user, ["id", "name"]), { id: 1, name: "Jio" });
  assert.deepEqual(omit(user, ["role"]), { id: 1, name: "Jio" });
});
import { mapValues } from "../../tskit/objectUtils.ts";

test("mapValues transforms object values", () => {
  assert.deepEqual(mapValues({ a: 1, b: 2 }, (v) => (v as number) * 10), { a: 10, b: 20 });
});
