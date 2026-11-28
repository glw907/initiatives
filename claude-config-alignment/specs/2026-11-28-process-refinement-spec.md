# Process refinement after the first week

Status: draft. It waits on Geoff's six answers under "Questions for Geoff".

This plan fixes what the first week of `building-from-specs` showed. It rewords goals so a session can end, caps
the review loop, shortens specs and pull request bodies, turns the Show tier on, makes chains serial, fixes the
busy check, and adds a report of what waits on Geoff. Four tasks in `glw907/workstation` carry it, after a
cleanup in Geoff's session. The evidence is in `../research/2026-11-28-process-review/README.md`.

## Intent

Geoff asked on 2026-11-28 for "a plan to implement the refinements and bug fixes" that the review found. His
standing words shape it: "I don't want to be inventive here. I'd prefer to follow established best practice",
and process rules stay in text a model reads, since "Go tools, less so".

- Goals: no session fights the goal checker; Geoff never has to ask what waits on him; small work carries small
  paperwork; a chain runs overnight without him.
- Non-goals: the future of cc-desk, which his 11-20 ruling parks; backlog #108, #113, #114, #115, #116, #119, and #126.
- Failure: `SKILL.md` ends longer than it starts, a new script holds a process rule, or the proof run under
  "After the tasks merge" still shows the checker refusing a session more than twice.

## Questions for Geoff

Each has a recommendation, and "as recommended" answers all six.

1. Does a child task wait for its parent to merge? Recommended: yes. Today a child can build on an unmerged
   parent, which needs the `Built on` line, the base change, the Current check, and the refresh task. Waiting removes
   all four. The cost is that an Ask parent holds its children until your next sitting, and question 2 keeps that
   rare. Otherwise the four stay, and backlog #122 still needs a fix.
2. Is Show the tier wherever the files allow it? Recommended: yes. A spec marks a task `Tier: show` unless it
   touches an Ask-only path, and `dubplate`, household-it, cc-desk, and standards get Ask-only lists that you
   approve in task 4's pull request. Otherwise every task stays Ask, and you approve each merge.
3. Does "Direct changes" widen? Recommended: a change lands directly when you asked for it in the session, it
   is one commit, the repo's gate passes, and it touches no sign-in or data path and no Ask-only path. Otherwise the bar stays at a diff that fits one
   sentence and adds no setting.
4. Is the waiting report a script? Recommended: yes, one stdlib Python file, `claude-waiting`, that only reads
   and prints, plus one line at session start when something waits. The other choice is steps in the skill that a
   session runs by hand.
5. Does the 85 percent usage ceiling stay? Recommended: it stays as the default, and a chain's start prompt
   may name another figure, as you did by hand on 11-25. The other choices are no ceiling, or a fixed one.
6. May I clear the leftovers? Recommended: yes, as "Before the tasks" describes, with a dry run shown first.
   Otherwise the sessions and worktrees stay, and the busy check keeps reading this repo as busy.

## Approaches considered

Moving the chain's tick into a script would make it deterministic, and it would put process rules in code. A
serial chain makes the tick short enough to stay as prose, so the plan cuts the rules instead. Claude Approvals
could stand in for `claude-show-merge`, but it is a Team and Enterprise beta and approves without merging.

## Mechanisms

The review's "Refinements" table labels each mechanism as documented, community, assembled, or invented. Three
are invented, and each is a figure or a bar: the word limits, the "Direct changes" wording, and the 60-line limit
on an initiative's STATUS.

## When it goes wrong

- The proof run still shows refusals: the exit sentence is reworded once and the run repeats. A second failure
  goes to Geoff.
- A Show merge is wrong: Geoff's "Revert" undoes it, by the skill's "Merging".
- A session is stopped past its clause: its work is already pushed, and its draft pull request stays open.

## Before the tasks

Geoff's session does this directly, on his answer to question 6. Nothing here uses a force flag.

1. Stop the four `blocked` sessions: `merge-tiers` (`f9799fd1`), `show-proof` (`746e154b`), `show-proof-b`
   (`acf0723b`), and `dubplate-cleanup-overnight` (`f4294077`). Record the Show proof's result in
   `claude-config-alignment/STATUS.md` from the two proof transcripts.
2. In `dubplate`, remove each extra worktree whose branch is merged or pushed, and list any that isn't. Compare the
   six local `master` commits with the remote, carry over any backlog note the remote lacks, then reset local
   `master` to the remote. That reset is a hard one, and the dry run shows what it drops.
3. Cut `claude-config-alignment/STATUS.md` from 472 lines to 60, and bring the STATUS files of `dubplate` and `~/.dotfiles`
   up to date.

## Tasks

The four tasks touch separate files and build on nothing, so three launch at once. The fourth follows, because pavilion runs fewer than four sessions at a time.
Minutes rest on `task-report` for workstation since 11-18: median actual 29, p90 146, 12 tasks.

### Task 1: the process text

