import test from "node:test";
import assert from "node:assert/strict";
import { slugify, capitalize } from "../../tskit/stringUtils.ts";

test("slugify formats strings", () => {
  assert.equal(slugify("Hello TS World!"), "hello-ts-world");
});

test("capitalize handles empty and normal strings", () => {
  assert.equal(capitalize(""), "");
  assert.equal(capitalize("jio"), "Jio");
});
