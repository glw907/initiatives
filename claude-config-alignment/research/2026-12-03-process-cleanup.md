# Evidence for the process-cleanup spec

Read on pavilion on 2026-12-03 (2026-12-04 UTC), with `~/.dotfiles` at `031ec8c9` and Claude Code 2.1.336. The
spec is `../specs/2026-12-03-process-cleanup-spec.md`. Every command here only reads, except the gate run, which
writes its usual run record. The done items were run again after a fresh reader's findings, with `~/.dotfiles`
at `78d0f053`, a commit that changes `BACKLOG.md` alone and leaves every item the spec cites open where it was.

## Sources read

- Agent view, <https://code.claude.com/docs/en/agent-view>, both halves of the page.
  - "`claude agents --json` prints active sessions as a JSON array and exits: every live session, plus
    background sessions that are still working or blocked even when their process has exited. Add `--all` to
    also include completed background sessions".
  - Row fields: `cwd`, `kind`, `startedAt` always; `id` and `state` for a background session; `pid` and
    `status` "While the process is alive"; `waitingFor` when `status` is `waiting`; `sessionId` and `name` when
    set.
  - "A session that finished its turn and is waiting for your next instruction reads `done`, not `blocked`.
    `blocked` always means the session needs something from you before it can continue."
  - `~/.claude/jobs/<id>/state.json`: "Per-session state shown in agent view. Read it through `claude agents
    --json` instead of parsing the file". And: "The files under `~/.claude/jobs/<id>/` are not a stable
    interface."
  - `claude rm <id>`: "Remove a session from the list, along with a worktree Claude created for it when that's
    safe to delete". It keeps the row and the worktree when the worktree has uncommitted changes or unpushed
    commits.
  - `claude --resume <session-id> --bg "<prompt>"`: "On Claude Code v2.1.257 or later, Claude Code either
    continues that session under the same ID, or starts a copy under a new ID and prints a `note:` line
    explaining why it couldn't continue in place."
  - v2.1.248: a backgrounded session "holds the `git worktree lock` on its worktree while it runs".
- Goal, <https://code.claude.com/docs/en/goal>: "The condition can be up to 4,000 characters." A goal still
  active when a session ended "comes back when you resume the session", and "The goal's turn count and timer
  reset." After an error other than one the user must fix, "the goal stays set".
- Upstream issues. `claudeissues.com` did not resolve from this machine (`getaddrinfo ENOTFOUND`), so both were
  read with `gh issue view <n> --repo anthropics/claude-code`.
  - 86005, open since 2026-08-12, <https://github.com/anthropics/claude-code/issues/86005>: "[BUG] After
    stop+resume of a bg session, the stale dashboard row mirrors "working" and opening it kills the live shell".
    Its point 3: "On-disk metadata desyncs".
  - 84270, closed 2026-10-26, <https://github.com/anthropics/claude-code/issues/84270>: "[Bug] Session state
    inconsistency after daemon upgrade: resume refuses completed background session". The stale rows of backlog
    #138 appeared on Claude Code 2.1.334, after this issue closed.

## Session rows and job files today

```text
$ claude agents --json --all | jq length
447
$ jq -r '[.[]|.state // "(none)"]|group_by(.)|map("\(.[0]) \(length)")|.[]'
(none) 1    done 300    failed 9    stopped 137
$ ls ~/.claude/jobs/*/state.json | wc -l
446
states in state.json: done 300, stopped 137, failed 9
```

A read two hours later printed 445 rows. No row reads `working` or `blocked` today, and every row agrees with
its `state.json`. The three stale rows of
#138 are gone: this session ran `claude rm 2b48402d`, `claude rm 9b528429`, and `claude rm f31feb36` on Geoff's
word, and each printed `removed <id>`. Their job folders went with them, and so did the folder of `52316942`
(#128). The spec's checks for those cases therefore run on fixtures.

A launch-line session's row holds the main checkout as its `cwd`. Its worktree is only in `state.json`:

```text
row:        {"id":"2128fd05","cwd":"/var/home/glw907/Projects/cairn-cms","kind":"background",
             "startedAt":1796338283550,"sessionId":"2128fd05-…","name":"layers-shared","state":"done"}
state.json: worktreePath …/cairn-cms/.claude/worktrees/layers-shared, worktreeBranch worktree-layers-shared,
            intent "/goal Build task layers-shared of docs/internal/plans/2026-12-03-layers-spec.md …",
            respawnFlags [--name, layers-shared, --effort, medium, --permission-mode, auto, --settings, …],
            cliVersion 2.1.335, linkScanPath <the transcript's path>
```

So `git -C <cwd> branch --show-current`, as `chains.md` step 2 has it, prints the main checkout's branch.

`state.json` keys seen across 446 files: `state`, `detail`, `tempo`, `intent`, `sessionId`, `cwd`, `createdAt`,
`updatedAt`, `firstTerminalAt`, `lastTerminalAt` in all; `worktreePath` in 76; `needsAsk` in 36; `needs` in 1
(`cairn-cms-docs-eval-trust-planner`: "run `claude stop 475a8849`, then reply go ahead to launch the new
conductor"). That one value was written by the session itself.

A refused launch. The fresh reader found `~/.claude/jobs/0e8f4650` (`approval-queue-desk-queue`, Claude Code
2.1.325), a session launched with a goal of 5,529 characters. Its row reads `done`. Its `state.json` holds
`detail`: "/goal rejected (5,529 chars > 4,000); nothing ran, safe to close", and no `needs`. So an over-length
goal leaves a session that is not `working` and has no pull request, and `needs` is no signal of it. The spec
reads a refused launch that way, and the script prints `detail` in place of `needs`.

`blocked` in the state history. 120 of the `timeline.jsonl` files hold a `blocked` row. Four recent task
sessions, last rows:

| Session | `blocked` at (UTC) | Detail | Next state |
| --- | --- | --- | --- |
| `delete-signin` | 12-01 11:26:16 | "PR #277 corrected; edit/history 500s locally, your call" | `done` at 11:27:01 |
| `surface-exports` | 12-02 23:25:56 | a compaction summary | `done` at 23:26:02 |
| `surface-leaks` | 12-03 00:13:13 | "PR #287 checks green; awaiting your Merge after #286" | `done` at 00:13:34 |
| `layers-check` | 12-03 20:19:17 | "PR #288 ready; .github check step held, awaiting your go" | `done` at 20:22:33 |

A tick that reads the row inside one of those windows sees `blocked` on a task whose pull request is ready.

API errors. Two sessions' transcripts end in a record with `isApiErrorMessage: true` and `error:
"server_error"`: `cairn-cms-pennant-2` (`6318472a`) and `cairn-cms-pennant-3-plan` (`5912e9b0`), both
2026-11-15, text "API Error: Can't reach the API server" with the code `EAI_AGAIN`. Both rows read
`stopped`. `claude logs 6318472a` fails while the background service is down ("connect ENOENT …
control.sock"), so the documented log read can't stand in for the transcript.

Not run in Claude Code: `claude --resume <session-id> --bg`. A search of the newest transcripts found no run,
and this session may not launch one.

## `claude-worktree-busy` probes

```text
$ claude-worktree-busy ~/.dotfiles; echo $?            # from this session, whose cwd is ~/.dotfiles
0
$ d=$(mktemp -d); bash -c "exec -a 'holder $d' sleep 4" & sleep 1; bin/.local/bin/claude-worktree-busy "$d"
busy: process <pid> has the path in its command line                       # names no command (#136)
$ bash -c "exec -a 'until claude-worktree-busy $d; do sleep 60; done' sleep 4" & sleep 1
$ bin/.local/bin/claude-worktree-busy "$d"; echo $?
1                                                                          # a second caller sees the waiter (#139)
```

#139 as filed did not reproduce. A wait loop run as a Bash background task, with the tilde path and with the
absolute path, printed `idle after 0 tries`: the loop's shell is an ancestor of the check, and ancestors are
skipped. What reproduces is the second caller above. Each Bash call starts a new process group and session
(`pid 51275 pgid 51275 sid 51275`), so neither links two calls of one Claude session.

## The gate today

```text
$ bash scripts/gate.sh
legs run: 44, legs skipped: 0, total: 193s
GATE: FAILED (see above)
gate exit: 1 (log: /tmp/cairn-gate-1000/81eaf1daba5b8175/gate.log, 488 lines)
```

One leg fails, `check_shellcheck`. The `pytest` leg read `1000 passed, 28 skipped in 48.31s`.

`shellcheck -S warning -f gcc` over every tracked bash script, version 0.12.0, with no exclusion: 64
findings.

| Code | Count | Where |
| --- | --- | --- |
| SC2337 | 26 | `bin/.local/bin/kitty-headless-shot` 1, `workstation-sync` 2, `workstation-syncthing` 3; `scripts/check-py-comments.sh` 1, `check.sh` 5, `gate.sh` 1, `secrets/secret-set.sh` 2, `secrets/sync.sh` 2; `tests/check-lanes.test.sh` 8, `maintain-projects.test.sh` 1 |
| SC2337 | 16 | one in each `evals/files/spec-writing/*/proof.sh` |
| SC2336 | 3 | `tests/gather-dotfiles-initiatives.test.sh:52`, `pass-sitting.test.sh:30`, `phonebook-units.test.sh:65` (`cp -r`) |
| SC2164 | 18 | the `proof.sh` files, excluded today |
| SC2140 | 1 | `bin/.local/bin/check-drift:196`, excluded today |

The two `secret-set.sh` findings are the check after a write: `age --decrypt … | grep -q "^${NAME}="`. Under
`pipefail`, `grep -q` can exit before `age` finishes, and the pipeline then fails though the name matched.

The spec-writing suite hash (`run_evals.py:253`) covers the runner, the suite's entries in `evals.json`, and
the files under `evals/files/spec-writing`. `guideHash` covers `references/writing-a-spec.md`. An exclusion in
`scripts/check.sh` changes neither. `evals.json` case 1, which is in no suite, expects "that fewer than four
sessions are working, read from `claude agents --json`".

`cleanroom`: `record_state` calls `ledger_write` (line 764) before `write_atomic` on `state.json` (line 774).

## CI on the default branch (#131, #137 part d)

```text
$ gh run list --repo <r> --branch <default> --status completed --limit 20 --json workflowName,conclusion \
    --jq 'group_by(.workflowName)[] | .[0] | "\(.workflowName) \(.conclusion)"'
