# fix 40.3: every pages file in the exec chain may wrap a house function (slot_svg and friends) under a saved name;
# a saved name reused anywhere up the chain makes the wrapper call itself forever. Refuse that before anything renders.
import re, sys, os
def chain(path, seen=None):
    seen = seen or []
    if path in seen or not os.path.exists(path): return seen
    seen.append(path); src = open(path, encoding='utf-8').read()
    m = re.search(r"exec\(open\('([^']+_pages\.py)'", src)
    return chain(m.group(1), seen) if m else seen
def saved_names(path):
    src = open(path, encoding='utf-8').read()
    return re.findall(r"^(_\w+)\s*=\s*(slot_svg|sp|DN|DC|TL)\s*$", src, re.M)
def check(pages):
    files = chain(pages); own = saved_names(files[0]); clash = []
    for name, fn in own:
        for f in files[1:]:
            if any(n == name for n, _ in saved_names(f)): clash.append((name, fn, os.path.basename(f)))
    return clash, len(files)
if __name__ == '__main__':
    clash, n = check(sys.argv[1])
    if clash:
        sys.exit('WRAPPER GATE FAILED: ' + '; '.join(f'{a} (saving {b}) is already used in {c}, so the wrapper would call itself' for a, b, c in clash))
    print(f'WRAPPER GATE: PASS ({n} files in the exec chain, no saved name reused)')
