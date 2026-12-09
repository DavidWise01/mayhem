# Topic repeats among frozen shelves (fix 38.1), 2026-12-09

The topic gate compares a shelf's pages with every frozen shelf by distinctive slug stems and check names, and refuses a new shelf when more than 3 pages repeat one earlier shelf, unless the repeat is stated. Run backward over recent shelves it finds:

| shelf | repeats | pages | note |
|---|---|---|---|
| XXXVIII dark energy | the expansion shelf (cosmos) | 9 by the gate, 7 by eye | stated as a revisit on the shelf itself |
| XXXIV hydrogen | XXXIII g−2 | 7 | Lamb shift, Dirac levels, proton radius, Bohr ladder: hydrogen was built straight after g−2 |
| XXXV antimatter | the Dirac shelf | 5 | Anderson’s track, annihilation light, the 511 keV line |
| XXXVII dark matter | the Big Bang shelf | 2 | under the limit |

The gate now runs in the generator; a deliberate revisit is declared with TOPIC_REVISIT.
