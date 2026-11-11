"""Count Bash calls that start with grep or rg, per session, over the last 30 days."""
import json, pathlib, re, statistics, sys, time

ROOT = pathlib.Path.home() / ".claude" / "projects"
GROUPS = {
    "ts-svelte": ["cairn-cms", "ecxc-ski", "907-life", "aksailingclub-org", "cairn-pub", "phonebook"],
    "go": ["poplar", "dubplate"],
}
CUTOFF = time.time() - 30 * 86400
START = re.compile(r"^\s*(grep|rg)\b")

def count(path):
    bash = hits = greptool = lsp = 0
    try:
        with path.open(errors="replace") as fh:
            for line in fh:
                if '"tool_use"' not in line:
                    continue
                try:
                    rec = json.loads(line)
                except ValueError:
                    continue
                content = (rec.get("message") or {}).get("content")
                if not isinstance(content, list):
                    continue
                for part in content:
                    if not isinstance(part, dict) or part.get("type") != "tool_use":
                        continue
                    name = part.get("name")
                    if name == "Bash":
                        bash += 1
                        cmd = (part.get("input") or {}).get("command") or ""
                        if START.match(cmd):
                            hits += 1
                    elif name == "Grep":
                        greptool += 1
                    elif name == "LSP":
                        lsp += 1
    except OSError:
        pass
    return bash, hits, greptool, lsp

for group, repos in GROUPS.items():
    per_session = []
    tot_bash = tot_grep_tool = tot_lsp = 0
    by_repo = {}
    for repo in repos:
        prefix = f"-var-home-glw907-Projects-{repo}"
        for d in ROOT.iterdir():
            if not (d.name == prefix or d.name.startswith(prefix + "--claude-worktrees")):
                continue
            for f in d.glob("*.jsonl"):
                if f.stat().st_mtime < CUTOFF:
                    continue
                b, h, g, l = count(f)
                sub = d / f.stem
                if sub.is_dir():
                    for sf in sub.rglob("*.jsonl"):
                        b2, h2, g2, l2 = count(sf)
                        b += b2; h += h2; g += g2; l += l2
                per_session.append(h)
                tot_bash += b; tot_grep_tool += g; tot_lsp += l
                r = by_repo.setdefault(repo, [0, 0])
                r[0] += 1; r[1] += h
    n = len(per_session)
    total = sum(per_session)
    print(f"{group}: sessions={n} bash_grep_or_rg={total} mean={total / n if n else 0:.1f} "
          f"median={statistics.median(per_session) if n else 0} "
          f"sessions_with_any={sum(1 for x in per_session if x)} "
          f"all_bash={tot_bash} grep_tool={tot_grep_tool} lsp_tool={tot_lsp}")
    for repo, (s, h) in sorted(by_repo.items()):
        print(f"  {repo}: sessions={s} hits={h}")
