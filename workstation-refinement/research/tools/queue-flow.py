import json, os, glob, statistics as st, collections, datetime as dt, sys

root = os.path.expanduser("~/.local/state/approval-queue")
def P(t): return dt.datetime.strptime(t, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc)

log = []
for line in open(f"{root}/decisions.jsonl"):
    try: log.append(json.loads(line))
    except Exception: pass
first_time = {}
for l in log:
    first_time.setdefault(l.get("packet"), l.get("time"))

items = []
for d in sorted(glob.glob(f"{root}/items/*/")):
    f = os.path.join(d, "item.json")
    if not os.path.exists(f): f = os.path.join(d, "item.json.gone")
    if not os.path.exists(f):
        items.append({"id": os.path.basename(d.rstrip('/')), "kind": "?retired"}); continue
    it = json.load(open(f))
    rec = {"id": it["id"], "kind": it["kind"], "created": it.get("created"), "ini": it.get("initiative"),
           "revises": "revises" in it, "amends": "amends" in it}
    dj = os.path.join(d, "decision.json")
    if os.path.exists(dj):
        try: dec = json.load(open(dj))
        except Exception: dec = {}
        rec["decision"] = dec.get("decision")
        rec["dtime"] = first_time.get(it["id"]) or dt.datetime.fromtimestamp(os.path.getmtime(dj), dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        rec["dec"] = dec
    elif os.path.exists(os.path.join(d, "deferred.json")):
        rec["decision"] = "defer-open"
    else:
        rec["decision"] = None
    if os.path.exists(os.path.join(d, "deferred.json")): rec["deferred"] = True
    pj = os.path.join(d, "packet.json")
    if os.path.exists(pj):
        p = json.load(open(pj))
        rec["asks"] = len(p.get("asks", []))
        rec["routine"] = len(p.get("routine", []))
        rec["parts"] = len(p.get("parts", []))
        rec["prs"] = sum(1 for x in p["parts"] if x["part"]["kind"] == "pr")
        rec["designs"] = sum(1 for x in p["parts"] if x["part"]["kind"] == "design")
        rec["steps"] = sum(1 for x in p["parts"] if x["part"]["kind"] == "step")
        rec["rules"] = [a.get("rule") for a in p.get("asks", [])]
        rec["md"] = os.path.getsize(os.path.join(d, "packet.md"))
    items.append(rec)

kinds = collections.Counter(i["kind"] for i in items)
print("items", len(items), kinds)
print("decisions", collections.Counter((i["kind"], i.get("decision")) for i in items))
print("deferred ever", sum(1 for i in items if i.get("deferred")))

# weekly
wk = collections.Counter()
for i in items:
    if i.get("created"): wk[P(i["created"]).strftime("%G-W%V")] += 1
print("per week", sorted(wk.items()))
pk = [i for i in items if i["kind"] == "packet"]
wkp = collections.Counter(P(i["created"]).strftime("%G-W%V") for i in pk)
print("packets per week", sorted(wkp.items()))

for k in ("asks", "routine", "parts", "prs", "designs", "steps", "md"):
    v = [i[k] for i in pk if k in i]
    print(k, "n", len(v), "mean %.2f" % st.mean(v), "median", st.median(v), "max", max(v), "sum", sum(v))
print("asks dist", collections.Counter(i["asks"] for i in pk))
print("rules", collections.Counter(r for i in pk for r in i["rules"]))

# latency
def q(v, p):
    v = sorted(v); return v[min(len(v)-1, int(p*len(v)))]
lat = []
for i in items:
    if i.get("dtime") and i.get("created") and i.get("decision") in ("approve", "reject"):
        h = (P(i["dtime"]) - P(i["created"])).total_seconds() / 3600
        # local Alaska time? use local tz of machine
        loc = P(i["created"]).astimezone()
        lat.append((h, i, loc))
hs = [x[0] for x in lat]
print("latency n", len(hs), "median h %.2f p90 %.2f max %.1f mean %.2f" % (st.median(hs), q(hs, .9), max(hs), st.mean(hs)))
print("tz", lat[0][2].tzinfo)
work = [h for h, i, loc in lat if loc.weekday() < 7 and 8 <= loc.hour < 21]
off = [h for h, i, loc in lat if not (8 <= loc.hour < 21)]
print("queued 08-21 local n", len(work), "median %.2f p90 %.2f" % (st.median(work), q(work, .9)))
print("queued 21-08 local n", len(off), "median %.2f p90 %.2f" % (st.median(off), q(off, .9)) if off else "")
print("over 1h", sum(h > 1 for h in hs), "over 4h", sum(h > 4 for h in hs), "over 8h", sum(h > 8 for h in hs), "under 15m", sum(h < .25 for h in hs))
print("sum wait hours", round(sum(hs), 1))
print("top waits", [(round(h, 1), i["id"], i["kind"]) for h, i, loc in sorted(lat, key=lambda x: -x[0])[:8]])
for kind in ("packet", "pr", "design", "docs", "triage"):
    v = [h for h, i, loc in lat if i["kind"] == kind]
    if v: print(" lat", kind, len(v), "median %.2f p90 %.2f" % (st.median(v), q(v, .9)))

# packets per initiative
ini = collections.Counter(i.get("ini") for i in pk)
print("packets per initiative", ini.most_common(15), "n initiatives", len(ini))
print("revisions", sum(i.get("revises",False) for i in items), "amends", sum(i.get("amends",False) for i in items))

# overrides from log
lanes = collections.Counter()
ov = collections.Counter()
for l in log:
    if "overridden" in l:
        lanes[l["lane"]] += 1
        if l["overridden"]: ov[l["lane"]] += 1
print("log lines with overridden by lane", lanes, "overridden", ov)
ask_lines = [l for l in log if l.get("lane") == "ask" and "overridden" in l]
print("ask overrides by rule", collections.Counter((l.get("rule"), l["overridden"]) for l in ask_lines))
print("log verdicts", collections.Counter((l.get("lane"), l.get("verdict")) for l in log))
print("log times range", log[0]["time"], log[-1]["time"])

# packet-level: did geoff change anything?
changed = 0; total = 0
bypkt = collections.defaultdict(list)
for l in log: bypkt[l.get("packet")].append(l)
for pid, ls in bypkt.items():
    if any("overridden" in l for l in ls):
        total += 1
        if any(l.get("overridden") for l in ls): changed += 1
print("approved packets with any override", changed, "of", total)
# rejects
rej = [i for i in pk if i.get("decision") == "reject"]
print("packet rejects", len(rej), "notes:", [ (i["id"], (i["dec"].get("note") or "")[:90]) for i in rej[:30]])

# refusals
refs = [json.loads(l) for l in open(f"{root}/refusals.jsonl") if l.strip()]
cats = collections.Counter()
for r in refs:
    d = r["defect"]
    key = ("pending" if "pending" in d else "source" if "source" in d else "already waiting" if "already in the waiting" in d else
           "What changed" if "What changed" in d else "gate-failed" if "gate-failed" in d else "Before merge" if "Before merge" in d else
           "title" if "title" in d.lower() else "brief" if "Brief" in d else "other")
    cats[key] += 1
print("refusals", len(refs), cats.most_common())
others = [r["defect"][:140] for r in refs if not any(w in r["defect"] for w in ("pending", "source", "already in", "What changed", "gate-failed", "Before merge"))]
print("other refusals sample", others[:15])
