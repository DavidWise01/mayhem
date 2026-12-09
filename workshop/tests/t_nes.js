// Checks the adapted console: nestest CPU trace, save/load replay, sound pull, wrong-cart refusal.
const fs = require('fs'), NES = require('/home/claude/build/Osmo/arcade/nes.js');
const [romP, logP, demoP] = process.argv.slice(2);
const log = fs.readFileSync(logP, 'utf8').trim().split('\n');
const n = new NES({ sampleRate: 48000 });
const cart = n.load(new Uint8Array(fs.readFileSync(romP)));
const c = n.cpu; c.pc = 0xC000;
let ok = 0;
for (const L of log) {
  const pc = parseInt(L.slice(0, 4), 16), g = k => parseInt(L.match(new RegExp(k + ':([0-9A-F]{2})'))[1], 16);
  if (pc !== c.pc || g('A') !== c.a || g('X') !== c.x || g('Y') !== c.y || g('P') !== c.getP(false) || g('SP') !== c.sp) {
    console.log('DIVERGE at', ok, L.slice(0, 60), c.pc.toString(16)); break;
  }
  ok++; c.step();
}
console.log('nestest', ok + '/' + log.length, 'romId', NES.romId(cart));

const demo = new Uint8Array(fs.readFileSync(demoP));
const d = new NES({ sampleRate: 48000 }); d.load(demo);
for (let i = 0; i < 120; i++) d.frame();
// structured-clone stand-in: JSON with Uint8Array tagging (IndexedDB keeps typed arrays natively)
const st = JSON.parse(JSON.stringify(d.saveState(), (k, v) => v instanceof Uint8Array ? { u8: [...v] } : v),
  (k, v) => v && v.u8 ? new Uint8Array(v.u8) : v);
for (let i = 0; i < 60; i++) d.frame();
const fbA = Array.from(d.ppu.fb).join();
const e = new NES({ sampleRate: 48000 }); e.load(demo);
console.log('loadState', e.loadState(st));
for (let i = 0; i < 60; i++) e.frame();
console.log('state replay identical', fbA === Array.from(e.ppu.fb).join(), 'apu buffered', d.apu.buffered);
const out = new Float32Array(2048); d.apu.pull(out);
console.log('audio peak', Math.max(...out.map(Math.abs)).toFixed(3));
const bad = new NES(); bad.load(demo);
console.log('wrong-cart state refused', bad.loadState({ id: 'nope', s: {} }) === false);
