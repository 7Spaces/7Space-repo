import test from "node:test";
import assert from "node:assert/strict";
import { Semaphore } from "../../tskit/semaphore.ts";

test("Semaphore limits concurrent holders", async () => {
  const sem = new Semaphore(1);
  const rel1 = await sem.acquire();
  let acquired2 = false;
  const p2 = sem.acquire().then((rel2) => {
    acquired2 = true;
    rel2();
  });
  await new Promise((r) => setTimeout(r, 10));
  assert.equal(acquired2, false);
  rel1();
  await p2;
  assert.equal(acquired2, true);
});