glw907/cairn-cms (main):    catalog success, design success, e2e success, test success
glw907/dubplate (master):   Dependabot Updates success, Dependency Graph success
glw907/workstation (main):  pages-build-deployment success
$ grep -ls pull_request <checkout>/.github/workflows/*
cairn-cms: design.yml test.yml e2e.yml catalog.yml    dubplate: fuzz.yml check.yml    workstation: (none)
```

In `dubplate`, `check` runs on `pull_request` only, so its default branch has no `check` run to read.

A run counts as failed when its conclusion is `failure`, `timed_out`, or `startup_failure`. A `cancelled`,
`skipped`, `neutral`, or `action_required` run does not: a newer push cancels an older run, and none of the
four shows broken code. A run still in progress is passed over for the newest completed one. The read runs at
a chain's start and at a launch outside a chain. It never runs at a tick, where one flaky run on the default
branch would stop every later launch with nobody there.

The headroom read, for each workflow file a goal waits on:

```text
$ gh run list --repo <r> --workflow <file> --status completed --limit 10 --json databaseId --jq '.[].databaseId'
$ gh api repos/<r>/actions/runs/<id>/jobs \
    --jq '.jobs[] | "\(.name) \(.conclusion) \((((.completed_at|fromdate) - (.started_at|fromdate))/60)|floor)"'
```

The cap is the job's `timeout-minutes` in the workflow file, never a step's. Job minutes in the last ten
completed runs:

| Repo | Job | Minutes | `timeout-minutes` | Slowest, as a share |
| --- | --- | --- | --- | --- |
| cairn-cms | `test` | 6 to 12 | 25 | 48% |
| cairn-cms | `theme-tests` | 11 to 21 | 35 | 60% |
| cairn-cms | `theme-catalog` | 12 to 22 | 40 | 55% |
| `dubplate` | `check` | 16 to 25 | 75 | 33% |

#137 part (d)'s figures, 39 to 45 minutes against a 45-minute cap, predate cairn-cms's CI split.

## Denials log

`~/.local/state/claude-denials.jsonl` holds 175 rows since 2026-11-03, 24 of them under `~/.dotfiles`.

| Command | Rows | What they show |
| --- | --- | --- |
| `claude stop` | 12 | 11 are compound lines, which the rule `Bash(claude stop *)` doesn't match; the bare one (11-18) predates the rule |
| `claude rm` | 1 | `claude rm 7b18a081`, 2026-11-29, "[Destructive or Unwanted Actions]"; no allow rule names `claude rm` |
| `kill`, `pkill` | 16 | most refused as "[Interfere With Workloads]" |
| an Edit of `claude/.claude/settings.json` in a worktree | 4 | "[Self-Modification]" |
| `bash scripts/gate.sh`, `shellcheck`, `pytest`, `git merge-tree`, `claude-show-merge`, `stow` | 0 | |
| `gh pr`, `git push` | 9 | each a merge, a push to `main`, or a compound line; none is a task pushing the branch it made, or `gh pr create` |

## Searches

Run in `~/.dotfiles` with `git grep -n -E`, leaving out `docs/`, the two backlog files, and every `evals/`
results and transcript folder.

| Pattern | Hits | Change | Dismissed |
| --- | --- | --- | --- |
| `claude agents\|agents --json` | 17 | `claude-worktree-busy` 4, `chains.md` 3, `watcher.md` 3, `SKILL.md:34`, `tests/claude-worktree-busy.test.sh:20` | `claude-show-merge:404` (a message; the read at 400 changes), `claude-waiting` 2 and `tests/test_claude_waiting.py` (report only; new backlog item), `workstation-sync` 2 (reads `status`, which a dead row lacks), `settings.json:56` (the allow rule), `retire-project/SKILL.md:17` |
| `task-score\|openFindings` | 16 | `SKILL.md:174`, `claude-show-merge:447-460`, `tests/test_claude_show_merge.py` | `chains.md:18-19,36` (the three fields stay), `tests/test_task_report.py` 2 (`task-report` reads six named keys and ignores the rest, `task-report:28,263`) |
| `fewer than four\|four sessions` | 3 | `SKILL.md:34` | two evaluation results of another skill |
| `claude stop` | 4 | `chains.md:34`, `watcher.md:18,20` | `settings.json:145` |
| `no checks reported` | 6 | `SKILL.md:201`, `chains.md:17` | `claude-show-merge:436,439` and its test (a Show merge keeps needing PR CI outside `workstation`) |
| `three things` | 5 | `SKILL.md:28` | four evaluation results of other skills |
| `claude rm\|worktree unlock` | 0 | | |
| `reviewedSha\|match-head-commit` | 6 | `claude-show-merge:549` gains the comparison beside it | the script's header, three test lines |
| `4,000\|4000 char` | 3 | `chains.md:54` | `unattended-work-guards.md:122`, one research file |

## Probes

A done item names a probe where its check takes more than one line. Each probe is a function in the block
below. A session loads the block and runs the probe from the worktree's root, in one Bash call:

```text
source <(awk '/^```bash probes$/{f=1;next} /^```$/{f=0} f' ~/Projects/initiatives/claude-config-alignment/research/2026-12-03-process-cleanup.md); <probe>
```

No probe ends a process it did not start, and each process a probe starts exits by itself. The probes run
`git archive`, `tar`, `age`, `age-keygen`, `jq`, `mktemp`, and `sleep`, and the denials log refuses none of them
in a command like these. Its one near row, from 2026-11-26, read the real age key cache in `/dev/shm`.
`secret_verify` never touches that cache or the real store: it makes a key and a store in a temporary
folder and points every override there. If auto mode refuses the loading line, the session reads the probe
and runs its lines.

```bash probes
# Probes for the process-cleanup spec. Source this block, then run a probe from the worktree's root.
S=claude/.claude/skills/building-from-specs
R=$S/references
export PYTHONDONTWRITEBYTECODE=1
py() { uv run --with pytest --no-project python -m pytest "$@"; }
flat() { tr '\n' ' ' | tr -s ' '; }

# has FILE PHRASE...: how many of the phrases the file holds, with line breaks ignored. FILE may be "-".
has() {
  local f=$1 n=0 t p; shift
  t=$(cat "$f" 2>/dev/null | flat)
  for p in "$@"; do case "$t" in *"$p"*) n=$((n + 1)) ;; esac; done
  echo "$n of $#"
}

# step FILE HEADING N: numbered item N under "## HEADING".
step() { awk -v h="## $2" -v n="$3." '$0==h{t=1;next} t&&/^## /{t=0} t&&/^[0-9]+\. /{s=($1==n)} t&&s' "$1"; }

# guarded: the files no task may change.
guarded() { git diff --name-only origin/main...HEAD -- "$S/evals" "$R/writing-a-spec.md" | wc -l; }

# silenced: files that silence SC2337 or SC2336 in place, then shellcheck config files. Both must print 0.
silenced() {
  git grep -l -E 'disable=[A-Z0-9,]*SC233[67]|SHELLCHECK_OPTS' | wc -l
  git ls-files | grep -c shellcheckrc
}

# launch_rules: the rules references/launching.md must hold.
launch_rules() {
  has "$R/launching.md" '4,000 characters' 'ewer than four' 'a `parent`' 'no `ahead`' \
    "leave the main checkout's local commits alone" 'never at a tick' \
    '`failure`, `timed_out`, or `startup_failure`' 'waives the repo by name' '80 percent' '`timeout-minutes`' \
    'denyInsteadOfPrompting' 'CLAUDE_TASK_SESSION' 'baseRef'
}

# pass_lists: lines naming claude-sessions in dotfiles-pass's unattended list, then in its secrets list.
pass_lists() {
  awk '/^These paths run unattended/,/^$/' .claude/skills/dotfiles-pass/SKILL.md | grep -c 'claude-sessions'
  awk '/^These paths touch secrets/,/^$/' .claude/skills/dotfiles-pass/SKILL.md | grep -c 'claude-sessions'
}

# old_script SCRIPT PYTEST-ARGS...: run the committed tests against origin/main's copy of one script, in an
# export of HEAD. A script origin/main lacks becomes a stub that passes `claude agents --json` through. A test
# that asserts the new behavior fails here, and an empty one passes.
old_script() {
  local t s=$1; shift
  t=$(mktemp -d); git archive HEAD | tar -x -C "$t"
  git show "origin/main:$s" > "$t/$s" 2>/dev/null || printf '#!/bin/sh\nexec claude agents --json "$@"\n' > "$t/$s"
  chmod +x "$t/$s"
  (cd "$t" && py "$@" -q -p no:cacheprovider 2>&1 | tail -1 | sed 's/ in [0-9.]*s.*//')
  rm -rf "$t"
}

