import test from "node:test";
import assert from "node:assert/strict";
import { TaskQueue } from "../../tskit/taskQueue.ts";

test("TaskQueue executes tasks sequentially", async () => {
  const q = new TaskQueue();
  const order: number[] = [];
  await Promise.all([
    q.enqueue(async () => {
      await new Promise((r) => setTimeout(r, 10));
      order.push(1);
    }),
    q.enqueue(async () => {
      order.push(2);
    }),
  ]);
  assert.deepEqual(order, [1, 2]);
});
