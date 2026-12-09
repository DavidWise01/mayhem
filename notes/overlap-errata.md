# Overlaps found on frozen shelves by the overlap gate (fix 36.2), 2026-12-09

The gate runs on the fixed, seeded frame 600 and flags a label on another label, or a label on a solid block. Frozen pages are not edited; the findings are recorded here.

| shelf | page | finding | note |
|---|---|---|---|
| XXXIV hydrogen | 02 bohr-hydrogen-ladder | text on text: "n = 4" / "n = 5" | the upper rungs crowd together, as they do in the atom; the labels collide |
| XXXIV hydrogen | 07 rydberg-and-proton-radius | text on a block: "R∞" (15/15) | the label sits on its own bar; possibly intended |
| XXXIV hydrogen | 14 critic-of-hydrogen | "one line, two unknowns" on tile 9 | the same fault later caught by eye on the antimatter and neutrino critics |
| XXXIII g−2 | 14 critic-of-g-minus-2 | "thirteen digits, one α" on tile 9 | same |
| XXXV antimatter | — | clear | fixed by eye before freezing |

What the gate cannot see yet: labels over lines and over round dots (only filled polygons count as blocks). Two such cases on the dark-matter shelf were caught by eye and fixed before freezing (pages 02 and 10).

## Appended 2026-12-09 · the gate now sees lines and dots (fix 37.1)

Marks drawn at 20% opacity or more now count, and a label is flagged when more than 12 px (or a tenth of its width) of a stroked line or ring passes within 2 px of it, or when two or more filled dots sit under it.

| shelf | page | finding |
|---|---|---|
| XXXVII dark matter | 06 structure-growth-head-start | the gold "atoms alone" line runs through its own label (45 px) |
| XXXVI neutrino | 01 pauli-beta-spectrum | the spectrum curve crosses "measured: a smooth spread" (34 px) |
| XXXVI neutrino | 02 cowan-reines-reactor | the tank's bottom edge runs through "water + cadmium"; the tank edge crosses "flash 2" |
| XXXV antimatter | 01 dirac-negative-energy | both energy branches cross their labels |
| XXXV antimatter | 14 critic-of-antimatter | tile edges cross the accepted-claims text |
| XXXVII dark matter | 10 (before it froze) | the known-bad copy with "seen: 1" over the dots was flagged (3 dots) |

The earlier eye-fix on dark matter page 02 was a near miss, not an overlap: the curve passes within a few pixels of the label but not through it, and the gate rightly calls it clear.