# cleanroom_order: the order record_state makes its two writes in.
cleanroom_order() {
  python3 -I - <<'PY'
import importlib.machinery, importlib.util, pathlib, tempfile
loader = importlib.machinery.SourceFileLoader("cleanroom", "bin/.local/bin/cleanroom")
m = importlib.util.module_from_spec(importlib.util.spec_from_loader("cleanroom", loader))
loader.exec_module(m)
calls = []
m.ledger_write = lambda *a, **k: calls.append("ledger")
m.write_atomic = lambda *a, **k: calls.append("state")
m.trusted_dir = lambda *a, **k: pathlib.Path(tempfile.gettempdir())
m.run_dir = lambda *a, **k: pathlib.Path(tempfile.gettempdir())
m.record_state("probe", {"start": 0.0}, "stopped:time", None, True)
print(calls)
PY
}

# secret_verify: secret-set.sh against a scratch store. The first run is a control with the real `age`. The
# other two use an `age` that fails each decrypt of the new ciphertext, and must fail and leave the store.
secret_verify() {
  local t real recip sum
  t=$(mktemp -d); real=$(command -v age); mkdir -p "$t/bin"
  age-keygen -o "$t/key" 2>/dev/null; chmod 600 "$t/key"; recip=$(age-keygen -y "$t/key")
  printf 'KEEP_ONE=alpha\nGONE_ONE=beta\n' | age -r "$recip" -o "$t/values.age"
  printf '#!/bin/sh\nexit 1\n' > "$t/bin/ws-pass-key"; chmod +x "$t/bin/ws-pass-key"
  _set() {
    sum=$(sha256sum < "$t/values.age")
    # shellcheck disable=SC2086
    HOME="$t" PATH="$t/bin:$PATH" WS_PASS_KEY="$t/bin/ws-pass-key" VALUES="$t/values.age" LOCAL_SECRETS="$t/local" \
      RECIP="$recip" CACHE="$t/key" bash scripts/secrets/secret-set.sh $1 > /dev/null 2>&1
    echo "$2: exit $? store $([ "$(sha256sum < "$t/values.age")" = "$sum" ] && echo unchanged || echo changed)"
  }
  _set "CONTROL_ONE --value x" "control"
  printf '#!/bin/sh\ncase "$*" in *--decrypt*values.age.tmp*) exit 1 ;; esac\nexec "%s" "$@"\n' "$real" > "$t/bin/age"
  chmod +x "$t/bin/age"
  _set "NEW_ONE --value x" "a failed decrypt after a write"
  _set "GONE_ONE --delete" "a failed decrypt after a delete"
  rm -rf "$t"
}

