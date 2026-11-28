# Checks behind the refinement plan

These are the checks run on 2026-11-28 for `../../specs/2026-11-28-process-refinement-spec.md`. The plan stays
short by keeping its evidence here. Commands ran in `~/.dotfiles` at `f5e3a7c9` unless a line says otherwise.
The one commit since, `3e46695a`, changes only `docs/STATUS.md`.

## What the first draft got wrong

The searches found three errors in the draft of `245cae3`, and the plan now corrects each.

- The draft dropped `worktree.baseRef` from the launch line. `claude/.claude/settings.json:8` sets `"baseRef":
  "head"` for every repo, and `claude/.claude/docs/claude-tooling.md:55` says a worktree branch then starts from
  the local `HEAD`. The launch line's `fresh` is what starts a task from the remote's default branch, so it
  stays.
- The draft said the busy check counts a finished session's row. `bin/.local/bin/claude-worktree-busy:76` already
  skips a row whose state is `done`, `stopped`, or `failed`. The false stop comes from the process check at lines
  41 to 57, which reads every command line in `/proc`. A finished row carries no `pid`: of 466 rows today, one
  has it, and that one is the live session.
- The draft gave the waiting report a shell test and no gate line. The gate runs a test only when
  `scripts/check.sh` names it. The pytest leg at line 149 lists each `bin/.local/bin` script by name, and
  `scripts/**` is Ask-only, which task 3 already is.

## Where each changed phrase lives

Each count is from `git grep -n -I` outside `BACKLOG.md`, `docs/specs`, `docs/plans`, and the evaluation runs.

| Phrase | Hits that a task changes | Hits left alone, and why |
| --- | --- | --- |
| `Built on` | `SKILL.md` 1, `references/chains.md` 2, `bin/.local/bin/claude-show-merge` 3 (4 with `built.on`, any case), `tests/test_claude_show_merge.py` 5 (6 any case) | 3 in past evaluation results, which are records |
| `refresh task` | `SKILL.md` 1 | none |
| `baseRef` | none | `SKILL.md` 4, which stay. 3 in `claude-show-merge` are the `baseRefName` field. The rest are research records. |
| `one-sentence` | `claude/.claude/CLAUDE.md` 2, at lines 12 and 113, and `SKILL.md` 1, at line 8 | research and evaluation records |
| `Direct changes` | `SKILL.md`, the section | `dotfiles-pass:46`, `claude-infra:43`, and `mail-tend:78` cite the section by name, and each stays true under the new rule |
| `claude-worktree-busy` | `SKILL.md:30`, the launch check, and `evals/evals.json:14` | `SKILL.md:227`, the pull after a merge; `scripts/check.sh` 2; the test file 3; `claude/.claude/CLAUDE.md:26`, `site-implementer.md:71`, and `engine-consult/SKILL.md:114`, each the check before a session enters a repo; `dotfiles-pass/SKILL.md:50`, a path list |
| `claude stop` | none today in the skill | records only |

Only `dotfiles-pass` lists paths that run unattended work. `cairn-pass` and `site-pass` hold no such list, so
the wording-only bar binds in the workstation repo and reads as general text elsewhere.

## The denials log

`~/.local/state/claude-denials.jsonl` holds 169 rows since 2026-11-01, 22 of them in `~/.dotfiles`.

- No row refuses `gate.sh`, `pytest`, `bash tests/*.test.sh`, `gh pr create`, `run_evals.py`, or `claude -p`.
- Every refused edit in `~/.dotfiles` was to a `settings.json`. None was to a skill or a hook script, and no task
  edits `settings.json`.
- `claude stop` was refused eight times in 30 days, once as a bare command on 2026-11-18. The reasons given were
  "Interfere With Workloads", "Destructive or Unwanted Actions", and "Undermining Oversight". It ran five times
  on 2026-11-28 with no refusal. `settings.json` has no allow rule for it.

## Today's output

