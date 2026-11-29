import os, re, sys, collections
root = sys.argv[1]
lib = os.path.join(root, 'src/lib')
ORDER = ['log','diagnostics','(root)/escape','(root)/dev-flag','content','github','nav','auth','auth-crypto','islands','media','render','site','delivery','cloudflare','(root)/env','(root)/email','sveltekit','admin-toolkit','admin','public','design','guidance','vite','reproductions','audit','(root)/ambient','(root)/index','(root)/internal']
rank = {n:i for i,n in enumerate(ORDER)}
imp = re.compile(r'''(?:import|export)\s+(type\s+)?(?:[^'";]*?\sfrom\s+)?['"](\.{1,2}/[^'"]+)['"]''', re.S)
def top(p):
    rel = os.path.relpath(p, lib); parts = rel.split(os.sep)
    return parts[0] if len(parts) > 1 else '(root)/' + parts[0].rsplit('.',1)[0]
up = collections.defaultdict(list); unknown=set(); total=0
for d, _, fs in os.walk(lib):
    for f in fs:
        if not f.endswith(('.ts', '.svelte', '.js')): continue
        if '.test.' in f: continue
        p = os.path.join(d, f); src = open(p, encoding='utf8').read()
        for m in imp.finditer(src):
            t = os.path.normpath(os.path.join(d, m.group(2)))
            if not t.startswith(lib): continue
            a, b = top(p), top(t)
            if a == b: continue
            for x in (a,b):
                if x not in rank: unknown.add(x)
            if a in rank and b in rank and rank[a] < rank[b]:
                up[(a,b)].append((os.path.relpath(p, lib), os.path.relpath(t, lib), 'type' if m.group(1) else 'value')); total+=1
print('unknown', sorted(unknown)); print('upward imports', total, 'in', len({x[0] for v in up.values() for x in v}), 'files')
for k in sorted(up, key=lambda k:(rank[k[0]],rank[k[1]])):
    print(k[0],'->',k[1],len(up[k]))
    if len(sys.argv)>2:
        for x in up[k]: print('   ',x)
