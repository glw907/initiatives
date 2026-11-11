import json,glob,os,time,re,collections as C,statistics as S
P=os.path.expanduser('~/.claude/projects');now=time.time()
files=[f for f in glob.glob(P+'/**/*.jsonl',recursive=True) if now-os.path.getmtime(f)<30*86400]
def ts(s):
    from datetime import datetime
    return datetime.fromisoformat(s.replace('Z','+00:00')).timestamp()
sess={}  # sid -> dict
subs=[] 
ag_type={}
tools=C.Counter();bashw=C.Counter();skills=C.Counter();atype=C.Counter();amodel=C.Counter();mcp=C.Counter();ts_calls=0
resbytes=C.Counter();bigres=[];attc=C.Counter();hookerr=C.Counter();hookname=C.Counter()
wf_sessions=set();sess_agents=C.Counter();compact=0;effort=C.Counter();pereff=C.Counter();modelmain=C.Counter()
think=C.Counter()
def pct(a,p):
    a=sorted(a);return a[min(len(a)-1,int(len(a)*p))] if a else 0
for f in files:
    rel=os.path.relpath(f,P);parts=rel.split(os.sep);proj=parts[0]
    issub='/subagents/' in f or os.path.basename(f).startswith('agent-')
    sid=None;msgs={};first=last=None;uses={};
    for l in open(f,errors='replace'):
        try:d=json.loads(l)
        except:continue
        t=d.get('type')
        if sid is None:sid=d.get('sessionId')
        if 'timestamp' in d:
            try:
                x=ts(d['timestamp']);first=x if first is None else min(first,x);last=x if last is None else max(last,x)
            except:pass
        if t=='system' and d.get('subtype')=='compact_boundary':compact+=1
        if t=='attachment':
            at=d['attachment'].get('type','');
            if 'hook' in at:attc[at]+=1
        if t=='assistant':
            m=d.get('message',{});mid=m.get('id');u=m.get('usage') or {}
            if mid:
                e=msgs.setdefault(mid,{'model':m.get('model'),'u':{}})
                for k in('input_tokens','cache_creation_input_tokens','cache_read_input_tokens','output_tokens'):
                    e['u'][k]=max(e['u'].get(k,0),u.get(k,0) or 0)
                cc=u.get('cache_creation') or {}
                e['u']['w1h']=max(e['u'].get('w1h',0),cc.get('ephemeral_1h_input_tokens',0) or 0)
                e['u']['think']=max(e['u'].get('think',0),(u.get('output_tokens_details') or {}).get('thinking_tokens',0) or 0)
                e.setdefault('order',len(msgs));e.setdefault('ts',d.get('timestamp'))
                if not issub:
                    effort[d.get('effort')]+=1;pereff[str(d.get('perTurnEffort'))]+=1
            for b in m.get('content',[]) if isinstance(m.get('content'),list) else []:
                if b.get('type')=='tool_use':
                    n=b['name'];i=b.get('input') or {}
                    if mid and (mid,b['id']) in uses:continue
                    uses[(mid,b['id'])]=1
                    tools[(issub,n)]+=1
                    tgt=(i.get('command') or i.get('file_path') or i.get('pattern') or i.get('skill') or '')
                    uses[b['id']]=(n,str(tgt)[:80])
                    if n=='Bash':
                        c=(i.get('command') or '').strip();w=re.split(r'\s+',c)[0] if c else ''
                        bashw[w]+=1
                    if n=='Skill':skills[i.get('skill')]+=1
                    if n in('Agent','Task'):
                        atype[i.get('subagent_type')]+=1;amodel[i.get('model')]+=1;sess_agents[sid]+=1
                        uses[b['id']]=(n,'AG:'+str(i.get('subagent_type')))
                    if n=='Workflow':wf_sessions.add(sid)
                    if n=='ToolSearch':ts_calls+=1
                    if n.startswith('mcp__'):mcp[n.split('__')[1]]+=1
        if t=='user':
            c=d.get('message',{}).get('content')
            tur=d.get('toolUseResult')
            if isinstance(c,list):
                for b in c:
                    if b.get('type')=='tool_result':
                        tid=b.get('tool_use_id');nm,tg=uses.get(tid,('?',''))
                        cc=b.get('content');
                        txt=cc if isinstance(cc,str) else ' '.join(x.get('text','') for x in cc if isinstance(x,dict)) if isinstance(cc,list) else ''
                        sz=len(txt.encode('utf8','ignore'))
                        resbytes[nm]+=sz;bigres.append((sz,nm,tg))
                        if len(bigres)>5000:bigres.sort(reverse=True);del bigres[100:]
                        if isinstance(tur,dict) and tur.get('agentId') and nm=='Agent':ag_type[tur['agentId']]=tg[3:]
                        if b.get('is_error') or 'PreToolUse' in txt[:300]:
                            lo=txt[:600].lower()
                            if 'hook' in lo or 'pretooluse' in lo:
                                hookerr['hook']+=1
                                for mm in set(re.findall(r'(claude-[\w-]+|[\w-]+\.sh)',txt[:600])):hookname[mm]+=1
                            elif 'denied' in lo or "doesn't want" in lo or 'permission' in lo:hookerr['permission/denied']+=1
                            else:hookerr['other_error']+=1
    if not msgs:continue
    mm=sorted(msgs.values(),key=lambda e:e['order'])
    if issub:
        aid=os.path.basename(f)[6:-6]
        subs.append(dict(proj=proj,aid=aid,msgs=mm,sid=sid))
    else:
        sess[sid]=dict(proj=proj,msgs=mm,dur=(last-first) if first else 0,sid=sid)
import pickle;pickle.dump(dict(sess=sess,subs=subs,ag_type=ag_type,tools=tools,bashw=bashw,skills=skills,atype=atype,amodel=amodel,mcp=mcp,ts=ts_calls,resbytes=resbytes,bigres=sorted(bigres,reverse=True)[:15],attc=attc,hookerr=hookerr,hookname=hookname,wf=wf_sessions,sess_agents=sess_agents,compact=compact,effort=effort,pereff=pereff,nfiles=len(files)),open('d.pkl','wb'))
