import os, re, sys, collections
root = sys.argv[1]
lib = os.path.join(root, 'src/lib')
imp = re.compile(r'''(?:import|export)\s+(type\s+)?(?:[^'";]*?\sfrom\s+)?['"](\.{1,2}/[^'"]+)['"]''', re.S)
edges = collections.defaultdict(list)  # (a,b) -> [(file, target, typeonly)]
def top(p):
    rel = os.path.relpath(p, lib)
    parts = rel.split(os.sep)
    return parts[0] if len(parts) > 1 else '(root)/' + parts[0]
for d, _, fs in os.walk(lib):
    for f in fs:
        if not f.endswith(('.ts', '.svelte', '.js')): continue
        p = os.path.join(d, f)
        src = open(p, encoding='utf8').read()
        for m in imp.finditer(src):
            t = os.path.normpath(os.path.join(d, m.group(2)))
            if not t.startswith(lib): continue
            a, b = top(p), top(t)
            if a != b:
                edges[(a, b)].append((os.path.relpath(p, lib), os.path.relpath(t, lib), bool(m.group(1))))
mode = sys.argv[2] if len(sys.argv) > 2 else 'summary'
if mode == 'summary':
    for (a, b), v in sorted(edges.items()):
        to = sum(1 for x in v if x[2])
        print(f'{a} -> {b}: {len(v)} ({to} type-only stmt)')
else:
    a, b = sys.argv[2], sys.argv[3]
    for x in edges.get((a, b), []):
        print(x)
