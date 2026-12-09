// Reproduce: v0's own gamepad() inside a viewer whose getGamepads throws (permissions policy).
// Without v0+2 it must throw (the crash). With v0+2 loaded it must return 0 and the self-test must be LIT.
const fs = require('fs'), vm = require('vm');
const page = fs.readFileSync('/home/claude/build/osmo-sprite-arcade.html', 'utf8');
const v0src = page.match(/function gamepad\(\)\{[\s\S]*?return v; \}/)[0];       // v0's function, verbatim
const guard = [...page.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m => m[1]).find(s => s.includes('CRASH') || s.includes('makeSafe'));
function viewer() {
  const fed = [];
  const nav = { getGamepads() { const e = new Error("Failed to execute 'getGamepads' on 'Navigator': Access to the feature \"gamepad\" is disallowed by permissions policy."); e.name = 'SecurityError'; throw e; } };
  const ctx = { navigator: nav, DOMException: class extends Error { constructor(m, n) { super(m); this.name = n; } }, setTimeout: f => f(), console,
    feed: (w, t) => fed.push(t), jot() {}, $: () => ({}), document: { querySelector: () => null }, window: {}, userInput() {}, step() { return 'v0 step ran'; } };
  vm.createContext(ctx); vm.runInContext(v0src + ';this.gamepad=gamepad;', ctx);
  return { ctx, fed };
}
// 1. the fault, reproduced
{ const { ctx } = viewer(); let crashed = '';
  try { ctx.gamepad(); } catch (e) { crashed = e.name + ': ' + e.message.slice(0, 60); }
  console.log('v0 alone in a blocking viewer ->', crashed ? 'THROWS (the crash) ' + crashed : 'no throw'); }
// 2. the fix
{ const { ctx, fed } = viewer(); vm.runInContext(guard.replace("'use strict';", ''), ctx);
  let r, err = ''; try { r = [ctx.gamepad(), ctx.gamepad(), ctx.gamepad()]; } catch (e) { err = e.message; }
  console.log('with v0+2 ->', err ? 'STILL THROWS ' + err : 'returns ' + JSON.stringify(r), '| told the user', fed.length, 'time(s):', (fed[0] || '').slice(0, 70));
  console.log('self-test', ctx.window.ARCADE_GUARD.selftest, '| step still v0 underneath:', ctx.step()); }
