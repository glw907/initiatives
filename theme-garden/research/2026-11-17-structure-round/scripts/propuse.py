import re, subprocess, sys, os
root = sys.argv[1]
os.chdir(root)
files = subprocess.run(['git','ls-files','src/lib','src/tests','examples/showcase/src','templates/waymark/src'],capture_output=True,text=True).stdout.split()
files=[f for f in files if f.endswith('.svelte') or f.endswith('.ts')]
texts={f:open(f,encoding='utf-8',errors='ignore').read() for f in files}
comps={}
for f in files:
    if not f.endswith('.svelte'): continue
    if not (f.startswith('src/lib/admin') or f.startswith('src/lib/public') or f.startswith('src/lib/reproductions')): continue
    t=texts[f]
    m=re.search(r'interface Props[^{]*\{(.*?)\n  \}', t, re.S)
    if not m: continue
    body=m.group(1)
    props=re.findall(r'^\s{4}([a-zA-Z_][a-zA-Z0-9_]*)\??\s*:', body, re.M)
    comps[f]=props
for f,props in sorted(comps.items()):
    name=os.path.basename(f)[:-7]
    # find tag usages <Name ...> across files (multi-line, up to matching >) naive
    pat=re.compile(r'<'+name+r'\b(.*?)(/?>)', re.S)
    uses=[]
    for g,t in texts.items():
        if g==f: continue
        for m in pat.finditer(t):
            uses.append((g,m.group(1)))
    # render(Name, {...}) in tests
    rpat=re.compile(r'render\(\s*'+name+r'\b')
    testuse=[g for g,t in texts.items() if rpat.search(t)]
    unused=[]
    for p in props:
        if p in ('children',): continue
        libhit=any(re.search(r'(\b'+p+r'\s*=|\{'+p+r'\}|bind:'+p+r'\b|\{\.\.\.)',a) for g,a in uses if not g.startswith('src/tests'))
        testhit=any(re.search(r'\b'+p+r'\b',texts[g]) for g in testuse) or any(re.search(r'(\b'+p+r'\s*=|\{'+p+r'\})',a) for g,a in uses if g.startswith('src/tests'))
        if not libhit:
            unused.append(p+('(tests)' if testhit else ''))
    nlib=len([u for u in uses if not u[0].startswith('src/tests')])
    if unused: print(f"{f} [lib uses={nlib}, test renders={len(testuse)}]: {' '.join(unused)}")
