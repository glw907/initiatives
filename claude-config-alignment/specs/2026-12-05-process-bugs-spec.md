# The busy check places a session by its worktree, and `claude-waiting` reads `claude-sessions`

Status: built. All three tasks merged on 2026-12-05 as workstation 317 to 319.
Geoff approved it on 2026-12-05 ("spec approved with the above defaults"): both scope
points are in, both script tasks are Show, and a malformed session list fails `claude-waiting`'s read.

## Intent

Asked on 2026-12-05 whether other process bugs should be fixed now, Geoff said: "Yes, scope the small round."

- Goals: the title's two fixes (#147 and #145), and no merge question under `## For Geoff`.
- Non-goals: #108, #33, and #152 to #154.
- Failure: the busy check reads a worktree free while a session works in it, or `claude-waiting` changes a
  line that task 2 doesn't name.

## Approaches considered

The plainest fix for #147 counts a row when its `cwd` or its `worktree` is under the path. It fails, because
a launch-line row's `cwd` is the main checkout, as the `task-chains` row reads today. The pick places a row by
its `worktree`, else its `cwd`, as `chains.md` "A tick" step 2 does. Skipping `.claude/worktrees/` by name is
plainer than reading `git worktree list`, and #147 asks for "a linked worktree of the path's repo". #145 swaps
one read.

The `## For Geoff` sentence is a new rule in a path that runs unattended work, where "Direct changes" allows
only wording, so it is a task.

## Mechanisms

- `git worktree list --porcelain` is documented (`git-worktree(1)`).
- The sentence is invented, by the observe-and-refine method of
  <https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices>, which its commit cites.
- `claude-show-merge` line 480 stops on `## Before merge` and `## For Geoff` only.

## When it goes wrong

- `git worktree list` fails, or the path is outside git: the check skips no place and no command line.
- `claude-sessions` exits 2: `claude-waiting` treats it as today's failed read.
- No task edits `BACKLOG.md` or asks whether to merge. A finding goes under `## Findings outside the task`.

## Assumptions

The two script tasks rest on the keys `claude-sessions` prints, read today. The least proven, under
`busy-worktree`: a working row already holds its `worktree`. Today's rows that show one have ended, so item 7
of that task tests it.

## Files and searches

`git grep -n -E 'claude agents --json|agents", "--json'` outside `docs/`, the backlog files, and stored
results: 13 hits. `claude-waiting` lines 4 and 59 change. The rest are `claude-sessions`, which is the reader,
`workstation-sync`, which filters by `status`, an allow rule, a sample spec, and test stubs.

`scripts/check.sh` already runs both test files. No evaluation case grades the `## For Geoff` item. No choice
passes the screen of `planning-a-system.md`.

## Commands and refusals

Of the denials log's 169 rows since 2026-11-05, six name `claude-worktree-busy` or `git worktree`, each
beside `kill`, `claude stop`, `ps`, or an inline script, so a builder runs each check in a separate call. One
refused an inline script that edited a skill's `SKILL.md`, so `for-geoff-rule` uses the Edit tool, found by
its quoted anchor.

## Before approval

Two points are Geoff's, both scope. Both are built in by default, and one he takes out becomes a backlog item
on touch its script.

1. `busy-worktree` also fixes the process check, where a command line that names a nested worktree's path
   holds the main checkout. That held a cairn-cms pull on 2026-12-04.
2. `waiting-rows` also matches an ended session to its pull request by its `worktree`. Today a launch-line
   task never shows in that list.

Read today: no background session is working, `main` is level with `origin/main`, and the week reads 17
percent for all models.

## Tasks

Stops: `for-geoff-rule`, Geoff's merge, which nothing waits on. `busy-worktree` and `waiting-rows` are Show.

No task has a parent, so the chain launches all three at once, each on Sonnet at medium.
`standards:diff-reviewer` reads each, with `standards:python-conventions` for the two scripts. No task takes
outside input or touches a sign-in or data path. Done items run from the worktree's root on the final commit.
Each check's Bash call starts with this block, since functions and variables don't carry between calls:

```bash
export PYTHONDONTWRITEBYTECODE=1; B=bin/.local/bin; K=claude/.claude/skills/building-from-specs/SKILL.md
py() { uv run --with pytest --no-project python -m pytest "$@" -q -p no:cacheprovider; }
# old SCRIPT: enter an export of HEAD that holds origin/main's SCRIPT.
old() { t=$(mktemp -d); git archive HEAD | tar -x -C $t; git show origin/main:$1 > $t/$1; cd $t; }
```

