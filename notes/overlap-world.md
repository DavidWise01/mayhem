# The overlap gate over the ten newest shelves (fix 38.3), 2026-12-09

Scope: the ten Cellular Warfare shelves XXIX–XXXVIII (140 pages), each captured at the fixed, seeded frame 600. The whole world (333 folders, 3401 pages) was not run: at about 5 s a page that is roughly 4–5 hours of capture, and most older folders predate the fixed-frame format. Frozen pages are not edited; findings are recorded here.

| shelf | pages flagged |
|---|---|
| XXIX superconductivity | 11 |
| XXX quantum Hall | 8 |
| XXXI the 2019 SI | 2 |
| XXXII constancy | 14, then 3 once faint ornament text was excluded |
| XXXIII g−2 | 2 |
| XXXIV hydrogen | 3 |
| XXXV antimatter | 4 |
| XXXVI neutrino | 3 |
| XXXVII dark matter | 2 |
| XXXVIII dark energy | 0 (built with the gate) |

## Spot-check by eye (10 flags)

| page | gate said | by eye |
|---|---|---|
| superconductivity 07 josephson-volt | wave and box cross the formula label | true |
| superconductivity 12 hydride-high-pressure | anvil outline through the label | true |
| quantum Hall 02 cyclotron-orbits | "n=2" on "n=3" | true |
| quantum Hall 08 graphene-room-temperature | honeycomb through the label | true |
| quantum Hall 12 kibble-kilogram | balance beam through the formula | true |
| superconductivity 01 meissner-london-depth | field line within the label box | false (near miss) |
| superconductivity 05 flux-quantum-pairs | line within "Φ = 1 Φ₀" | false (near miss) |
| the SI 03 planck-kilogram | "1 kg" on the cube | false (the label is meant to sit on its object) |
| constancy 02, 06 | ornament letters on the captions | false (faint ornament text; now excluded) |

Five true, five false in this sample: a false-alarm rate of about 50% before the ornament fix. After it, the two constancy flags no longer occur; the remaining false alarms are near misses and labels written on their own object.

## Gaps found while fixing shelf XXXIX

- A large filled sector (the Auger sky disc) under a label was not seen: filled arcs count only as dots.
- Two small labels overlapping by less than a quarter of the smaller box were not flagged ("magnetar" on "field B").
Both were fixed by eye before freezing.

## v0+108 · 2026-12-09 · fixes 39.1 and 39.2, and the same sample re-measured (appended)

- 39.1: filled arcs of radius 8 px or more now count as discs, and a label with 4 or more of its 15 sample points inside one is "text on a block"; label-on-label now fires above 10% of the smaller box (was 25%). Known-bad copies of the two shelf XXXIX pages as they were before the hand fixes both fail: the Auger label on the sky disc (8/15 points) and "magnetar" on the Hillas title. The finished cosmic-ray shelf still passes.
- 39.2: a label drawn with a leading U+2060 (word joiner, invisible) is marked as sitting on its own object and skips the block, line and dot tests. Frozen pages cannot be edited, so `tests/overlap_allow.json` lists reviewed findings by folder, page and label; it holds one entry, the SI shelf's "1 kg" on the cube. (The kilogram label on the quantum-Hall Kibble page is a true overlap and is not listed.)
- Re-measured on the same ten flags: the five true ones still fire; the two constancy ornament flags and the "1 kg" flag no longer do; the two near misses (superconductivity 01 and 05, a line within 2 px of a label) still fire. Three false out of eight: about 38%, down from 50%, but not yet well under it.
- The new shelf XL (space weather) was built under these rules; the gate stopped its first build on a real collision (the 774 label running into the tree-ring rings).

## v0+109 · 2026-12-09 · fixes 40.1, 40.2, 40.3 (appended)

- 40.1: a line now counts only inside a label's glyph core (the text box minus 22% top and bottom, no margin). Same ten-flag sample: both superconductivity near misses (01, 05) clear, so 0 of the 4 remaining flags are false. The cost: the hydride page 12 flag, a true overlap, no longer fires (4 of 5 true flags caught). At a 15% trim the Meissner false alarm returns and hydride is still missed, so the loss comes from dropping the margin, not from the trim; kept at 22%.
- The trade showed up on the next shelf: on lightning page 07 a thin curve clipped two labels and the gate passed them; both were moved by eye. The thunder rings on page 05 crossed two labels while fading below the gate's 20% opacity floor; also fixed by eye.
- 40.2: a drawing may set `window.__count = {word: n}`; the gate requires a label containing "n word". Known-bad: the space-weather Starlink drawing with the old `(i*7)%49` reports 42 lost and 7 kept and FAILS; the fixed copy passes. Lightning page 06 reports its 4 strokes.
- 40.3: `wrap_gate.py` follows the chain of pages files and refuses a saved wrapper name used anywhere up it. Known-bad: the space-weather pages with `_sv32` are refused with a message, before anything renders.
- 39.3 in real use: the first lightning build stopped at hub wiring (a plain apostrophe in the spec's ELI5 broke a single-quoted script string) and undid its own 31 paths.