```text
Name: process-text
Tier: ask
Files: `claude/.claude/skills/building-from-specs/**`
```

It edits `SKILL.md`, `references/writing-a-spec.md`, `references/chains.md`, `references/watcher.md`, and
`references/repo-files.md`. It adds the goal's exit sentence. A done item may no
longer be a review verdict or a route. Findings left after the second read go to `## For Geoff`. A task session pushes after every commit.
The watcher stops a session past its clause with `claude stop`. A launch drops the busy check and
`worktree.baseRef`, and passes its goal in a quoted here-document. Chains become serial (question 1), and a
chain's start does its checks while Geoff is present and never asks after the loop is armed. A spec holds at most
600 words plus 300 a task, with its evidence in a research file. A pull request body holds at most 500 words
outside one folded section for the goal items. The task also rewrites "Direct changes" (question 3), makes Show
the default tier (question 2), and has a ready pull request reported with everything its merge waits on. It caps
an initiative's STATUS at 60 lines and names `claude-waiting` in "Merging". It answers backlog #117, #118, #121,
#122, #123, #124, #125, and #127. 60 minutes.

| Done item | Command, from the skill's folder | Today | Holds when |
| --- | --- | --- | --- |
| The skill is shorter. | `wc -w < SKILL.md` | 3417 | 3000 or less |
| The spec guide is no longer. | `wc -w < references/writing-a-spec.md` | 1259 | 1259 or less |
| No task builds on an unmerged parent. | `grep -c 'Built on' SKILL.md references/chains.md` | 1 and 2 | 0 and 0 |
| The launch line sets no base. | `grep -c baseRef SKILL.md` | 4 | 0 |
| A goal has its exit sentence. | `grep -c 'listed unmet' SKILL.md` | 0 | 1 or more |
| The skill's evaluation cases pass. | `python3 evals/run_evals.py`, with the flags its `--help` gives | not yet run | every case passes |

### Task 2: the busy check

```text
Name: busy-check
Tier: show
Files: `bin/.local/bin/claude-worktree-busy`, `tests/claude-worktree-busy.test.sh`
```

The check skips a process that belongs to a session whose state is `done`, `stopped`, or `failed`. It answers
backlog #120. This is the first real Show merge. 30 minutes.

| Done item | Command | Today | Holds when |
| --- | --- | --- | --- |
| A finished session's host no longer counts. | `bash tests/claude-worktree-busy.test.sh` | prints `OK: claude-worktree-busy`, with no such case | prints it with a case for a finished session |
| The `dubplate` checkout reads free once nothing works there. | `claude-worktree-busy ~/Projects/dubplate; echo $?` | 1 | 0 |

### Task 3: the waiting report

```text
Name: waiting-report
Tier: ask
Files: `bin/.local/bin/claude-waiting`, `tests/claude-waiting.test.sh`, `claude/.claude/gather-dotfiles.sh`
```

`claude-waiting` prints blocked sessions with their last question, ended sessions whose pull request is open,
ready pull requests with what each merge waits on, and working sessions with their minutes. It writes nothing.
The SessionStart script prints one line when the count is above zero. 45 minutes.

| Done item | Command | Today | Holds when |
| --- | --- | --- | --- |
| The command exists. | `command -v claude-waiting` | prints nothing | prints its path |
| Its test passes on recorded input. | `bash tests/claude-waiting.test.sh` | no such file | exits 0 |

### Task 4: the Ask-only lists

```text
Name: ask-only-lists
Tier: ask
Files: `bin/.local/bin/claude-show-merge`, `tests/test_claude_show_merge.py`
```

It adds Ask-only lists for `dubplate`, household-it, cc-desk, and standards, each drawn from that repo's sign-in,
data, CI, and Claude-settings paths, and it removes the `Built on` handling that serial chains no longer need.
Geoff approves the lists with the pull request. 30 minutes.

| Done item | Command | Today | Holds when |
| --- | --- | --- | --- |
| The `dubplate` repo has a list. | `claude-show-merge --ask-only glw907/dubplate; echo $?` | 1 | 0, with the globs printed |
| The tests pass. | `tests/test_claude_show_merge.py`, run as the repo's gate runs it | not yet run | exits 0 |

## After the tasks merge

Geoff's session launches one stub task in `glw907/cc-desk-scratch` whose goal holds an item nothing can meet. The
change has worked when the session ends `done`, its draft pull request lists the item unmet, and the checker
refused it twice or less.

## Calls made in this draft

- Tasks 1, 3, and 4 are Ask. They change how unattended work runs, what prints at session start, and what
  may merge without him.
- The Ask-only lists stay in `claude-show-merge`, where no task session in another repo can edit them.
- The word limits are 600 plus 300 a task for a spec and 500 for a pull request body. This plan is inside its
  limit of 1,800.
- A launch drops the busy check, because a task works in a separate worktree. The check stays for the pull and
  the cleanup after a merge.
- Auto mode needs no sandbox. The docs give its isolation as "None; a sandbox or container adds defense in
  depth".

## Still owed before approval

This draft carries the checks that could run today. After Geoff's answers, the final spec adds the file-list
searches with their hit counts, each task's commands read against the denials log, today's output for the two
checks marked "not yet run", the scoped backlog sweep, and one fresh reader.
