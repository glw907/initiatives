import pickle,statistics as S,collections as C,json,os,glob
D=pickle.load(open('d.pkl','rb'));sess=D['sess'];subs=D['subs']
def pct(a,p):
    a=sorted(a);return a[min(len(a)-1,int(len(a)*p))] if a else 0
def st(a):return f"med {pct(a,.5):,.0f} p90 {pct(a,.9):,.0f} max {max(a) if a else 0:,.0f}"
ctx=lambda u:u['input_tokens']+u['cache_read_input_tokens']+u['cache_creation_input_tokens']
print('files',D['nfiles'],'sessions',len(sess),'subs',len(subs),'main turns',sum(len(s['msgs']) for s in sess.values()),'sub turns',sum(len(s['msgs']) for s in subs))
pc=C.Counter();pt=C.Counter();ps=C.Counter()
for s in sess.values():pc[s['proj']]+=1;pt[s['proj']]+=len(s['msgs'])
for s in subs:ps[s['proj']]+=1
for p,n in pc.most_common(10):print(' ',p[-40:],n,'sess',pt[p],'turns',ps[p],'subs')
def agg(items):
    r=C.defaultdict(lambda:C.Counter())
    for e in items:
        u=e['u'];m=e['model'] or '?'
        r[m]['in']+=u['input_tokens'];r[m]['cw']+=u['cache_creation_input_tokens'];r[m]['w1h']+=u['w1h'];r[m]['cr']+=u['cache_read_input_tokens'];r[m]['out']+=u['output_tokens'];r[m]['think']+=u['think'];r[m]['n']+=1
    return r
for name,items in(('MAIN',[e for s in sess.values() for e in s['msgs']]),('SUB',[e for s in subs for e in s['msgs']])):
    r=agg(items);tot=C.Counter()
    for m,c in r.items():tot.update(c)
    print(name)
    for m,c in sorted(r.items(),key=lambda x:-x[1]['cr']):
        w=c['in']+1.25*(c['cw']-c['w1h'])+2*c['w1h']+.1*c['cr']+5*c['out']
        print(f"  {m[:28]:28} turns {c['n']:>6} in {c['in']:>10,} cw {c['cw']:>13,} cr {c['cr']:>15,} out {c['out']:>11,} think {c['think']:,} wt {w/1e6:,.0f}M")
    print('  TOTAL in %d cw %d (1h %d) cr %d out %d think %d'%tuple(tot[k] for k in('in','cw','w1h','cr','out','think')))
    cw=tot['in']+1.25*(tot['cw']-tot['w1h'])+2*tot['w1h'];print('  weighted shares: fresh in %.1f%% write %.1f%% read %.1f%% out %.1f%%'%tuple(100*x/(tot['in']+1.25*(tot['cw']-tot['w1h'])+2*tot['w1h']+.1*tot['cr']+5*tot['out']) for x in(tot['in'],1.25*(tot['cw']-tot['w1h'])+2*tot['w1h'],.1*tot['cr'],5*tot['out'])))
# session shape
L=[(sid,s,len(s['msgs']),max(ctx(e['u']) for e in s['msgs']),sum(e['u']['cache_read_input_tokens'] for e in s['msgs'])) for sid,s in sess.items()]
print('turns',st([x[2] for x in L]));print('peak ctx',st([x[3] for x in L]));print('dur min',st([x[1]['dur']/60 for x in L]))
print('>200K',sum(x[3]>200000 for x in L),'>400K',sum(x[3]>400000 for x in L),'>800K',sum(x[3]>800000 for x in L),'compact',D['compact'])
L.sort(key=lambda x:-x[4]);tot=sum(x[4] for x in L);n=max(1,len(L)//10)
print('top10pct sessions (%d) cache-read share %.1f%%; top10 share %.1f%%'%(n,100*sum(x[4] for x in L[:n])/tot,100*sum(x[4] for x in L[:10])/tot))
for x in L[:10]:print('  ',x[1]['proj'][-30:],'turns',x[2],'dur_h %.1f'%(x[1]['dur']/3600),'peak',x[3],'cr %.0fM'%(x[4]/1e6))
# first turn
fp=C.defaultdict(list)
for s in sess.values():fp[s['proj']].append(ctx(s['msgs'][0]['u']))
allf=[v for a in fp.values() for v in a];print('first-turn ctx',st(allf))
for p,n in pc.most_common(10):print('  ',p[-35:],int(S.median(fp[p])),len(fp[p]))
print('SKILLS',json.dumps(D['skills'].most_common()))
print('AGENT types',D['atype'].most_common(),'models',D['amodel'].most_common())
bt=C.defaultdict(list)
for s in subs:bt[D['ag_type'].get(s['aid'],'unmapped')].append(sum(sum((e['u'][k]) for k in('input_tokens','cache_creation_input_tokens','cache_read_input_tokens','output_tokens')) for e in s['msgs']))
for k,v in sorted(bt.items(),key=lambda x:-len(x[1])):print('  sub',k,len(v),st(v),'sum %.0fM'%(sum(v)/1e6))
wf=D['wf'];print('workflow sessions',len(wf),'agents spawned in those',sum(D['sess_agents'][w] for w in wf))
print('MCP',D['mcp'].most_common(),'ToolSearch',D['ts'])
tc=C.Counter()
for (sub,n),c in D['tools'].items():tc[n]+=c
print('TOOLS',tc.most_common(25),'main-only top',C.Counter({n:c for (s,n),c in D['tools'].items() if not s}).most_common(5))
print('BASH',D['bashw'].most_common(30))
print('ATT',D['attc'],'ERR',D['hookerr'],'HOOKNAMES',D['hookname'].most_common(12))
print('RESBYTES',[(k,v//1000) for k,v in D['resbytes'].most_common(12)])
for b in D['bigres']:print('  ',b)
print('EFFORT',D['effort'],D['pereff'])
for p in(os.path.expanduser('~/.local/state'),os.path.expanduser('~/.claude/state')):
    print(p,os.listdir(p) if os.path.isdir(p) else None)
