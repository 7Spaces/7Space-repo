import test from "node:test";
import assert from "node:assert/strict";
import { LRUCache } from "../../tskit/lruCache.ts";

test("LRUCache evicts least recently used key", () => {
  const cache = new LRUCache<string, number>(2);
  cache.set("a", 1);
  cache.set("b", 2);
  assert.equal(cache.get("a"), 1);
  cache.set("c", 3);
  assert.equal(cache.get("b"), undefined);
  assert.equal(cache.get("a"), 1);
  assert.equal(cache.get("c"), 3);
});