### Task 1: the busy check

Name: busy-worktree
Tier: show
Files: `bin/.local/bin/claude-worktree-busy`, `tests/claude-worktree-busy.test.sh`
Parent: none

1. In `session_hit`, a row's place is its `worktree` when it holds one, else its `cwd`, through
   `os.path.realpath`.
2. A nested worktree is a `worktree` line of `git -C <path> worktree list --porcelain`, through
   `os.path.realpath`, under the path and other than the path.
3. A row counts when its place is the path or under it and in no nested worktree. The message names the key
   that placed the row.
4. In `process_hit`, a match of the path doesn't count when the command line continues it into a nested
   worktree's path, ended by the boundary that ends the path's match. A command line counts when one of its
   matches does.
5. The docstring states both rules. The edit check stays.
6. The test gains the five cases of items 2 to 6. Each is one `check` call under the label its command names,
   in a fresh temporary repo with a linked worktree `W` at `.claude/worktrees/task`. The repo ignores that
   folder through `.git/info/exclude`, or the edit check holds it. A row is `working`, and its `worktree`
   comes from `worktreePath` in the stub's job file.

| Item | Claim | Command | Today | After |
| --- | --- | --- | --- | --- |
| 1 | The test passes | `bash tests/claude-worktree-busy.test.sh` | `OK: claude-worktree-busy` | `OK: claude-worktree-busy` |
| 2 | A row with `cwd` outside the repo and `worktree` `W` holds `W`. Today's script exits 0 there, so it fails the case. | `(old $B/claude-worktree-busy; bash tests/claude-worktree-busy.test.sh \| grep -c '^FAIL: worktree only: exit')` | `0` | `1` |
| 3 | A row with the repo's main checkout as `cwd` and `worktree` `W` leaves that checkout free. Today's script exits 1. | `(old $B/claude-worktree-busy; bash tests/claude-worktree-busy.test.sh \| grep -c '^FAIL: nested worktree row: exit')` | `0` | `1` |
| 4 | A row with the same two values holds `W`. Today's script exits 0. | `(old $B/claude-worktree-busy; bash tests/claude-worktree-busy.test.sh \| grep -c '^FAIL: nested worktree row, own path: exit')` | `0` | `1` |
| 5 | A row with `cwd` `W` and no `worktree` leaves the main checkout free. Today's script exits 1. | `(old $B/claude-worktree-busy; bash tests/claude-worktree-busy.test.sh \| grep -c '^FAIL: nested cwd row: exit')` | `0` | `1` |
| 6 | A process whose command line holds a path under `W`, with no row in the repo, leaves the main checkout free. Today's script exits 1. | `(old $B/claude-worktree-busy; bash tests/claude-worktree-busy.test.sh \| grep -c '^FAIL: nested worktree process: exit')` | `0` | `1` |
| 7 | The working row of the session that builds this task holds its worktree. When the command prints anything else, the item is unmet and the pull request says the fix rests on an unproven key. | `claude-sessions \| jq -r --arg w "$(git rev-parse --show-toplevel)" '.[] \| select(.name == "busy-worktree" and .state == "working") \| .worktree == $w'` | no line | `true` |
| 8 | Only the script and its test changed | `git diff --name-only origin/main...HEAD` | no line | the two paths of `Files:` |
| 9 | The gate passes | `bash scripts/gate.sh` | `gate exit: 0` | `gate exit: 0` |