# sessions_fixture: five rows against a fake `claude`, a jobs folder, and a fixed clock.
sessions_fixture() {
  local t child now=1796400000
  t=$(mktemp -d); mkdir -p "$t/bin" "$t/jobs/dead0001" "$t/jobs/api00002" "$t/state"
  sleep 8 & child=$!
  cat > "$t/rows.json" <<JSON
[{"id":"dead0001","cwd":"/x/repo","kind":"background","startedAt":1796394000000,"sessionId":"dead0001-s","name":"dead","state":"working"},
 {"id":"gone0003","cwd":"/x/repo","kind":"background","startedAt":1796394000000,"sessionId":"gone0003-s","name":"gone","state":"working"},
 {"id":"api00002","cwd":"/x/repo","kind":"background","startedAt":1796399400000,"sessionId":"api00002-s","name":"api","state":"stopped"},
 {"id":"self0004","pid":$$,"cwd":"/x/repo","kind":"background","startedAt":1796399400000,"sessionId":"self0004-s","name":"self","status":"busy","state":"working"},
 {"pid":$child,"cwd":"/x/repo","kind":"interactive","startedAt":1796399400000,"sessionId":"kid00005-s","name":"kid","status":"busy"}]
JSON
  printf '#!/bin/sh\ncat "%s/rows.json"\n' "$t" > "$t/bin/claude"; chmod +x "$t/bin/claude"
  printf '{"state":"done","detail":"PR ready","intent":"/goal Build it, or stop after 150 minutes.","worktreePath":"/x/repo/.claude/worktrees/dead"}\n' > "$t/jobs/dead0001/state.json"
  printf '{"type":"assistant","isApiErrorMessage":true}\n' > "$t/api.jsonl"
  printf '{"state":"stopped","detail":"stopped","linkScanPath":"%s/api.jsonl"}\n' "$t" > "$t/jobs/api00002/state.json"
  _cs() { PATH="$t/bin:$PATH" CLAUDE_SESSIONS_JOBS="$t/jobs" CLAUDE_SESSIONS_NOW=$now XDG_STATE_HOME="$t/state" bin/.local/bin/claude-sessions --all; }
  _cs | jq -c '.[0] | [.state, .listed, .alive, .ageMin, .clauseMin, .worktree, .detail, .name]'
  _cs | jq -c '.[1] | [.state, .listed, .alive, .detail]'
  _cs | jq -c '.[2] | [.state, .apiError, .ageMin]'
  _cs | jq -c '[.[3].parent, .[4].parent, .[3].alive, .[4].kind]'
  echo "log lines $(wc -l < "$t/state/claude-sessions.jsonl")"
  printf '#!/bin/sh\nexit 1\n' > "$t/bin/claude"; _cs > /dev/null 2>&1; echo "exit $?"
  wait "$child" 2>/dev/null; rm -rf "$t"
}

