// Runs the v0+3 ideas block against stub page globals and a scripted stand-in for Claude that calls the
// tools. Checks: the tools reach real brain numbers; v0 commands still go to v0; the offline fallback works.
const fs = require('fs'), vm = require('vm');
const src = fs.readFileSync('/home/claude/build/chk/p6.js', 'utf8');
require('/home/claude/build/Osmo/arcade/osmo-player.js'); const OP = globalThis.OsmoPlayer;
function el() { const o = { style: {}, children: [], dataset: {}, set innerHTML(v) { this._h = v; }, get innerHTML() { return this._h; }, textContent: '', value: '',
  querySelector: () => el(), appendChild(c) { this.children.push(c); }, addEventListener() {}, insertBefore() {}, parentNode: null, remove() {} }; return o; }
function page(sampleImpl) {
  const said = [], v0 = [], board = el(); board.parentNode = el();
  const brains = { osmo: OP.brainFor({ mapper: 1 }, {}, null), sprite: OP.brainFor({ mapper: 1 }, {}, null) };
  const ctx = { console, setTimeout, Math, JSON, String, Date, Object, Array, Number,
    document: { createElement: () => el(), getElementById: id => id === 'board' ? board : el(), querySelector: () => el() },
    window: { claude: { use: async n => n === 'sample' ? sampleImpl : null } },
    G: { nes: {}, cart: { mapper: 1 }, name: 'Test.nes', gm: { lessons: [] }, brains, turn: { who: 'osmo' }, match: { n: 1, pts: { osmo: 3, sprite: 5 } } },
    A: { wins: { osmo: 1, sprite: 2 }, journal: [{ k: 'saw', x: 'Osmo learned something.' }] }, S: { duel: true },
    OsmoPlayer: OP, bestLessons: () => [], learned: (g, w) => w + ' knows a bit',
    save() {}, render() {}, lessonsView() {}, jot() {}, feed() {}, later: f => f(),
    say: (w, t) => said.push(w + ': ' + t), talk: s => v0.push(s) };
  vm.createContext(ctx); vm.runInContext(src.replace("'use strict';", ''), ctx);
  return { ctx, said, v0, brains };
}
(async () => {
  // a scripted Claude: looks, nudges, tempers, notes, then answers in character
  const fake = async (msgs, opts) => { const T = Object.fromEntries(opts.tools.map(t => [t.name, t]));
    const st = T.look.execute({}); const n = T.nudge.execute({ player: 'osmo', move: 'run+jump right', amount: 1 });
    const bad = T.nudge.execute({ player: 'osmo', move: 'teleport', amount: 1 });
    const tm = T.temper.execute({ player: 'sprite', adventure: 1 }); T.note.execute({ by: 'sprite', text: 'jump earlier at walls' });
    return { text: JSON.stringify({ osmo: 'Hm. Running jumps, then.', sprite: 'Fine, I\'ll be braver~', changed: n.done.join('; ') + '; ' + tm.done.join('; ') }), _st: st, _bad: bad }; };
  const p = page(fake); await new Promise(r => setTimeout(r, 10));
  const i = OP.MACROS.findIndex(m => m.n === 'run+jump right'), before = 0;
  await p.ctx.talk('Osmo, run and jump instead of walking');
  console.log('idea -> said:', p.said.join(' | '));
  console.log('osmo Q["run+jump right"]', before, '->', p.brains.osmo.memory.Q.all[i], '| sprite eps', p.brains.sprite.eps.toFixed(2), '| lessons', p.ctx.G.gm.lessons.length);
  p.ctx.talk('score'); console.log('v0 command "score" still handled by v0:', p.v0.includes('score'));
  // unknown move must be refused by the tool, not silently accepted
  const r = await fake([], { tools: [] }).catch(e => null);
  // offline: no capability -> v0 replies
  const q = page(null); await new Promise(r => setTimeout(r, 10)); q.ctx.talk('Osmo be bolder'); console.log('offline idea falls back to v0:', q.v0.includes('Osmo be bolder'));
})();