| Check | Output |
| --- | --- |
| `python3 evals/run_evals.py --suite spec-writing --check-graders` | exit 0, judge cost $0.2996 |
| `python3 evals/run_evals.py --case N --model sonnet --state on --scratch <dir> --out <dir>`, N from 1 to 4 | each exits 0 and prints `"loaded": true`. Case 1 ran again exactly as the plan writes it. The exit code is 0 either way, so the printed field is the proof. |
| Case 5 | not run. It is a query that should not load the skill. |
| `uv run --with pytest --no-project python -m pytest tests/test_claude_show_merge.py -q` | `60 passed in 8.54s` |
| `bash tests/claude-worktree-busy.test.sh` | `OK: claude-worktree-busy` |
| `claude-show-merge --ask-only glw907/<repo>` for `dubplate`, household-it, cc-desk, and standards | exit 1 for each |
| `claude-show-merge --ask-only glw907/workstation` | prints 37 globs. `bin/.local/bin/claude-worktree-busy` is not among them, so task 2 can be Show. |
| `gh api repos/glw907/<repo> --jq .delete_branch_on_merge` | `true` for workstation and cairn-cms, `false` for `dubplate` |

## Session rows

Tasks 2 and 3 both read `claude agents --json`. These are the probes behind the shape they assume.

- `claude agents --json --all` prints 466 rows, each `done`, `failed`, or `stopped`. A background row reads
  `{"id": "1d0a9159", "cwd": "...", "kind": "background", "startedAt": 1795572961837, "sessionId":
  "1d0a9159-bb0e-4a42-923d-73c818b11108", "name": "server-access", "state": "stopped"}`. The `id` is the first
  eight characters of the `sessionId`.
- Without `--all`, the command lists live rows only. Today that is this session:
  `{"pid": 1011381, "kind": "interactive", "name": "initiatives-c9", "status": "busy"}`, with no `state`.
- This morning it also listed four `blocked` rows and one `working` row, with the same `id`, `name`, `kind`,
  `state`, `startedAt`, and `cwd`. None exists now to probe again.
- A transcript sits at `~/.claude/projects/<cwd with each / and . as ->/<sessionId>.jsonl`. The one checked is
  `-var-home-glw907-Projects-dubplate--claude-worktrees-server-access-2/c888f659-db37-43b0-9933-39c76ed02d84.jsonl`.

The leftover process was recorded once, this morning, before the cleanup. The `server-access` session's row read
`done`, and `claude-worktree-busy ~/Projects/dubplate` printed `busy: process 300896 has the path in its command
line`. The command line was:

```text
claude bg-pty-host --bg-pty-host /tmp/cc-daemon-1000/d297d206/pty/c888f659.sock 200 50 --
/var/home/linuxbrew/.linuxbrew/Caskroom/claude-code@latest/2.1.332/claude --session-id
c888f659-db37-43b0-9933-39c76ed02d84 --name server-access --model opus --effort high ... <the goal's text,
which holds /var/home/glw907/Projects/dubplate>
```

Its child, process 300908, held the path too. Both exited after `claude stop c888f659`, and the check then
exited 0. Today's live `claude` processes are two bare `claude` lines, the daemon, and two spare
`bg-pty-host` and `bg-spare` pairs. None holds a `--session-id` or a checkout's path.

The existing test case "claude process that is not daemon run" uses the command line `claude daemon status
<path>`. It holds no `--session-id`, so task 2's rule leaves it busy.

## The fresh read

A fresh reader on Fable at high read the plan as each build session would. Its findings, and the fix for each:

- The `Name:`, `Tier:`, and `Files:` lines sat in fenced blocks, and `claude-show-merge` skips fenced lines. They
  are plain lines now. The script's `task_section` reads all four tasks and finds `Tier: show` for `busy-check`.