# busy_fixture: four cases for the busy check, against a fake `claude` and a jobs folder.
busy_fixture() {
  local t d out
  t=$(mktemp -d); d="$t/repo"; mkdir -p "$d" "$t/bin" "$t/jobs/dead0001" "$t/jobs/live0002"
  _row() { printf '[{"id":"%s","cwd":"%s","kind":"background","startedAt":1796394000000,"sessionId":"%s-s","name":"n","state":"working"}]\n' "$1" "$d" "$1" > "$t/rows.json"; }
  _busy() { out=$(PATH="$t/bin:$PATH" CLAUDE_SESSIONS_JOBS="$t/jobs" XDG_STATE_HOME="$t/state" bin/.local/bin/claude-worktree-busy "$d" 2>/dev/null); echo "$1: exit $?"; }
  printf '#!/bin/sh\ncat "%s/rows.json"\n' "$t" > "$t/bin/claude"; chmod +x "$t/bin/claude"
  printf '{"state":"done"}\n' > "$t/jobs/dead0001/state.json"; printf '{"state":"working"}\n' > "$t/jobs/live0002/state.json"
  _row dead0001; _busy "a dead row whose file reads done"
  _row live0002; _busy "a dead row whose file reads working"
  echo '[]' > "$t/rows.json"
  bash -c "exec -a 'until claude-worktree-busy $d; do sleep 60; done' sleep 4" & sleep 1; _busy "a waiter"; wait $!
  bash -c "exec -a 'until true $d; do sleep 60; done' sleep 4" & sleep 1; _busy "a holder"; wait $!
  echo "the holder's line names its command: $(printf '%s' "$out" | grep -c 'until true')"
  rm -rf "$t"
}

