# Process refinement after the first week

Status: draft. It waits on Geoff's approval.

This plan fixes what the first week of `building-from-specs` showed. Four tasks in `glw907/workstation` carry
it. The evidence is in `../research/2026-11-28-process-review/README.md`, and the checks behind this page are in
`spec-checks.md` beside it.

## Intent

Geoff asked on 2026-11-28 for "a plan to implement the refinements and bug fixes" that the review found. His
standing words shape it: "I don't want to be inventive here. I'd prefer to follow established best practice",
and process rules stay in text a model reads, since "Go tools, less so".

- Goals: no session fights the goal checker, Geoff never has to ask what waits on him, small work carries small
  paperwork, and a chain runs overnight without him.
- Non-goals: the future of cc-desk; backlog #108, #113, #114, #115, #116, #119, and #126; a full run of the
  `spec-writing` evaluation suite, which cost 37 and 110 dollars before.
- Failure: `SKILL.md` ends longer than it starts, a new script holds a process rule, or the proof run
  shows the checker refusing a session more than twice.

## Geoff's rulings

He answered the draft's six questions "As recommended on all six" on 2026-11-28.

1. A child task waits for its parent to merge.
2. Show is the tier wherever the files allow it, and four more repos get Ask-only lists.
3. "Direct changes" widens to one commit he asked for in the session that passes the repo's gate and touches no
   sign-in or data path.
4. The waiting report is one read-only stdlib Python script, plus one line at session start.
5. The 85 percent usage ceiling stays the default, and a chain's start prompt may name another.
6. The leftovers are cleared. `spec-checks.md` lists what went and what stayed.

One call departs from the draft's ruling 3, which also barred every Ask-only path. The workstation's list holds
`bluefin/**`, and `bluefin/gnome-settings.txt` is backlog #127's example of a change that should land directly.
The rule keeps today's narrower bar: in a path that runs unattended work, which `dotfiles-pass` lists for the
workstation, only wording lands directly.

One question is open, and the plan works with either answer. Auto mode refused `claude stop` eight times in 30
days. Recommended: Geoff's session adds the allow rule `Bash(claude stop *)` as a direct change.

## Approaches considered

A script for the chain's tick would put process rules in code, and a serial chain makes the tick short enough
to stay as prose. Claude Approvals could stand in for `claude-show-merge`, but it is a Team and Enterprise beta
and approves without merging.

## Mechanisms

The review's "Refinements" table labels each mechanism. Three are invented: the word limits, the "Direct
changes" wording, and the 60-line limit on an initiative's STATUS.

## When it goes wrong

- The proof run still shows refusals: the exit sentence is reworded once and the run repeats. A second failure
  goes to Geoff.
- A Show merge is wrong: Geoff's "Revert" undoes it.
- A session is stopped past its clause: its work is already pushed, and its draft stays open. If `claude stop`
  is refused, the session runs on, `claude-waiting` lists it, and Geoff stops it.
- `claude-waiting --brief` fails or takes more than 5 seconds at session start: the line is skipped.

## Tasks

