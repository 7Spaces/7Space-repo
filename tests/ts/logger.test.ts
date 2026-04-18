import test from "node:test";
import assert from "node:assert/strict";
import { Logger } from "../../tskit/logger.ts";

test("Logger respects level threshold", () => {
  const log = new Logger("api", "warn");
  assert.equal(log.shouldLog("info"), false);
  assert.equal(log.shouldLog("error"), true);
});

test("Logger formats valid JSON", () => {
  const log = new Logger("auth");
  const parsed = JSON.parse(log.format("info", "login ok", { userId: 7 }));
  assert.equal(parsed.ctx, "auth");
  assert.equal(parsed.meta.userId, 7);
});