Minutes: 38 (#305, this script and its test, 13 measured; the process check, 6; review 13; gate 6). Clause: 76.

### Task 2: `claude-waiting` reads `claude-sessions`

Name: waiting-rows
Tier: show
Files: `bin/.local/bin/claude-waiting`, `tests/test_claude_waiting.py`, `tests/fixtures/claude-waiting/**`
Parent: none

1. `sessions()` runs the `claude-sessions` beside the script with `--all`, found as `claude-show-merge` line 37
   finds it.
2. The ended list matches a session to its pull request by `agent.get("worktree") or agent.get("cwd")`.
3. The docstring and the full form's error line name `claude-sessions`, and "Neither form writes anything"
   gains one exception: `claude-sessions` logs a row's first correction.
4. Three changes of output are meant. A row that `claude-sessions` corrects may move between lists. An ended
   session matched by its `worktree` gains its line. A list that holds a row that isn't an object fails the
   read, as `claude-sessions` rejects it, where `claude-waiting` dropped the row. No other line changes.
5. The tests keep their stub `claude`, which `claude-sessions` calls. `test_corrected_row_is_not_blocked` gives
   the fixture's `task-blocked` row no `pid` and a job file under the test's home that reads `done`.
   `test_ended_session_matches_by_worktree` gives the `task-alpha` row another checkout as `cwd` and the
   branch's checkout as its job file's `worktreePath`, and the ended list then names `example/alpha#1`.

| Item | Claim | Command | Today | After |
| --- | --- | --- | --- | --- |
| 1 | The script reads `claude-sessions` | `grep -c 'claude-sessions' $B/claude-waiting; grep -c '"agents"' $B/claude-waiting` | `0`, then `1` | 1 or more, then `0` |
| 2 | The tests pass | `py tests/test_claude_waiting.py` | `13 passed` | `15 passed` or more |
| 3 | A corrected row is not counted blocked. Today `--brief` prints `1 blocked session` for it. | `(old $B/claude-waiting; py tests/test_claude_waiting.py \| grep -c '^FAILED .*::test_corrected_row_is_not_blocked')` | `0` | `1` |
| 4 | An ended session is matched by its `worktree`. Today the ended list prints `none` for it. | `(old $B/claude-waiting; py tests/test_claude_waiting.py \| grep -c '^FAILED .*::test_ended_session_matches_by_worktree')` | `0` | `1` |
| 5 | The session-start line stays inside the `timeout 5` of `claude/.claude/gather-dotfiles.sh` | `time $B/claude-waiting --brief` | `real 0m1.484s` | under 5 seconds |
| 6 | Only the task's files changed | `git diff --name-only origin/main...HEAD` | no line | paths that `Files:` covers |
| 7 | The gate passes | `bash scripts/gate.sh` | `gate exit: 0` | `gate exit: 0` |

Minutes: 29 (#308, a like change to a script and its test, 10 measured; review 13; gate 6). Clause: 58.

### Task 3: the `## For Geoff` rule

Name: for-geoff-rule
Tier: ask
Files: `claude/.claude/skills/building-from-specs/SKILL.md`
Parent: none

In the spec-writing round, a "Should this merge?" under `## For Geoff` stopped the Show merge of pull request
313, and one session parked a backlog offer there because its spec barred `BACKLOG.md`.

In "The pull request", item 6 gains the two sentences of item 1 after "and each unmet goal item.", and nothing
else in the file changes. The text follows `~/.claude/docs/voice/agent-facing.md`.

| Item | Claim | Command | Today | After |
| --- | --- | --- | --- | --- |
| 1 | Item 6 holds the rule | ``tr -s ' \n' ' ' < $K \| grep -c -F 'Whether to merge is never an item here. A finding the spec bars from the backlog goes under `## Findings outside the task`, beside the review findings that heading already holds.'`` | `0` | `1` |
| 2 | The file grows by the rule alone | `wc -w < $K` | `3245` | 3,280 or fewer |
| 3 | Only the file changed | `git diff --name-only origin/main...HEAD` | no line | `claude/.claude/skills/building-from-specs/SKILL.md` |
| 4 | The gate passes | `bash scripts/gate.sh` | `gate exit: 0` | `gate exit: 0` |

Minutes: 34 (#307, text in this file, 15 measured; review 13; gate 6). Clause: 68.

## Backlog sweep

#147 and #145 are On touch items, so this spec closes no milestone. Of the 34 On touch placements in
`BACKLOG.md`, those two alone name a task's file. Both fold, with the two points of "Before approval". The
session Geoff talks to closes each in `BACKLOG.md` after its task merges. The `## For Geoff` rule has no item,
and task 3 builds it.

## Calls made

- A row is placed by `worktree` before `cwd`, where the settled fix compared both, and nested worktrees come
  from the list `git` prints.
- `busy-worktree` and `waiting-rows` are Show, since `claude-show-merge --ask-only glw907/workstation` lists
  none of their files. A change to the check that guards the pull after a merge then lands unread by Geoff.
- `claude-waiting` runs the `claude-sessions` beside it, and a row that isn't an object now fails its read.
- The rule's second sentence says that `## Findings outside the task` then holds more than review findings.
- The process check adds 6 minutes that no like task measured.