The four tasks touch separate files and build on nothing. Geoff's session first commits this page with `Status:
approved`, because `claude-show-merge` reads the spec as it was committed before a pull request opened. It
launches `busy-check`, `waiting-report`, and `process-text` from `~/.dotfiles`, then `ask-only-lists` when one
ends. `busy-check` merges as Show. Geoff's session asks about the others in the order `waiting-report`,
`ask-only-lists`, `process-text`, so the skill's text lands after the scripts it names. It closes each backlog
item when its task merges. `standards:diff-reviewer` reads every task, and none is sign-in or data work.
`task-report` puts workstation's median task at 29 minutes since 11-18 (p90 146, 12 tasks).

Tasks 2 and 3 share one assumption. A `claude agents --json --all` row holds `id`, `cwd`, `kind`, `startedAt`,
`sessionId`, `name`, and `state`, and a background session's command line holds `--session-id <sessionId>`.
`spec-checks.md`, "Session rows", has the probe: 466 finished rows and one recorded command line. No `working`
or `blocked` row exists today, so both tests use hand-made rows.

Each done item's command runs from the task's worktree root unless its table says otherwise.

### Task 1: the process text

Name: process-text

Tier: ask

Files: `claude/.claude/skills/building-from-specs/**`, `claude/.claude/CLAUDE.md`

60 minutes, above the median because it rewrites "Chains". It changes only the rules below. Line 26 of the
global file, the busy check before a session enters a repo, stays.

- Goals. Every goal ends with one exit sentence: it is met when each item holds or is listed unmet with its
  reason, and the pull request is ready or is a draft that says what remains. A condition names only what a
  transcript can show, never a review verdict, a route, or the session ending. It travels in a quoted
  here-document.
- Review. Findings left after the second read go to `## For Geoff`. So does a finding whose fix adds behavior the
  spec didn't name. A task that takes outside input says who is trusted, and the reviewer's brief says it too.
- Sessions. A task session pushes after every commit. The loop in `references/watcher.md` also exits once the
  task's clause has passed, and the launching session then runs one bare `claude stop <id>`. A chain's tick does
  the same.
- Launch. The check that `claude-worktree-busy` exits 0 for the main checkout goes, because a task works in a
  separate worktree. The `--settings` value stays.
- Chains. A child launches from the default branch after its parent merges. The `Built on` line, the base
  change, the Current check, and the refresh task go. A pending CI run waits. A chain's start does its checks
  while Geoff is present, and its STATUS launch prompt names his session and quotes the `/loop` line. A start
  prompt may name a usage ceiling other than 85 percent.
- Merging. A spec's author marks `Tier: show` wherever the files allow it, and a task with no such line is still
  Ask. A ready pull request is reported with everything its merge waits on, as `claude-waiting` prints it. In
  step 5, an error about a branch already gone is expected.
- Size. A spec holds at most 600 words plus 300 a task outside its done-item tables, with its evidence in a
  research file. A pull request body holds at most 500 words outside one folded section for the goal items.
  Under "Records", an initiative's STATUS holds 60 lines.
- "Direct changes". A change lands directly when Geoff asked for it in the session, it is one commit, it passes
  the repo's gate, it touches no sign-in or data path, and in a path that runs unattended work it changes wording
  only. The allow-rule line stays, and the other bullets go. `SKILL.md` line 8 and lines 12 and 113 of the global
  file match it.
- `evals/evals.json` line 14 stops naming the busy check at launch.

The reviewer reads each rule above against the diff. The table holds what a command can show.

| Done item | Command, from the skill's folder | Today | Holds when |
| --- | --- | --- | --- |
| Shorter skill | `wc -w < SKILL.md` | 3417 | 3000 or less |
| Spec guide no longer | `wc -w < references/writing-a-spec.md` | 1259 | 1259 or less |
| No unmerged parent | `grep -c 'Built on' SKILL.md references/chains.md` | 1 and 2 | 0 and 0 |
| Exit sentence | `grep -c 'listed unmet' SKILL.md` | 0 | 1 or more |
| Here-document | `grep -c "GOAL'" SKILL.md` | 0 | 1 or more |
| Old bar gone | `grep -c 'one-sentence' SKILL.md ../../CLAUDE.md` | 1 and 2 | 0 and 0 |
| Old bullet gone | `grep -c 'adds no public surface' SKILL.md` | 1 | 0 |
| Busy check off the launch | `grep -c 'claude-worktree-busy' SKILL.md evals/evals.json` | 2 and 1 | 1 and 0 |
| Stop past the clause | `grep -c 'claude stop' references/watcher.md` | 0 | 1 or more |
| Waiting report named | `grep -c 'claude-waiting' SKILL.md` | 0 | 1 or more |
| Spec limit | `grep -c '600 words' references/writing-a-spec.md` | 0 | 1 or more |
| Graders agree | `python3 evals/run_evals.py --suite spec-writing --check-graders; echo $?` | 0 | 0 |
| Skill loads | `python3 evals/run_evals.py --case N --model sonnet --state on --scratch "$(mktemp -d)" --out "$(mktemp -d)"`, N from 1 to 4 | prints `"loaded": true` | prints it for each |

### Task 2: the busy check

Name: busy-check

Tier: show

Files: `bin/.local/bin/claude-worktree-busy`, `tests/claude-worktree-busy.test.sh`

The check already skips a finished session's row. Its process check does not. A finished background session can
leave a `claude bg-pty-host` process and its child, and each command line holds `--session-id <sessionId>` and,
in the goal's text, the checkout's path. The new rule: a command line that holds `--session-id` counts only when
a `claude agents --json` row with that `sessionId` isn't finished. When the rows can't be read, the process
counts as it does today. A command line without `--session-id` counts as today, so every existing case stays as
written. 30 minutes.

| Done item | Command | Today | Holds when |
| --- | --- | --- | --- |
| Free case | `grep -c 'finished session process' tests/claude-worktree-busy.test.sh` | 0 | 1 or more |
| Busy case | `grep -c 'working session process' tests/claude-worktree-busy.test.sh` | 0 | 1 or more |
| Test passes | `bash tests/claude-worktree-busy.test.sh` | prints `OK: claude-worktree-busy` | prints it |

### Task 3: the waiting report

Name: waiting-report

Tier: ask

Files: `bin/.local/bin/claude-waiting`, `tests/test_claude_waiting.py`, `tests/fixtures/claude-waiting/**`, `scripts/check.sh`, `claude/.claude/gather-dotfiles.sh`, `tests/gather-dotfiles-initiatives.test.sh`

Bare `claude-waiting` prints four lists: blocked sessions, each with the last message of its transcript
(`~/.claude/projects/*/<sessionId>.jsonl`); ended sessions whose pull request is open; working sessions with
their minutes; and every open pull request under `glw907` that is no draft, with what its merge waits on. That
is the CI result, the tier, and any `## For Geoff` or `## Before merge` heading. A session's pull request is the
one on the branch of its `cwd`.

