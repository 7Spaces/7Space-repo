import test from "node:test";
import assert from "node:assert/strict";
import { TypedEmitter } from "../../tskit/eventEmitter.ts";

test("TypedEmitter subscribes, emits, and unsubscribes", () => {
  const emitter = new TypedEmitter<{ tick: number }>();
  const seen: number[] = [];
  const off = emitter.on("tick", (n) => seen.push(n));
  emitter.emit("tick", 1);
  off();
  emitter.emit("tick", 2);
  assert.deepEqual(seen, [1]);
});
