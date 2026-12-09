# workshop · how the shelves are made (v0+109, 2026-12-09, appended)

Everything that builds and checks the shelves, copied in as it stood on 2026-12-09.

- `gen/`: the page sources (`*_pages.py`), the check libraries (`*lib.js`), the generator `gen_shelf.py`, the hub wiring
  (`make_add.py`, `add_template.txt`) and the gates (`topic_gate.py`, `wrap_gate.py`, `critic_tpl.py`, `ref_gate.js`, `vis_check.py`).
- `tests/`: `build_shelf.sh` (one shelf, gate by gate), `snap.py` (the fixed-frame screenshot, overlap gate and count gate),
  the planted-fault tests `t_*.js`, the hub specs `add_spec_*.json`, and the shoot / ledger / hub scripts per shelf.

These scripts were written to run in one particular workspace: paths begin `/home/claude/...` and are not portable yet.
They are here so every gate that stamped a page LIT can be read.

**Like you're five:** this folder is the workshop behind the shop. The pages out front are the toys; these are the
machines that make them and the testers that try to break every toy before it goes on the shelf.