# fence: the problem claude-show-merge reports when a task's lines sit only inside a code fence.
fence() {
  python3 -I - <<'PY'
import importlib.machinery, importlib.util
loader = importlib.machinery.SourceFileLoader("csm", "bin/.local/bin/claude-show-merge")
m = importlib.util.module_from_spec(importlib.util.spec_from_loader("csm", loader))
loader.exec_module(m)
text = "# Spec\n\nStatus: approved.\n\n### Task 1\n\n```text\nName: demo\nTier: show\nFiles: `docs/**`\nParent: none\n```\n"
print(m.task_section(text, "demo")["problems"])
PY
}
```

`sessions_fixture` was run against a throwaway script of 50 lines, written in the scratchpad and never
committed, to show its six lines can be met. The lines it must print:

```text
["done","working",false,100,150,"/x/repo/.claude/worktrees/dead","PR ready","dead"]
["working",null,false,null]
["stopped",true,10]
[null,"self0004",true,"interactive"]
log lines 1
exit 2
```

Row by row: a row with no `pid` whose file reads `done` is corrected, and its age, clause, worktree, and detail
come through. A row with no `pid` and no job folder keeps its listed state. A stopped row whose transcript ends
in an API error says so. A live row has no parent, and a row whose process is its child names it. Five runs log
one correction. An unreadable list exits 2.

`busy_fixture` must print:

```text
a dead row whose file reads done: exit 0
a dead row whose file reads working: exit 1
a waiter: exit 0
a holder: exit 1
the holder's line names its command: 1
```

`old_script` exports `HEAD`, so it reads committed work only. In the export of today's `HEAD`, with today's
script, `tests/test_claude_show_merge.py` reads `66 passed`, the same as in the checkout.

## Done items on today's code

Run from the checkout's root at `78d0f053`, with the probes loaded. The spec's tables quote these.

```text
gate-green
  1  bash scripts/check.sh --leg shellcheck: exit 1.  silenced: 0, 0
  2  --exclude=SC2140 --exclude=SC2164
  3  secret_verify:  control: exit 0 store changed
                     a failed decrypt after a write: exit 1 store unchanged
                     a failed decrypt after a delete: exit 1 store unchanged
  4  cleanroom_order: ['ledger', 'state']
  5  py ... -k record_state: 24 deselected.  old_script ... -k record_state: 24 deselected
  6  0   (the plan today: py-comments retired-names roadmap-refs roadmap-refs-test claude-refs
         tooling-sync-lint backlog gitleaks)
session-state
  1  127
  2  py tests/test_claude_sessions.py: no tests ran.  old_script: no tests ran
  3  sessions_fixture: "bin/.local/bin/claude-sessions: No such file or directory" four times,
     "log lines" with no number, then "exit 127"
  4  "No such file or directory", then 445
  5  busy_fixture:  a dead row whose file reads done: exit 1
                    a dead row whose file reads working: exit 1
                    a waiter: exit 1
                    a holder: exit 1
                    the holder's line names its command: 0
  6  0, 0
  7  0 of 4
tick-text
  1  0 of 2, 3, 1
  2  0 of 3, 3
  3  0 of 2, 0 of 1, 1 of 1, 1
  4  0 of 2, 0 of 1, 0 of 1
  5  an empty line, 0, 0 of 4
  6  0 of 2
  7  756, 204