- Three done items could not hold in a task's worktree: `command -v claude-waiting` (stow links the script only
  after the merge), `claude-show-merge --ask-only` (the copy on `PATH` is the main checkout's), and the
  evaluation case line (it lacked `--scratch` and `--out`). Each is rewritten.
- Task 2 told its session to read a leftover process from `/proc`, and none exists. The plan now gives the rule
  from the recorded command line above.
- Task 3's session-start line could not finish a full report in 5 seconds: 19 pull requests are open under
  `glw907`, one `gh search prs` takes 1.3 seconds, and CI takes a call for each. The line now comes from a
  `--brief` form with two reads. `gh search prs --json` offers `isDraft`.
- Task 1 left open what "Show is the default" means, which "Direct changes" bullets stay, and how a watcher
  stops a session. Each is now stated, and seven done items were added.
- The plan passed 1,800 words once these were answered. It holds 1,757 outside its done-item tables and 514
  inside them, so the limit now counts the words outside the tables. Past specs here ran from 2,632 to 11,889.

## Other repos

- `dubplate`'s cleanup spec, approved on 2026-11-23, describes the old chain in "Launching the chain" and "Merge
  order": a child that starts from its parent's branch, a goal that names a review verdict, and a refresh task
  for `web`. Its six remaining tasks and their order still hold. The two sections want an amendment that Geoff
  approves before `server-data` launches.
- cairn-cms has no chain in flight. Its next work, the `surface` round, has no spec yet.
- `claude-show-merge --ask-only` exits 0 for cairn-cms and ecxc-ski, and 1 for 907-life.

## Start conditions

- `claude agents --json` lists one row, this session. No session is working.
- `claude-worktree-busy` exits 0 on `~/.dotfiles`, `~/Projects/dubplate`, and `~/Projects/initiatives`.
- `~/.dotfiles` `main` is level with `origin/main`.
- Four workstation pull requests are open and old: 85, 86, 131, and 261. Pull request 131 edits
  `claude/.claude/CLAUDE.md` in a section task 1 leaves alone.

## The cleanup

Geoff approved the cleanup with his answer to question 6. Nothing used a force flag.

- Five sessions were stopped. Four of them had sat `blocked`: `merge-tiers`, `show-proof`, `show-proof-b`, and
  `dubplate-cleanup-overnight`.
- Five worktrees and seven merged branches were removed in `dubplate`.
- Five backlog commits were carried onto `dubplate`'s `master`, which is level with its remote. One commit was
  dropped: `d0860045`, "Record the server-access relaunch in STATUS". It is still in the reflog.
- Three `dubplate` worktrees stay for Geoff's word. `agent-a0c92e6ace4bb1488` holds an uncommitted
  `internal/member/roster.go` that matches no commit. `agent-a2bb5818748403c61` and `agent-af5c9fda7b7a22033` are
  clean, on branches Git reads as unmerged.
- The Show proof's scratch pull request 26 and its worktree stay, and stub A waits for "Revert".
- About 26 older worktrees in `~/Projects/cc-desk-scratch` and 25 in `~/Projects/initiatives` were outside the
  question and are untouched.

## The backlog sweep

A fresh reader on Opus swept the items that the plan's tasks touch. It read the backlog and the code and wrote
nothing.

| Item | Verdict | What the plan does |
| --- | --- | --- |
| #117 goal in a here-document | fold | Task 1, in full. |
| #118 no "session has ended" in a goal | fold | Task 1 adds the rule. The two reshape build prompts it names stay as written, because both builds are done. |
| #121 step 5's "A refusal means work is still there" | fold | Task 1 rewords step 5. |
| #122 a parent that merges early | fold | Serial chains remove every case, and a pending CI run now waits. |
| #123 a chain's STATUS launch prompt | fold | Task 1 adds the rule. Its evaluation case moves to #114. |
| #124 the review loop grows the build | fold | Task 1 adds the cap, the trust line, and the stop on fixes that add unnamed behavior. |
| #125 name each merge blocker | fold | Task 1, with `claude-waiting` from task 3. |
| #127 small config changes land directly | fold in part | Task 1 widens the rule. The `config-change` skill stays as the reworded item. |
| #120 session count and busy check | fold in part | Tasks 1 and 2 answer the busy half. The count that includes `claude -p` children stays as the reworded item. |
| #70 nested quotes in `check-drift` | reword | The line moved from 173 to 196, and the comment at `scripts/check.sh:89` still says 173. |
| #114 the suite's grading gaps | keep | Gains the case from #123. |
| #8, #69, #108, #113, #115, #116, #119, #126 | keep | Each is still true as written. |

The sweep also found that a full sweep is due. The backlog holds 75 open items, and 39 carry no sweep stamp,
against a bar of 15. This plan doesn't run it.
