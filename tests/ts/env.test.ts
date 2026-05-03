import test from "node:test";
import assert from "node:assert/strict";
import { getEnv, getEnvNumber } from "../../tskit/env.ts";

test("getEnv and getEnvNumber", () => {
  process.env.TEST_PORT = "3000";
  assert.equal(getEnvNumber("TEST_PORT", 8080), 3000);
  assert.equal(getEnv("UNSET_VAR", "default"), "default");
  delete process.env.TEST_PORT;
});
