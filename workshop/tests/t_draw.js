// Runs the diatom drawing against a recording fake canvas: every state (rest/action, moods, talking,
// holding the pad) for both diatoms must draw without throwing and without NaN coordinates.
const fs = require('fs'), vm = require('vm');
const src = fs.readFileSync('/home/claude/build/diatom.js', 'utf8');
let calls = 0, nans = 0;
const grad = { addColorStop() {} };
const g = new Proxy({}, { get(t, k) {
  if (k in t) return t[k];
  if (/^create/.test(k)) return () => grad;
  return (...a) => { calls++; if (a.some(x => typeof x === 'number' && !Number.isFinite(x))) nans++; };
}, set(t, k, v) { t[k] = v; return true; } });
const ctx = { g, Math, console,
  P: { osmo: { name: 'Osmo', col: '#b9c2d8', dark: '#6e7690', light: '#eef2fa' }, sprite: { name: 'Sprite', col: '#e0a8dc', dark: '#8a5a8e', light: '#f8e8f6' } },
  G: { nes: null, pad: 0, glow: [40, 40, 60] }, L: { s: 1.2, cx: 600, tv: { y: 60, h: 400 } }, A: { wins: { osmo: 3, sprite: 5 } },
  CUB: { osmo: { lv: .5 }, sprite: { lv: .5 } }, rrect() {} };
vm.createContext(ctx); vm.runInContext(src, ctx);
let runs = 0;
for (const w of ['osmo', 'sprite']) for (const lv of [.5, .75, 1]) for (const mood of ['', 'happy', 'sad']) for (const hold of [false, true]) for (const talk of [0, 1e12]) {
  ctx.CUB[w].lv = lv; ctx.G.pad = hold ? 0x83 : 0;
  ctx.drawBear({ w, x: 300, y: 500, tx: 310, ty: 500, seed: 1, mood: { k: mood, until: 1e12 }, jumpT: mood === 'happy' ? 1e12 : 0, talkUntil: talk, holding: hold }, 5000);
  runs++;
}
console.log('states drawn', runs, 'canvas calls', calls, 'NaN coordinates', nans);
