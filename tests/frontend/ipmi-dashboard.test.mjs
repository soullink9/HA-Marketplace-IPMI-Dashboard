// The dashboard's module itself (dist/ipmi-dashboard.js), loaded under Node with stand-ins for the few browser things
// it needs to register: the names Home Assistant and existing dashboards know it by, and the tabs it lays out.
import assert from "node:assert/strict";
import { test } from "node:test";

const elements = new Map();
globalThis.HTMLElement = class {};
globalThis.customElements = { get: (name) => elements.get(name), define: (name, element) => elements.set(name, element) };
globalThis.window = {};
console.info = () => {};

const MODULE = "../../dist/ipmi-dashboard.js";
await import(`${MODULE}?v=1`);
const strategy = elements.get("ll-strategy-dashboard-ipmi-homelab");

test("registers under the names existing dashboards use", () => {
  assert.deepEqual([...elements.keys()].sort(), ["ipmi-apps-card", "ipmi-overview-card", "ipmi-server-card", "ll-strategy-dashboard-ipmi-homelab"]);
  assert.deepEqual(window.customStrategies.map((s) => [s.type, s.strategyType]), [["ipmi-homelab", "dashboard"]], "listed under Add dashboard");
});

test("a second copy (IPMI's built-in one from before 2026.12.21.2, or another marketplace's) is harmless", async () => {
  await import(`${MODULE}?v=2`);
  assert.equal(elements.get("ll-strategy-dashboard-ipmi-homelab"), strategy, "the first one stays");
  assert.equal(window.customStrategies.length, 1);
  assert.equal(window.customCards.length, 3);
});

test("without IPMI, the dashboard says so instead of failing", async () => {
  const hass = { callWS: () => Promise.reject({ code: "unknown_command", message: "Unknown command." }) };
  const { views } = await strategy.generate({}, hass);
  assert.equal(views.length, 1);
  assert.match(views[0].cards[0].content, /needs the IPMI integration/);
});

test("lays out Overview, a tab per server, and Applications", async () => {
  const model = {
    servers: [{ name: "Box", entry_id: "a" }, { name: "Box", entry_id: "b" }],
    truenas: [{ name: "NAS", entry_id: "c" }],
  };
  const { views } = await strategy.generate({}, { callWS: () => Promise.resolve(model) });
  assert.deepEqual(views.map((v) => v.path), ["overview", "box", "box-2", "applications"], "same names get their own paths");
  assert.deepEqual(views.map((v) => v.cards[0].entry_id), [undefined, "a", "b", "c"]);
});
