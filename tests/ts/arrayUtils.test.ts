import test from "node:test";
import assert from "node:assert/strict";
import { chunkArray, uniqueBy } from "../../tskit/arrayUtils.ts";

test("chunkArray splits arrays evenly", () => {
  assert.deepEqual(chunkArray([1, 2, 3, 4, 5], 2), [[1, 2], [3, 4], [5]]);
});

test("uniqueBy deduplicates by key", () => {
  const items = [{ id: 1, v: "a" }, { id: 1, v: "b" }, { id: 2, v: "c" }];
  assert.deepEqual(uniqueBy(items, (x) => x.id), [{ id: 1, v: "a" }, { id: 2, v: "c" }]);
});
test("chunkArray handles empty array", () => {
  assert.deepEqual(chunkArray([], 3), []);
});
