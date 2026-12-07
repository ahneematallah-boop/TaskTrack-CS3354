const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");
const source = fs.readFileSync("frontend/app.js", "utf8");
const actions = source.slice(source.indexOf("async function setStatus"), source.indexOf("function openAssignment"));
(async () => {
  let banners = [], refreshes = 0, result;
  const context = vm.createContext({
    api: async () => result,
    banner: text => banners.push(text),
    refresh: async () => { refreshes++; banners.push(""); }
  });
  vm.runInContext(actions, context);
  result = { ok: false, error: { message: "Write failed" } };
  await context.setStatus({ id: 1 }, "Completed");
  assert.equal(banners.at(-1), "Write failed");
  assert.equal(refreshes, 0);
  result = { ok: false, status: 409, error: { message: "Conflict" } };
  await context.remove("/courses/1");
  assert.match(banners.at(-1), /still has assignments/);
  assert.equal(refreshes, 0);
  result = { ok: true };
  await context.setStatus({ id: 1 }, "Pending");
  await context.remove("/assignments/1");
  assert.equal(refreshes, 2);
  console.log("PASS: failed status and delete actions retain error; successful actions refresh.");
})().catch(error => { console.error(error); process.exitCode = 1; });
