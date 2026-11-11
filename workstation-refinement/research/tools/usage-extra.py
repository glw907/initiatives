import json,os,collections as C,time
f=os.path.expanduser('~/.local/state/claude-denials.jsonl');r=C.Counter();t=C.Counter();n=0;first=None
for l in open(f):
    try:d=json.loads(l)
    except:continue
    if d['ts']<'2026-10-11':continue
    n+=1;r[(d.get('reason') or '')[:70]]+=1;t[d.get('tool')]+=1
print(n,t.most_common(6));[print(c,k) for k,c in r.most_common(8)]
