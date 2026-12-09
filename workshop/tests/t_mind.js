// v0+4 against stub page globals: memory persists across a "reload", the monitor reads real brain numbers,
// watch traces RAM, the stall alarm's known-bad fires, and a scripted Claude uses remember/watch/read_monitor.
const fs = require('fs'), vm = require('vm');
const v3 = fs.readFileSync('/home/claude/build/chk/p6.js', 'utf8'), v4 = fs.readFileSync('/home/claude/build/chk/p7.js', 'utf8');
require('/home/claude/build/Osmo/arcade/osmo-player.js'); const OP = globalThis.OsmoPlayer;
function el(tag) { const o = { tag, style: {}, dataset: {}, children: [], value: '', textContent: '', open: true, disabled: false, width: 0, height: 0,
  set innerHTML(v) { this._h = v; }, get innerHTML() { return this._h || ''; },
  querySelector: q => (o._q[q] || (o._q[q] = el(q))), querySelectorAll: () => [], _q: {}, appendChild(c) { this.children.push(c); }, addEventListener() {},
  insertBefore() {}, insertAdjacentElement() {}, insertAdjacentHTML() {}, replaceWith() {}, cloneNode() { return el(tag); }, remove() {}, closest: () => null,
  getContext: () => new Proxy({}, { get: () => () => {} }) }; o.parentNode = o; return o; }
let intervals = [];
function page(store, sampleImpl) {
  const said = [], v0 = [], ideas = el('.ideas'), board = el('#board');
  const nes = { ram: new Uint8Array(2048) }, brains = { osmo: OP.brainFor({ mapper: 9 }, {}, null), sprite: OP.brainFor({ mapper: 9 }, {}, null) };
  const ctx = { console, Math, JSON, String, Date, Object, Array, Number, Number, Promise, performance: { now: () => ctx._now }, _now: 0,
    setInterval: (f, ms) => intervals.push(f), setTimeout,
    document: { createElement: t => el(t), getElementById: id => id === 'board' ? board : el(id), querySelector: q => q === '.ideas' ? ideas : el(q), hidden: false },
    window: { claude: { use: async n => n === 'sample' ? sampleImpl : null } },
    G: { nes, cart: { mapper: 9 }, name: 'Punch.nes', gm: { lessons: [] }, brains, turn: { who: 'osmo' }, match: { n: 1, pts: { osmo: 3, sprite: 5 } }, frames: 0, paused: false, lastRound: null },
    A: store, S: { duel: true }, P: { osmo: { name: 'Osmo', sign: '−', sex: '♂', col: '#6a88c0', dark: '#4e6a9e' }, sprite: { name: 'Sprite', sign: '+', sex: '♀', col: '#d68ab0', dark: '#b04c7e' } },
    CUB: { osmo: { lv: 1 }, sprite: { lv: .5 } }, bears: { osmo: {}, sprite: {} }, OsmoPlayer: OP, bestLessons: () => [], learned: () => '',
    save() {}, render() {}, lessonsView() {}, jot() {}, feed() {}, later: f => f(), say: (w, t) => said.push(w + ': ' + t), talk: s => v0.push(s) };
  vm.createContext(ctx); vm.runInContext(v3.replace("'use strict';", ''), ctx); vm.runInContext(v4.replace("'use strict';", ''), ctx);
  return { ctx, said, v0, nes, brains };
}
(async () => {
  const store = { wins: { osmo: 0, sprite: 0 }, journal: [] };
  const fake = async (msgs, opts) => { const T = Object.fromEntries(opts.tools.map(t => [t.name, t]));
    T.remember.execute({ text: 'likes it when Sprite takes risks', about: 'sprite' }); const w = T.watch.execute({ addr: '$0391', label: 'boxer health' });
    const bad = T.watch.execute({ addr: '$9000' }); const m = T.read_monitor.execute({});
    return { text: JSON.stringify({ osmo: 'Hm. Watching your health byte.', sprite: 'Risks it is~', changed: 'remembered 1; watching ' + w.watching.join(',') + '; bad addr refused: ' + !bad.ok + '; monitor fps ' + m.fps }) }; };
  const p = page(store, fake); await new Promise(r => setTimeout(r, 10));
  console.log('stall alarm self-test (known-bad must fire):', p.ctx.window.ARCADE_MIND.SELF);
  await p.ctx.talk('remember that I like it when Sprite takes risks, and watch our health');
  console.log('said:', p.said.join(' | '));
  // drive the monitor: RAM changes, frames advance, then freeze
  for (let i = 0; i < 40; i++) { p.nes.ram[0x391] = 96 - i; p.ctx.G.frames += 15; p.ctx._now += 250; intervals.forEach(f => f()); }
  let m = p.ctx.window.ARCADE_MIND.monitorData();
  console.log('watch', JSON.stringify(m.watch), '| health', JSON.stringify(m.health), '| fps', m.fps, '| stalled', m.stalled);
  for (let i = 0; i < 12; i++) { p.ctx._now += 250; intervals.forEach(f => f()); }
  m = p.ctx.window.ARCADE_MIND.monitorData(); console.log('frozen frame counter -> stalled:', m.stalled);
  console.log('brain view osmo:', JSON.stringify(m.osmo));
  // "reload": a fresh page with the same stored memory
  intervals = []; const q = page(store, fake); await new Promise(r => setTimeout(r, 10));
  console.log('after reload: facts', JSON.stringify(q.ctx.window.ARCADE_MIND.recall()), '| watchlist kept', store.mind.watch.length);
  q.ctx.talk('score'); console.log('v0 command still reaches v0:', q.v0.includes('score'));
  const off = page({ wins: {}, journal: [] }, null); await new Promise(r => setTimeout(r, 10)); off.ctx.talk('hello there'); console.log('offline falls back:', off.v0.includes('hello there'));
})();
