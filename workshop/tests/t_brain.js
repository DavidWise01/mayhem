// Tests the brains against stand-in consoles (no emulator, no ROM): does the boxer learn a planted tell
// and start dodging it; does a frozen boxer (learning off) fail to; does the explorer find screens and the
// lives counter; does a decoy byte that ticks often get rejected as a lives counter.
require('/home/claude/build/Osmo/arcade/osmo-player.js');
const OP = globalThis.OsmoPlayer, { MAC, OPP } = OP._test;
const L = 64, R = 128, D = 32;

function ring(brainOpts, freeze) {
  const nes = { ram: new Uint8Array(2048), ppu: { vram: new Uint8Array(2048), fb: new Uint32Array(61440) }, pad: [0, 0] };
  nes.ram[MAC] = 96; nes.ram[OPP] = 96;
  const b = OP.brainFor({ mapper: 9 }, brainOpts, null);
  let hits = 0, punches = 0, landed = 0, dodgeWin = 0, tellAt = -1, cooldown = 0;
  for (let f = 0; f < 60 * 300; f++) {
    // the opponent: every ~2.5 s flips byte $00E0 to 7 (the tell), then 30 frames later throws
    nes.ram[0x0E0] = 0;
    if (tellAt < 0 && f % 150 === 0) { tellAt = f; nes.ram[0x0E0] = 7; }
    if (tellAt >= 0 && f - tellAt >= 12 && f - tellAt < 30 && (nes.pad[0] & (L | R | D))) dodgeWin = 1;
    if (tellAt >= 0 && f - tellAt === 30) {
      if (!dodgeWin) { hits++; nes.ram[MAC] = Math.max(1, nes.ram[MAC] - 8); }
      tellAt = -1; dodgeWin = 0; cooldown = 50;   // after a dodge he is open
    }
    if (cooldown > 0) cooldown--;
    // background noise: a busy timer and a counter that must not be taken for tells
    nes.ram[0x010] = f & 255; if (f % 7 === 0) nes.ram[0x050] = (Math.random() * 4) | 0;
    const pad = freeze ? 0 : b.step(nes);
    if (pad & 3) { punches++; if (cooldown > 0 && pad & 16 && (pad & 2) && f % 6 === 0) { landed++; nes.ram[OPP] = Math.max(1, nes.ram[OPP] - 2); } }
    nes.pad[0] = pad;
    if (f % 600 === 599) { nes.ram[MAC] = 96; nes.ram[OPP] = 96; }   // new round, health refill
  }
  return { hits, punches, landed, stats: b.stats, lessons: b.lessons(), mem: b.memory };
}

const live = ring({ jab: 0.08, eps: 0.1, counter: 40 }, false), froze = ring({}, true);
console.log('BOXER   hits taken: learning', live.hits, ' frozen', froze.hits);
console.log('        dodges', live.stats.dodges, 'landed', live.stats.landed, 'lead', JSON.stringify(live.mem.lead));
console.log('        lessons', live.lessons.map(l => l.kind + ' ' + l.key).join(' | ') || '(none)');
console.log('        busy timer $0010 taken as a tell?', Object.keys(live.mem.lead).some(k => k.startsWith('$0010')));
console.log('        JSON size', JSON.stringify(live.mem).length);

