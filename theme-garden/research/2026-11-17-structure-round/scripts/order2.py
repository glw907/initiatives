"""Count imports in src/lib that point up the design's dependency order.

Follows static imports and re-exports, `import('...')` type and value forms, and
imports of the package by its own name. Usage: order2.py <repo> [-v]
"""
import collections
import json
import os
import re
import sys

root = sys.argv[1]
lib = os.path.join(root, 'src/lib')
ROWS = [
    ['log', '(root)/escape', '(root)/dev-flag'],
    ['diagnostics'], ['content'], ['github'], ['nav'], ['auth'], ['islands'], ['media'],
    ['render'], ['site'], ['delivery'], ['cloudflare'], ['(root)/env', '(root)/email'],
    ['sveltekit'], ['admin-toolkit'], ['admin'], ['public'],
    ['vite'], ['guidance'], ['reproductions'], ['design'], ['audit'],
    ['(root)/index', '(root)/internal', '(root)/ambient', 'auth-crypto'],
]
rank = {n: i for i, row in enumerate(ROWS) for n in row}
STATIC = re.compile(r'''(?:import|export)\s+(?:type\s+)?(?:[^'";]*?\sfrom\s+)?['"]([^'"]+)['"]''', re.S)
DYNAMIC = re.compile(r'''import\(\s*['"]([^'"]+)['"]\s*\)''')
exports = json.load(open(os.path.join(root, 'package.json'))).get('exports', {})
NAME = json.load(open(os.path.join(root, 'package.json')))['name']


def top(path):
    parts = os.path.relpath(path, lib).split(os.sep)
    return parts[0] if len(parts) > 1 else '(root)/' + parts[0].rsplit('.', 1)[0]


def resolve(spec, here):
    if spec.startswith('.'):
        t = os.path.normpath(os.path.join(here, spec))
        return t if t.startswith(lib) else None
    if spec == NAME or spec.startswith(NAME + '/'):
        sub = '.' + spec[len(NAME):]
        target = exports.get(sub)
        while isinstance(target, dict):
            target = target.get('svelte') or target.get('default') or target.get('import') or target.get('types')
        if not isinstance(target, str):
            return None
        return os.path.join(lib, re.sub(r'^\./dist/', '', target))
    return None


up = collections.defaultdict(list)
unknown = set()
for d, _, files in os.walk(lib):
    for f in files:
        if not f.endswith(('.ts', '.svelte', '.js')) or '.test.' in f:
            continue
        p = os.path.join(d, f)
        src = open(p, encoding='utf8').read()
        for kind, rx in (('static', STATIC), ('dynamic', DYNAMIC)):
            for m in rx.finditer(src):
                t = resolve(m.group(1), d)
                if not t:
                    continue
                a, b = top(p), top(t)
                if a == b:
                    continue
                unknown.update(x for x in (a, b) if x not in rank)
                if a in rank and b in rank and rank[a] < rank[b]:
                    line = src.count('\n', 0, m.start()) + 1
                    up[(a, b)].append((os.path.relpath(p, lib), line, os.path.relpath(t, lib), kind))
total = sum(len(v) for v in up.values())
print('unknown', sorted(unknown))
print(total, 'upward imports in', len({x[0] for v in up.values() for x in v}), 'files,', len(up), 'folder pairs')
for k in sorted(up, key=lambda k: (rank[k[0]], rank[k[1]])):
    print(k[0], '->', k[1], len(up[k]))
    if len(sys.argv) > 2:
        for x in sorted(set(up[k])):
            print('   ', *x)
