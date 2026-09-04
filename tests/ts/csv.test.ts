import test from "node:test";
import assert from "node:assert/strict";
import { parseCsvLine } from "../../tskit/csv.ts";

test("parseCsvLine handles quoted commas and escaped quotes", () => {
  assert.deepEqual(parseCsvLine('a,"b,c","d""e"'), ["a", "b,c", 'd"e']);
});