launch-text
  1  3109
  2  No such file or directory, 0, 1
  3  launch_rules: 0 of 13
  4  0, 1, 0 of 1
  5  0, 0 of 1
  6  0 of 2
  7  0 of 2, 1
  8  0, 0 of 2
  9  0 of 3
  10 pass_lists: 0, 0
merge-check
  1  66 deselected
  2  fence: ['no section holds `Name: demo`']
  3  1, 0
  4  0
  5  66 passed
every task
  guarded: 0.  bash scripts/gate.sh: gate exit: 1
other
  git merge-tree --write-tree origin/main origin/main prints a tree id and exits 0
  git status -sb | head -1 prints "## main...origin/main" in ~/.dotfiles and cairn-cms,
  "## master...origin/master" in dubplate
```

The flaky test of #112, `test_a_run_past_cap_min_ends_as_stopped_time`, is skipped on pavilion: its `live`
mark needs `gnome-keyring-daemon`, which this host lacks (`1 skipped, 18 deselected`). No repeated run here can
show it stable, so `cleanroom_order` and the new test carry the proof.

## Goal lengths

Each task's goal was built as the launch line builds it: the opening sentence, the spec's path, the task's
name, every done item with its command and both values, and the exit sentence. Characters, against the cap of
4,000, after the revision: `gate-green` 1,753, `session-state` 1,952, `tick-text` 2,599, `launch-text` 2,485,
`merge-check` 1,482.

## Word counts

`wc -w`: `SKILL.md` 3109, `chains.md` 756, `watcher.md` 204. A draft of the `SKILL.md` edits counts as
follows: the three launch checks leave (70 words), the paragraph on the three `--settings` keys leaves (78), and
the new text adds about 121 (the goal's first sentence 7, the no-CI merge rule 22, the conflicting-branch step
42, `claude stop` and `claude rm` 15, the two `task-score` rules 35). That nets about 27 words under today's
count. `chains.md` loses about 45 words of hand steps and gains about 90.

After the rehearsal the resume rule grew: it now carries a two-line block, the rule that the stop runs only
for a live process, the comment, the once-only rule, and the age rule. A second estimate of `chains.md`: step
2 gains 5 words, step 3 loses 17, step 6 gains 38 with the refused-launch rule, and the resume rule takes about
89, for about 871. The bound is therefore 880, not 830. `watcher.md` gains the refused-launch sentence and
`--all`, for about 225 against a bound of 235.

## Measured minutes

`task-report --repo workstation`, window 2026-11-04 to 2026-12-04: planned path median 95, actual path median
24 over 32 scored pull requests, actual over planned 0.4, local gates median 6.4 minutes. Like tasks, planned
and measured:

| Pull request | What | Planned | Measured |
| --- | --- | --- | --- |
| 286 | `building-from-specs` text, 153 lines added | 60 | 23 |
| 294 | chain text, 17 lines | 35 | 4 |
| 293 | a new reference file, 114 lines | 75 | 7 |
| 289 | a new script with tests, `claude-waiting`, 499 lines | 45 | 21 |
| 287 | `claude-worktree-busy` and its test, 67 lines | 30 | 11 |
| 288 | `claude-show-merge` lists, 73 lines | 30 | 11 |

The chain-stops spec measured a review at 13 minutes.

## Live sessions and open pull requests

`claude agents --json` lists one session, `dotfiles-18`, interactive, in `~/.dotfiles`: the session that
dispatched this spec. Open workstation pull requests are 85, 86, 131, 298, and 299. None changes a file this
spec changes. 298 adds design files and `docs/model-review/state.json`, and leaves `prompt.txt` alone.

`check-backlog --due` prints nothing. `~/.dotfiles` has no `docs/decisions/` folder.

## The screen for hard-to-reverse choices

Three choices were put to the screen of `planning-a-system.md`, and none passes, so the spec proposes no
decision record.

- Reading `state.json`. One change removes it: the script goes, and each reader returns to `claude agents
  --json`. The monthly review already carries the step that retires it.
- The script's output keys. Four readers in one repo use them, and all four change in this spec's tasks.
- The `reviewedSha` key in `task-score`. It is one added key. `task-report` ignores it, and
  `claude-show-merge` is its one reader.

## Owed before approval

Geoff's two answers: on the two allow rules, `Bash(claude rm *)` and `Bash(claude --bg --resume *)`, and on a
`blocked` session in `claude-show-merge`. The resume rehearsal is done, and its record is the last section of
this file.

## Scoped sweep

The sweep read `BACKLOG.md` at `031ec8c9`: the `claude-config-alignment` section, and each On touch item whose
path a task's `Files:` line matches.

| Item | Mechanism today | Verdict | Reason |
| --- | --- | --- | --- |
| #128 | `chains.md:34-36` stops a branch that reads `blocked` | fold, `tick-text` | Four timelines above show the window |
| #129 | `claude-show-merge:549` pins the head; `SKILL.md:174` has no field | fold, `launch-text` and `merge-check` | |
| #130 | `claude-show-merge` reads no diff size | keep | Out of scope by Geoff's ruling |
| #116 | `SKILL.md` "Models" | keep | Waits for the spec-writing round |
| #115 | `docs/model-review/prompt.txt` | keep | Waits for the spec-writing round; `session-state` adds one paragraph and rewrites none of its lines |
| #139 | `claude-worktree-busy:73-93` | fold, `session-state`, reworded | As filed it did not reproduce; the second caller does |
| #120 | `SKILL.md:34` | fold, `launch-text` | |
| #96 | `SKILL.md:28-34`, `chains.md:36-37`, `watcher.md` | fold, `launch-text` and `tick-text` | |
| #95 | `chains.md:35` | fold, `tick-text` | Two transcripts above end in an API error |
| #8 | `.claude/skills/dotfiles-pass/SKILL.md:27` | keep | A CI workflow lives under `.github/**`, outside `launch-text`'s files |
| #54 | `cleanroom` `usage_cost`, `transcript_totals` | keep | `gate-green` rewrites `record_state` only |
| #55 | `cleanroom` `verdict()` | keep | The same |
| #106, #107 | `claude/.claude/settings.json` | keep | Matched only if Geoff grants the `claude rm` rule; one allow line rewrites none of theirs |
| #114 | trigger item | reword | Gains two lines: fix the 16 `proof.sh` pipes and drop the SC2337 exclusion; change case 1's fourth expectation to `claude-sessions` |
| #137 | Unplaced | reword | Part (d) folds into `launch-text`; parts (a), (b), (c), and (e) stay |

The task that closes each item, for Geoff's session to act on after that task merges:

| Task | Closes |
| --- | --- |
| `gate-green` | #144, #112 |
| `session-state` | #138, #139, #136 |
| `tick-text` | #128, #134, #95, and the tick half of #96 |
| `launch-text` | #140, #120, #131, #132, #133, #141, #142, #137 part (d), and the launch half of #96 |
| `merge-check` | #129, #135 |

#133's first half, a finished session that reads `blocked`, is #128's rule in `tick-text`. Its cleanup is in
`launch-text`, so that task closes it.

The sweep ran inline in the session that wrote the spec. The `standards:backlog-sweep` skill asks for one
read-only subagent per repo, and none was dispatched.

One new item: `claude-waiting` still reads `claude agents --json --all`, so a stale `working` row prints under
"Working sessions". Placement: on touch `bin/.local/bin/claude-waiting`.

## The resume rehearsal (2026-12-03, Claude Code 2.1.336)

Run by Geoff's session in `~/Projects/cc-desk-scratch`, on a session started with the launch line (`--bg --name
resume-probe --model sonnet --effort low --permission-mode auto --settings '{...CLAUDE_TASK_SESSION...}'`). Each
step ran one `printf` of `${CLAUDE_TASK_SESSION:-unset}` and `$PWD` to a marker file.

1. The launch: marker `1 /var/home/glw907/Projects/cc-desk-scratch`. The row read `done` with a live pid, and
   `state.json` had `worktreePath: null` (the goal made no edit, so no worktree was made).
2. `--resume <sessionId>` with the launch flags, on that finished session whose process was still alive: "session
   e0e452fd is already running in the background, so this started a copy as 0255a806."
3. The same, after `claude stop e0e452fd` (row then `done`, pid `null`): "background session e0e452fd keeps its own
   saved options, so the flags you passed started a copy as ecdff9d1. Without flags, the same command continues
   e0e452fd itself."
4. `claude --bg --resume <sessionId> "<prompt>"` with no flags, after the stop: "woke session e0e452fd with its
   saved options (--name, --effort, --permission-mode, --settings, --model)." Same id; marker `1
   /var/home/glw907/Projects/cc-desk-scratch`, so `CLAUDE_TASK_SESSION` survives and the merge denial holds.

All three probe sessions were stopped and removed with `claude rm`; the scratch checkout is clean.

### The second rehearsal: a session mid-goal in its worktree (2026-12-04)

A launch-line session (`resume-probe-2`, `8164f0ef`) wrote and committed `probe.txt`, which made its worktree
`.claude/worktrees/probe-goal` on branch `worktree-probe-goal`; its row's `cwd` was that worktree. It then waited in a
foreground loop. `claude stop 8164f0ef` left the row `stopped` with pid `null` and kept the worktree. `claude --bg
--resume <sessionId> "Continue toward the goal."` printed "woke session 8164f0ef with its saved options", and after
the wait was released the goal's last step wrote `1 /var/home/glw907/Projects/cc-desk-scratch/.claude/worktrees/probe-goal
worktree-probe-goal`: same id, same worktree and branch, `CLAUDE_TASK_SESSION` still `1`, goal still in force.
`claude rm` then kept the session for its unpushed commit and named `--discard-unpushed`, which the new deny rule
refuses; pushing the branch first let `claude rm` remove it.