// ---------------- explorer
function world(livesDecoy) {
  const nes = { ram: new Uint8Array(2048), ppu: { vram: new Uint8Array(2048), fb: new Uint32Array(61440) }, pad: [0, 0] };
  const b = OP.brainFor({ mapper: 1 }, { prefer: ['right+jump'] }, null);
  let x = 0, wall = 0; nes.ram[0x075] = 3;
  for (let f = 0; f < 60 * 240; f++) {
    const pad = b.step(nes); nes.pad[0] = pad;
    // walls every 300 px that only a jump (A) while holding right gets over
    if (pad & R) { if (x % 300 > 290 && !(pad & 1)) wall++; else x++; }
    // each 256 px is a new screen with its own tiles
    const scr = (x / 256) | 0; for (let i = 0; i < 960; i++) nes.ppu.vram[i] = ((i % 40) + scr * 40) & 255;
    for (let i = 0; i < 61440; i += 97) nes.ppu.fb[i] = (i + x) * 2654435761;
    // a hazard: standing still too long costs a life (every 20 s of no progress)
    if (f % 1200 === 1199 && nes.ram[0x075] > 0) nes.ram[0x075]--;
    if (livesDecoy && f % 30 === 0) nes.ram[0x090] = (nes.ram[0x090] + 255) % 10;   // ticks down every half second
  }
  return { x, b };
}
const w = world(true);
console.log('EXPLORER x', w.x, 'places', w.b.stats.places, 'deaths', w.b.stats.deaths, 'lives addr', w.b.memory.lives === -1 ? 'none' : '$' + w.b.memory.lives.toString(16));
console.log('         decoy $0090 rejected', w.b.memory.lives !== 0x090);
const Q = w.b.memory.Q.all, top = Q.map((v, i) => [OP.MACROS[i].n, v.toFixed(2)]).sort((a, b) => b[1] - a[1]).slice(0, 4);
console.log('         top moves', JSON.stringify(top));
const ls = w.b.lessons(); console.log('         lessons', ls.map(l => l.kind + ' ' + l.key).join(' | '));
const other = OP.brainFor({ mapper: 1 }, {}, null);
console.log('         teach lives ->', other.teach(ls.find(l => l.kind === 'lives')), other.memory.lives);
console.log('         memory JSON size', JSON.stringify(w.b.memory).length);

// ---------------- watching: a boxer that only watches must learn the tell and keep a clean scorecard
{
  const nes = { ram: new Uint8Array(2048), ppu: { vram: new Uint8Array(2048), fb: new Uint32Array(61440) }, pad: [0, 0] };
  nes.ram[MAC] = 96; nes.ram[OPP] = 96;
  const w = OP.brainFor({ mapper: 9 }, {}, null); let tellAt = -1, learned = 0;
  for (let f = 0; f < 60 * 120; f++) {
    nes.ram[0x0E0] = 0;
    if (tellAt < 0 && f % 150 === 0) { tellAt = f; nes.ram[0x0E0] = 7; }
    if (tellAt >= 0 && f - tellAt === 30) { nes.ram[MAC] = Math.max(1, nes.ram[MAC] - 8); tellAt = -1; }
    if (f % 600 === 599) nes.ram[MAC] = 96;
    w.watch(nes); learned += w.events.splice(0).filter(e => e.kind === 'learn').length;
  }
  console.log('WATCHER boxer learned', Object.keys(w.memory.lead).length, 'tells by watching; learn events', learned, '; own hitsTaken', w.stats.hitsTaken, '(must be 0)');
  const ls = w.lessons(); console.log('        it can now teach:', ls.map(l => l.key).join(' '));
}
{
  const nes = { ram: new Uint8Array(2048), ppu: { vram: new Uint8Array(2048), fb: new Uint32Array(61440) }, pad: [0, 0] };
  const w = OP.brainFor({ mapper: 1 }, {}, null); let x = 0;
  for (let f = 0; f < 60 * 120; f++) {
    nes.pad[0] = 128 | 1; x++;
    const scr = (x / 256) | 0; for (let i = 0; i < 960; i++) nes.ppu.vram[i] = ((i % 40) + scr * 40) & 255;
    for (let i = 0; i < 61440; i += 97) nes.ppu.fb[i] = (i + x) * 2654435761;
    w.watch(nes);
  }
  console.log('WATCHER explorer: lifetime screens learned', w.memory.places, '; scored places', w.stats.places, '(must be 0); watched value of R+A', (w.memory.watched[129] || 0).toFixed(2));
}
