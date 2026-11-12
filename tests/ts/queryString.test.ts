import test from "node:test";
import assert from "node:assert/strict";
import { encodeQuery, decodeQuery } from "../../tskit/queryString.ts";

test("encodeQuery and decodeQuery roundtrip", () => {
  const qs = encodeQuery({ page: 2, q: "ts", skip: undefined });
  assert.deepEqual(decodeQuery(qs), { page: "2", q: "ts" });
});
