# Chains read real session state and check more before launch and merge

Status: built. All five tasks merged on 2026-12-04 as workstation 304 to 308. Approved: Geoff approved it on 2026-12-03 ("approved"), with the default to both questions in
"Before approval". The allow and deny rules of question 1 landed as workstation `6f1a167b`.

Evidence: `../research/2026-12-03-process-cleanup.md`.

## Intent

Geoff, 2026-12-03: "I'd like to organize a process cleanup round before I start the next round of development on
cairn and dubplate."

- Goal: the next chains, `errors` and `editor` in cairn-cms and `intake-2` in `dubplate`, run unattended and never
  stall on a stale session row, a finished session that reads `blocked`, a red gate, or a launch fault a
  check could catch.
- Non-goals: the spec-writing items (#137 parts a, b, c, and e, #143, #90, #114 to #116), which wait with
  pull request 298 so the $34 suite rerun is paid once; the guard hooks (#101 to #107, #51); and #130.
- Failure: `SKILL.md` ends longer than it starts, the script holds a process rule or fails when `state.json`
  is missing, or a task edits `references/writing-a-spec.md` or a file under `building-from-specs/evals/`.

## Geoff's rulings

In the 2026-12-03 brainstorm he approved the script and its four readers, the monthly review as the watch on
the upstream fix, and the rules of #141, #95, #131, #129, and #137 part (d). "Calls made" lists what Claude
added.

## Approaches considered

1. **One script that reports facts to four readers (the pick).** A hand step is where the tick slipped:
   `adopt-cairn-pub` ran 59 minutes against a 20-minute clause (#134).
2. **Patch each reader.** The plainest way. The tick keeps computing ages by hand.
3. **Run `claude rm` on stale rows and wait for upstream.** #128 and #133 stay open.

## Mechanisms

- `claude agents --json`, `claude stop`, and `claude rm` are documented
  (<https://code.claude.com/docs/en/agent-view>). `claude rm` ran here today.
- Reading `~/.claude/jobs/<id>/state.json` is invented. That page says "Read it through `claude agents
  --json` instead of parsing the file", so each value has a fallback.
- `claude --bg --resume <sessionId> "<prompt>"` with no other flag wakes a stopped session in place, and any
  flag starts a copy (probe: the research file's rehearsal).

## The script

`claude-sessions [--all]`, one stdlib Python file, prints the rows of `claude agents --json` (`--all` passes
through) as a JSON array, each unchanged except for these keys:

- `state` holds the `state.json` state when the row reads `working` or `blocked`, its `pid` is missing or
  dead, and the file reads `done`, `stopped`, or `failed`. `listed` then holds what the row said.
- `alive`, `ageMin` (minutes since `startedAt`), `clauseMin` (the goal's `stop after <n> minutes`), `worktree`,
  `detail`, `apiError` (the transcript ends in an API error), and `parent` (the `id` of the row whose process
  is an ancestor of this row's). Each is `null` when its source can't be read.

The first time it corrects a row it appends a line to `${XDG_STATE_HOME:-~/.local/state}/claude-sessions.jsonl`:
the time, the id, both states, and the Claude Code version. It exits 2 when the list can't be read.
Tests set `CLAUDE_SESSIONS_JOBS` and `CLAUDE_SESSIONS_NOW`. A script that reads it runs the copy beside itself.

## When it goes wrong

- On exit 2 the busy check skips its session check, and a tick launches and merges nothing.
- A CI job that took over 80 percent of its `timeout-minutes` in any of its last ten completed runs holds a
  chain's start until the spec waives it by name.
- When issue 86005 closes, or the log gains no line for 30 days, the monthly review files an item to retire
  the correction.

## Assumptions

The least proven: `state.json` keeps its `state`, `detail`, `intent`, `worktreePath`, and `linkScanPath` keys
(probe: 446 files). Every task after `gate-green` rests on it. Whether `startedAt` resets on a resume is
unknown, so a resumed task's age counts from its resume comment.

## Files and searches

Run with `git grep -n -E` outside `docs/`, the backlog files, and evaluation results. The research file lists
or dismisses every hit, and the hits that change are in the tasks' `Files:` lines. `claude agents|agents
--json`: 17 hits. `task-score|openFindings`: 16. `no checks reported`: 6. `claude stop`: 4. `claude-waiting`,
`workstation-sync`, and `claude-show-merge:436` stay.

## Commands and refusals

Tasks run the Edit tool, `grep`, `wc`, `awk`, `jq`, `git`, `bash scripts/check.sh`, `bash scripts/gate.sh`,
`uv run --with pytest`, `gh pr create`, and the probes' commands. None is among the denials log's 175 rows
since 2026-11-03. Its 16 refusals of `kill` and `pkill` are why each probe starts a process that exits by
itself.

## Live sessions

Only Geoff's session, `dotfiles-18`, is in `~/.dotfiles`, and `claude-worktree-busy ~/.dotfiles` exits 0 from
it. No open pull request changes a file below.

## Before approval

Two questions are Geoff's. The tasks follow the defaults.

1. May his session add two allow rules as direct changes? One is `Bash(claude rm *)`, paired with deny rules
   for `--discard-unpushed` and `--force-remove-worktree`, which its wildcard also covers. The other is
   `Bash(claude --bg --resume *)`. A tick needs them to clean up after a Show merge and to resume, and auto
   mode refused `claude rm` on 2026-11-29. Default: yes to both. On no to the first, `launch-text` item 8
   drops `claude rm <id>` and keeps the `git worktree unlock` cleanup. On no to the second, `tick-text` item
   5 leaves and #95 stays open.
2. May `claude-show-merge` merge a Show task whose session reads `blocked` when every other check passes?
   Default: yes, since the new head check refuses a commit made after the review. On no, the
   `blocked_session` test in `merge-check` asserts an ask.

## Tasks

Stops: `gate-green`, Geoff's merge, which every other task waits on; then `session-state`, which the three
after it wait on; then `tick-text`, which nothing waits on, and `launch-text`, which `merge-check` waits on;
then `merge-check`, which nothing waits on.

Done items run from the worktree's root on the final commit. The research file's "Probes" section holds the
functions they name and the line that loads them. A quoted phrase appears in the text word for word.
Tasks 1 to 4 build on Opus and task 5 on Sonnet, all at medium, and `standards:diff-reviewer` reads each. No
task edits `BACKLOG.md`: Geoff's session closes a task's items after its merge.

### Task 1: the gate passes again

Name: gate-green
Tier: ask
Files: `bin/.local/bin/{kitty-headless-shot,workstation-sync,workstation-syncthing,cleanroom}`, `scripts/{check.sh,gate.sh,check-py-comments.sh}`, `scripts/secrets/{secret-set.sh,sync.sh}`, `tests/{check-lanes,maintain-projects,gather-dotfiles-initiatives,pass-sitting,phonebook-units}.test.sh`, `tests/test_cleanroom.py`
Parent: none

1. In each of the 26 SC2337 findings outside the evaluation fixtures, `grep` reads a here-string or a process
   substitution, not a pipe, and nothing silences the code in place. At `secret-set.sh:166,207` a failed
   `age --decrypt` still fails the check. The three SC2336 findings become `cp -R`.
2. `scripts/check.sh`: the `proof.sh` branch excludes SC2337 beside SC2164. The `pytest` and `worktree-busy`
   claims gain `claude-sessions`.
3. `cleanroom`: `record_state` writes `state.json` before the ledger row, and one test asserts the order.

| Item | Claim | Command | Today | After |
| --- | --- | --- | --- | --- |
| 1 | The `shellcheck` leg passes with nothing silenced | `bash scripts/check.sh --leg shellcheck >/dev/null 2>&1; echo $?; silenced` | `1`, `0`, `0` | `0`, `0`, `0` |
| 2 | Only the `proof.sh` exclusion grew | `grep -o -- '--exclude=[A-Z0-9,]*' scripts/check.sh \| tr '\n' ' '` | `--exclude=SC2140 --exclude=SC2164` | `--exclude=SC2140 --exclude=SC2164,SC2337` |
| 3 | A failed decrypt still fails the check | `secret_verify` | `control: exit 0 store changed`, then two lines ending `exit 1 store unchanged` | the same three lines |
| 4 | `state.json` is written first | `cleanroom_order` | `['ledger', 'state']` | `['state', 'ledger']` |
| 5 | A test asserts the order | `py tests/test_cleanroom.py -q -k record_state; old_script bin/.local/bin/cleanroom tests/test_cleanroom.py -k record_state` | `24 deselected`, twice | a line starting `1 passed`, then one starting `1 failed` |
| 6 | A change to the new script runs its legs | `CHECK_CHANGED_FILES=bin/.local/bin/claude-sessions bash scripts/check.sh --changed --plan 2>/dev/null \| grep -c -x -E 'pytest\|worktree-busy'` | `0` | `2` |
| 7 | No guarded file changed | `guarded` | `0` | `0` |
| 8 | The gate passes | `bash scripts/gate.sh` | `gate exit: 1` | `gate exit: 0` |

Second reviewer: `standards:web-auth-security-reviewer`, for the two secrets scripts. Minutes: 45 (#287, a
script and its test, 11 measured, twice; two reviews at 13). Clause: 90.

### Task 2: session state

Name: session-state
Tier: ask
Files: `bin/.local/bin/claude-sessions`, `bin/.local/bin/claude-worktree-busy`, `tests/test_claude_sessions.py`, `tests/claude-worktree-busy.test.sh`, `docs/model-review/prompt.txt`
Parent: gate-green

1. `claude-sessions`, as "The script" gives it, with tests that assert each key. Sessions write the files it
   reads, so it prints their values as data and runs none.
2. `claude-worktree-busy` reads its rows from `claude-sessions`, so a dead row whose file reads `done` is
   finished. A command line that runs `claude-worktree-busy` never counts. The process message names the
   command.
3. `docs/model-review/prompt.txt` step 4 gains one paragraph: read `claude-sessions.jsonl` and `gh issue view
   86005 --repo anthropics/claude-code`, then act as "When it goes wrong" says.

| Item | Claim | Command | Today | After |
| --- | --- | --- | --- | --- |
| 1 | The script runs | `bin/.local/bin/claude-sessions --help >/dev/null 2>&1; echo $?` | `127` | `0` |
| 2 | Its tests pass, and they assert | `py tests/test_claude_sessions.py -q; old_script bin/.local/bin/claude-sessions tests/test_claude_sessions.py` | `no tests ran`, twice | every test passes, then 6 or more fail on the pass-through stub |
| 3 | It corrects, keeps, and adds what "The script" says | `sessions_fixture` | four `No such file` errors, then `exit 127` | the six lines the research file gives |
| 4 | It lists every live row | `bin/.local/bin/claude-sessions --all \| jq length; claude agents --json --all \| jq length` | `No such file`, `445` | two equal numbers |
| 5 | The busy check frees a dead row and a waiter, and names a holder | `busy_fixture` | `exit 1` four times, then `0` | the five lines the research file gives |
| 6 | Its test reads a fixture jobs folder | `bash tests/claude-worktree-busy.test.sh; echo $?; grep -c 'CLAUDE_SESSIONS_JOBS=' tests/claude-worktree-busy.test.sh` | `0`, `0` | `0`, 1 or more |
| 7 | The review reads the log and can retire the script | `has docs/model-review/prompt.txt 'claude-sessions.jsonl' 'gh issue view 86005 --repo anthropics/claude-code' '30 days' 'retire the correction'` | `0 of 4` | `4 of 4` |
| 8 | No guarded file changed | `guarded` | `0` | `0` |
| 9 | The gate passes | `bash scripts/gate.sh` | `gate exit: 1` | `gate exit: 0` |

Minutes: 50 (#289, a new script with tests, 21 measured; #287, this busy check, 11; review 13; gate 6).
Clause: 100.

### Task 3: the tick and the watcher

Name: tick-text
Tier: ask
Files: `claude/.claude/skills/building-from-specs/references/chains.md`, `claude/.claude/skills/building-from-specs/references/watcher.md`
Parent: session-state

1. Step 2 runs `claude-sessions --all`, prints each `working` task's `ageMin` beside its clause, and reads
   the branch from `worktree`. Step 6 stops a task whose `ageMin` is past its clause.
2. Step 3 counts a task ready when its `state` is `done` or `blocked`, and its CI test points at `SKILL.md`
   "Merging" step 2. Step 6 stops a task that reads `blocked` with no ready pull request.
3. A task that isn't `working`, whose `apiError` is true and whose open draft pull request holds no resume
   comment, is resumed with this block, the stop only when `alive` is true:

   ```bash
   claude stop <id>
   claude --bg --resume <sessionId> "Continue toward the goal."
   ```

   The tick then comments `Resumed after an API error at <UTC time>.` A pull request with that comment is
   never resumed again, and the task's age counts from that comment.
4. A refused launch is a task session that is not `working` at the first tick after its launch, with no pull
   request. The watcher reports such a session's `detail`.
5. The watcher's loop and stop read `claude-sessions --all`.

| Item | Claim | Command | Today | After |
| --- | --- | --- | --- | --- |
| 1 | The tick reads the script and takes the branch from `worktree` | ``step $R/chains.md "A tick" 2 \| has - 'claude-sessions --all' '`worktree`'; grep -c 'claude agents' $R/chains.md; grep -c 'git -C <cwd>' $R/chains.md`` | `0 of 2`, `3`, `1` | `2 of 2`, `0`, `0` |
| 2 | The watcher reads the script and reports a refused launch | ``has $R/watcher.md 'claude-sessions --all' 'refused launch' '`detail`'; grep -c 'claude agents' $R/watcher.md`` | `0 of 3`, `3` | `3 of 3`, `0` |
| 3 | `blocked` can be ready, and only an unready one stops | ``step $R/chains.md "A tick" 3 \| has - '`done` or `blocked`' '"Merging" step 2'; step $R/chains.md "A tick" 6 \| has - '`blocked` with no ready pull request'; step $R/chains.md "A tick" 6 \| has - '`failed`, `blocked`, or `stopped`'; grep -c 'passes only in' $R/chains.md`` | `0 of 2`, `0 of 1`, `1 of 1`, `1` | `2 of 2`, `1 of 1`, `0 of 1`, `0` |
| 4 | Ages print, stop a task, and restart at a resume | ``step $R/chains.md "A tick" 2 \| has - '`ageMin`' 'beside its clause'; step $R/chains.md "A tick" 6 \| has - '`ageMin` is past its clause'; has $R/chains.md 'from that comment'`` | `0 of 2`, `0 of 1`, `0 of 1` | `2 of 2`, `1 of 1`, `1 of 1` |
| 5 | The resume is the rehearsed form, once | ``grep -A1 -E '^ *claude stop <id>$' $R/chains.md \| tail -1 \| sed 's/^ *//'; grep -F -- '--bg --resume' $R/chains.md \| grep -c -E -- '--(settings\|model\|effort\|permission-mode\|name)'; has $R/chains.md '`apiError`' '`alive`' 'Resumed after an API error at' 'never resumed again'`` | an empty line, `0`, `0 of 4` | `claude --bg --resume <sessionId> "Continue toward the goal."`, `0`, `4 of 4`; the item leaves on a no to question 1's second rule |
| 6 | A refused launch has its two conditions | ``has $R/chains.md 'not `working` at the first tick after its launch' 'no pull request'`` | `0 of 2` | `2 of 2` |
| 7 | The files stay near their size | `wc -w < $R/chains.md; wc -w < $R/watcher.md` | `756`, `204` | 880 or fewer, 235 or fewer |
| 8 | No guarded file changed | `guarded` | `0` | `0` |
| 9 | The gate passes | `bash scripts/gate.sh` | `gate exit: 1` | `gate exit: 0` |

Minutes: 35 (#286, the same files, 23 measured; review 13). Clause: 70.

### Task 4: launch and merge text

Name: launch-text
Tier: ask
Files: `claude/.claude/skills/building-from-specs/SKILL.md`, `claude/.claude/skills/building-from-specs/references/launching.md`, `.claude/skills/dotfiles-pass/SKILL.md`
Parent: session-state

1. A new `references/launching.md` takes the three launch checks and the paragraph on the `--settings` keys,
   and `SKILL.md` points to it. It adds four checks. The goal holds 4,000 characters or fewer. Fewer than
   four sessions are working, read from `claude-sessions`, where a row with a `parent` doesn't count. The main
   checkout shows no `ahead`: Geoff pushes or drops the commit at a chain's start, and at a tick the goal
   says to leave it alone. At a chain's start or a lone launch, never at a tick, the default branch's newest
   completed runs and the 80 percent headroom test pass, or the spec waives the repo by name.
2. The launch line's goal opens with ``Load `building-from-specs` first.``, whatever goal block a spec
   supplies.
3. "Merging" step 2: `no checks reported` passes in a repo with no workflow that runs on `pull_request`, when
   the body quotes the gate's run on the head commit. When GitHub calls a pull request conflicting and `git
   merge-tree --write-tree origin/<default> origin/<branch>` exits 0, Geoff's session merges the default
   branch into it, waits for CI, and merges on his word.
4. "Merging" step 4 runs `claude stop <id>` before its pull, and step 5 starts with `claude rm <id>` and names
   question 1's fallback.
5. `task-score` gains `reviewedSha`, the full 40-character commit the review read. `openFindings` counts only
   findings in the task's files, and the rest go under `## Findings outside the task`.
6. `dotfiles-pass` lists `claude-sessions` among its unattended paths.

| Item | Claim | Command | Today | After |
| --- | --- | --- | --- | --- |
| 1 | `SKILL.md` is no longer | `wc -w < $S/SKILL.md` | `3109` | 3109 or fewer |
| 2 | The launch checks have a file | `ls $R/launching.md; grep -c 'references/launching.md' $S/SKILL.md; grep -c 'claude agents' $S/SKILL.md` | `No such file`, `0`, `1` | the path, 1 or more, `0` |
| 3 | The file holds each rule | `launch_rules` | `0 of 13` | `13 of 13` |
| 4 | The launch line's goal names the skill | ``grep -c -x -F '/goal Load `building-from-specs` first. <condition>' $S/SKILL.md; grep -c -x '/goal <condition>' $S/SKILL.md; has $S/SKILL.md 'whatever goal block a spec supplies'`` | `0`, `1`, `0 of 1` | `1`, `0`, `1 of 1` |
| 5 | The score carries the full reviewed commit | `grep -c -E '"reviewedSha": "[0-9a-f]{40}"' $S/SKILL.md; has $S/SKILL.md 'full 40-character'` | `0`, `0 of 1` | `1`, `1 of 1` |
| 6 | Outside findings have a rule and a heading | `has $S/SKILL.md '## Findings outside the task' "counts only findings in the task's"` | `0 of 2` | `2 of 2` |
| 7 | A repo with no PR CI merges on its quoted gate run | ``step $S/SKILL.md Merging 2 \| has - 'no workflow that runs on `pull_request`' "quotes the gate's run on the head commit"; grep -c '`workstation`: `no checks reported` passes' $S/SKILL.md`` | `0 of 2`, `1` | `2 of 2`, `0` |
| 8 | The stop comes before the pull, and step 5 removes the session | `step $S/SKILL.md Merging 4 \| flat \| grep -c 'claude stop <id>.*git pull --ff-only'; step $S/SKILL.md Merging 5 \| has - 'claude rm <id>' 'git worktree unlock'` | `0`, `0 of 2` | `1`, `2 of 2`; `1 of 2` on a no to question 1's first rule |
| 9 | The conflicting branch has its three steps | `has $S/SKILL.md 'git merge-tree --write-tree' 'merges the default branch into' 'waits for CI'` | `0 of 3` | `3 of 3` |
| 10 | The script is on the unattended list, not the secrets list | `pass_lists` | `0`, `0` | `1`, `0` |
| 11 | No guarded file changed | `guarded` | `0` | `0` |
| 12 | The gate passes | `bash scripts/gate.sh` | `gate exit: 1` | `gate exit: 0` |

Minutes: 40 (#286, this file, 23 measured; #293, a new reference file, 7; review 13). Clause: 80.

### Task 5: the merge script

Name: merge-check
Tier: ask
Files: `bin/.local/bin/claude-show-merge`, `tests/test_claude_show_merge.py`
Parent: launch-text

1. `check_review` fails when `reviewedSha` is missing or differs from the pull request's head.
2. `task_section`: when a `Name:`, `Tier:`, or `Files:` line for the task sits only inside a code fence, the
   problem says so.
3. `check_session` reads `claude-sessions`, never `claude agents`, and passes `done` or `blocked`.
4. The workstation Ask-only list gains `bin/.local/bin/claude-sessions`.

| Item | Claim | Command | Today | After |
| --- | --- | --- | --- | --- |
| 1 | The new tests assert | `old_script bin/.local/bin/claude-show-merge tests/test_claude_show_merge.py -k 'reviewed_sha or blocked_session or code_fence or reads_claude_sessions'` | `66 deselected` | 5 or more failed; 4 or more on a no to question 2 |
| 2 | The fence is named | `fence` | ``['no section holds `Name: demo`']`` | the problem also holds `inside a code fence` |
| 3 | The session check reads the script | `grep -c '"agents"' bin/.local/bin/claude-show-merge; grep -c 'claude-sessions' bin/.local/bin/claude-show-merge` | `1`, `0` | `0`, 1 or more |
| 4 | The script is Ask-only | `bin/.local/bin/claude-show-merge --ask-only glw907/workstation \| grep -c -x 'bin/.local/bin/claude-sessions'` | `0` | `1` |
| 5 | The tests pass | `py tests/test_claude_show_merge.py -q` | `66 passed` | 71 or more passed, none failed |
| 6 | No guarded file changed | `guarded` | `0` | `0` |
| 7 | The gate passes | `bash scripts/gate.sh` | `gate exit: 1` | `gate exit: 0` |

Minutes: 35 (#288, this script, 11 measured, twice; review 13). Clause: 70.

## Backlog sweep

The spec closes no milestone. The research file has the scoped sweep's reasons and the task that closes each
item.

- Fold: #128, #129, #120, #96, #95, and #139, reworded to the second caller.
- Keep: #130, #116, #115, #8, #54, #55, and, if an allow rule lands, #106 and #107.
- Reword: #114 gains the 16 `proof.sh` pipes, with their exclusion, and evaluation case 1's fourth
  expectation. #137 keeps parts (a), (b), (c), and (e).
- New: `claude-waiting` still reads `claude agents --json`, on touch `bin/.local/bin/claude-waiting`.

## Calls made

- The two secrets scripts are fixed, not excluded, so `gate-green` takes the second reviewer.
- The launch checks move to `references/launching.md`, so `SKILL.md` holds its size.
- #139's fix skips any command line that runs the busy check.
- The resume mark is a pull request comment, and a resumed task's age counts from it.
- A refused launch is a session not `working` with no pull request: an over-length goal sets no `needs`, so
  the script prints `detail`.
- A missing `pid` counts as dead, and `reviewedSha` is the full 40-character SHA.
- `check_session` reads the script, and the watcher's loop passes `--all`.
- The headroom limit is 80 percent.
- `claude-sessions` joins the workstation Ask-only list, since the merge script reads it, so `session-state`
  is Ask though its files allow Show.
- `chains.md` may grow from 756 to 880 words for its four new rules; the brief's "should not grow" was
  Claude's aim, not Geoff's ruling.
- The review cites issue 86005 only, since 84270 closed before #138's rows appeared.
- #112's live test is skipped on pavilion, so a probe and a new test show the order.
