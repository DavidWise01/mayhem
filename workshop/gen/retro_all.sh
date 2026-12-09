set -e
run(){ python3 dump_pages.py $2 /tmp/rt_$1.json >/dev/null 2>&1 || { echo "$1: DUMP FAILED"; return; }; node retro_trace.js $3 /tmp/rt_$1.json /home/claude/tests/$4 repo/spheres/$1 repo/spheres/$1/numtrace_auto.json || echo "$1: TRACE FAILED"; }
run cellwar cellwar_pages.py cellwarlib.js t_cellwar.js
run chemwar chemwar_pages.py chemwarlib.js t_chemwar.js
run chem3 chem3_pages.py chem3lib.js t_chem3.js
run magic magic_pages.py magiclib.js t_magic.js
run walkup walkup_pages.py walkuplib.js t_walkup.js
run fast fast_pages.py fastlib.js t_fast.js
run uue uue_pages.py uuelib.js t_uue.js
run foundations planck_pages.py foundlib.js t_found.js
run horizon horizon_pages.py horizonlib.js t_horizon.js
run hawking hawking_pages.py hawkinglib.js t_hawking.js
run maxwell maxwell_pages.py maxwelllib.js t_maxwell.js
run pauli pauli_pages.py paulilib.js t_pauli.js
run heisenberg heisenberg_pages.py heisenberglib.js t_heisenberg.js
run dirac dirac_pages.py diraclib.js t_dirac.js