`claude-waiting --brief` makes two reads, `claude agents --json --all` and one `gh search prs --owner glw907
--state open`. It prints one line counting blocked sessions and ready pull requests, or nothing. Both forms
write nothing. `gather-dotfiles.sh` runs the brief form under `timeout 5`, and skips it in a task session
(`CLAUDE_TASK_SESSION=1`). The repo is public, so fixtures are hand-made, with ids, paths, and text replaced.
The gate runs a test only when `scripts/check.sh` names it. 45 minutes.

| Done item | Command | Today | Holds when |
| --- | --- | --- | --- |
| Script exists | `test -x bin/.local/bin/claude-waiting; echo $?` | 1 | 0 |
| Test on hand-made input | `uv run --with pytest --no-project python -m pytest tests/test_claude_waiting.py -q` | no such file | exits 0 |
| Gate runs it | `grep -c 'claude-waiting' scripts/check.sh` | 0 | 1 or more |
| Session-start line | `grep -c 'claude-waiting --brief' claude/.claude/gather-dotfiles.sh` | 0 | 1 or more |
| Quiet in a task session | `grep -c 'CLAUDE_TASK_SESSION' claude/.claude/gather-dotfiles.sh` | 0 | 1 or more |

### Task 4: the Ask-only lists

Name: ask-only-lists

Tier: ask

Files: `bin/.local/bin/claude-show-merge`, `tests/test_claude_show_merge.py`

It adds Ask-only lists for `dubplate`, household-it, cc-desk, and standards, each drawn from that repo's sign-in,
data, CI, and Claude-settings paths. It removes the `BUILT_ON` pattern and the lines of `check_current` that read
a body's first line, and keeps the rest of that check. Two tests use `glw907/standards` as the repo with no list
and take a made-up name. Geoff approves the lists with the pull request. 30 minutes.

| Done item | Command | Today | Holds when |
| --- | --- | --- | --- |
| Four lists | `bin/.local/bin/claude-show-merge --ask-only glw907/<repo>; echo $?` | 1 for each | 0, with its globs |
| No `Built on` handling | `grep -c -i 'built.on' bin/.local/bin/claude-show-merge` | 4 | 0 |
| Tests pass | `uv run --with pytest --no-project python -m pytest tests/test_claude_show_merge.py -q` | 60 passed | exits 0 |

## After the tasks merge

Geoff's session launches one stub task in `glw907/cc-desk-scratch` whose goal holds an item nothing can meet. The
plan has worked when the session ends `done`, its draft pull request lists the item unmet, and the checker
refused it twice or less.

## Backlog sweep

A fresh reader swept the workstation backlog at `f5e3a7c9`. Approving this plan approves these edits.

- Task 1 closes #117, #118, #121, #122, #123, #124, and #125.
- Task 1 answers #127 except its `config-change` skill. Tasks 1 and 2 answer #120 except the session count,
  which includes a task's `claude -p` children. Each is reworded to what is left when its tasks merge.
- #70 is reworded now: its line moved from 173 to 196.
- #114 gains the evaluation case that #123 asks for.
- #8, #69, #108, #113, #115, #116, #119, and #126 stay, stamped as swept.

## Calls made

- Tasks 1, 3, and 4 are Ask: they change how unattended work runs, what prints at session start, and what
  may merge without Geoff.
- The Ask-only lists stay in `claude-show-merge`, where no task session in another repo can edit them.
