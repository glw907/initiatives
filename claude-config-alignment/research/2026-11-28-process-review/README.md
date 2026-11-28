# The spec-and-task process after its first week

Written for Geoff on 2026-11-28. The plan that follows from this review is
`../../specs/2026-11-28-process-refinement-spec.md`, and the checks behind the plan are in `spec-checks.md`. Those
checks corrected three things here: the `worktree.baseRef` row, the cause of the busy check's false stop, and the
"Direct changes" row.

The core of the process matches Anthropic's docs, and it worked. A spec, a fresh session under `/goal`, a fresh
reviewer, and a pull request carried `dubplate` through twelve merges in a week. The median task finished in less
than half its planned time. The problems sit around that core. Goals were worded so the goal checker could not pass
them. Nothing told you what was waiting on you. Specs, pull request bodies, and approvals grew larger than the
work. Chains hold the most rules and ran the worst. Most of the fixes are cuts and rewording in the skill. One
script needs a fix, and one small report is new.

## What matches the docs

Each of these follows a Claude Code docs page, and none needs a change.

- A written spec comes first, and a fresh session builds each task.
- The task runs under `/goal` in auto mode, with `denyInsteadOfPrompting` turning a prompt into a refusal.
- `claude agents --json` reads each session's state.
- `/simplify` runs first, then a fresh subagent reviews the branch.
- A person approves the merge.
- `SKILL.md` is 270 lines against the docs' limit of 500, and the global `CLAUDE.md` is 119 against 200.

Auto mode with no sandbox is also inside the docs. The permission-modes page gives the isolation needed for
hands-off auto mode as "None; a sandbox or container adds defense in depth".

## Where the setup departs from the docs

| The docs say | The setup does | What it cost |
| --- | --- | --- |
| The goal checker reads only the conversation. "It doesn't run commands or read files independently". | Goals held items the spec made impossible to meet, and gave a session no way to end with an item unmet. | Three sessions were refused 5, 17, and 12 times before they ended. |
| "To bound how long a goal runs, include a turn or time clause". The same small model judges that clause, and a background session has no hard limit. | The clause is twice the plan, and the median plan is 2.5 times the real work. | A stuck session can run five times as long as the work needs. |
| `/loop` polls inside one session. No docs page describes a way to drive a chain of tasks. | A chain's tick is seven steps of prose that a Sonnet session follows every 15 minutes. | The rules took eight fix commits in their first 30 minutes, and two real starts stalled. |
| A new worktree starts from the remote's default branch unless a setting says otherwise. | The global settings say `head`, and the launch line sets `worktree.baseRef` back to `fresh`. | Nothing. The key stays. |

Anthropic's guide for this model adds two lines that apply here: "Keep caution from piling up" and "Review
prompts and harnesses designed for earlier models". The skill gains a rule after a miss. The plan removes more
words than it adds.

## Where the setup departs from published practice

Writers on spec-driven development warn about the size of the spec. Böckeler writes, "I'd rather review
code than all these markdown files". The Technology Radar names "lengthy spec files that are hard to review".
One paper says, "If your spec reads like code, you've gone too far". The sixteen specs written since 11-22 run
1,809 to 7,846 words. The cleanup spec in `dubplate` is 5,141 words, and its pull request bodies ran 688 to
5,931 words. The spec guide already asks for a length that fits the work, and that rule has not held.

Ship/Show/Ask exists to cut review fatigue. The Show tier was built on 11-23, after you named that fatigue, and
it has merged one test stub. No spec since then marks a task `Tier: show`. Four repos (`dubplate`, household-it, cc-desk, and
standards) have no Ask-only list, and a repo without a list can have no Show task.

Anthropic's post on evaluating agents says to "grade what the agent produced, not the path it took". One done item
in `dubplate` graded the path, and it cost a full rebuild. The account is under "A done item about the route cost a
rebuild".

Estimates run high. `task-report` gives the median task 0.4 of its planned minutes in workstation (12 tasks),
cairn-cms (41), and approval-queue (8).

## What went wrong during the week

Your messages of 11-20 through 11-28 hold about 31 moments where the process let you down. The largest group, eight
of them, comes first.

### You had to ask

"Why didn't you report this earlier?" "Still working?" "I shouldn't need to ask you to ask me what you're waiting
on when you are attempting to merge." Nothing in the process gathers what waits on you. Four sessions sit
`blocked` today. One of them, `dubplate-cleanup-overnight`, asked at 11:23 PM on 11-27 whether to push six
commits, and it never started its chain. Every ended session sat for 10 hours to 5 days before anyone read
it. The desk tool's brief read "Waiting: nothing" this morning, and its last recorded event is from 11-20.

### Sessions fought the goal checker

`structure-doctor` was refused 5 times over an item that its spec's file list made impossible. `fresh-tracks` was
refused 17 times and stopped when the hook limit paused the goal. `fresh-tracks-2` was refused 12 times and ended
only when the checker accepted the time clause. The cause was wording. One done item said the reviewers accept
with no open findings. Another was ruled out by the spec that carried it. No sentence let a session end with a
pull request that lists what is unmet. The checker said of the time clause, "that clause ends the work and does
not make the full condition hold."

### The review loop grew the work

`fresh-tracks` went through eight review rounds, and its script grew from 420 lines to 835. The skill gives a fix
verdict one second read. It also says a product commit after a review needs a new review. Under a goal that
demands zero findings, those two rules make a loop: each fix is a commit, each commit gets a review, and each
review finds something. Backlog #124 records it.

### A done item about the route cost a rebuild

`server-access` opened pull request 31 with one item unmet: the gate had not run between two merges inside the
branch. The session then rebuilt the branch, 99 commits, into a tree that matched the old one apart from re-cited
hashes. It closed 31 and opened pull request 32. The item described how the work was done, and the code was the
same either way.

### The paperwork outgrew the work

"Yes, that's too long for a small change." "I'm getting a lot of smaller PRs with very obvious approval." You
approved merges ahead of time on three occasions, which is the Show tier done by hand. Backlog #127 asks for small
config changes to land directly. The "Direct changes" bar is narrower than your standing preference for small
fixes.

### Chains stalled

A chain session in `dubplate` ran one tick and launched nothing, because the busy check counted your planning session.
The overnight chain never started. A child built on its unmerged parent needed your waiver to merge. You typed the
merge for 29 and 30 twice, because the first word merged only 29. The chain then paused at the usage ceiling. You
called the launch "a somewhat awkward setup."

### The busy check stopped free work

`claude-worktree-busy` exited 1 on `dubplate` this morning. The terminal host of a finished session still had the
checkout's path in its command line. The check also exited 1 on this repo, over a session that had been `blocked`
since 11-23. Backlog #120 records earlier false stops. A launch needs the check to pass, although a task
works in a separate worktree.

### Records fell behind

`claude-config-alignment/STATUS.md` is 472 lines, has no entry since 11-23, and never recorded the result of the
Show proof. The STATUS in `dubplate` still said this morning that task 4 was stopped, and task 4 merged today as pull
request 32. `~/.dotfiles/docs/STATUS.md` describes the retired process. A repo's STATUS has a 60-line limit, and
an initiative's has none.

### Leftovers pile up

`claude agents` lists 468 sessions, four of them `blocked`. The `dubplate` checkout holds seven extra worktrees and twelve local
branches. Its local `master` is six commits ahead of the remote and 100 behind, and the six are STATUS and
backlog notes.

## Refinements

Each label says where a mechanism comes from. Documented means a docs page describes it. Community means
published practice. Assembled means built from documented pieces. Invented means neither.

| Refinement | Label |
| --- | --- |
| Every goal ends with one exit sentence. The goal is met when each item holds or is listed unmet with its reason, and the pull request is ready or is a draft that says what remains. A session that reaches the time clause and writes that draft has met the goal. | Assembled, from the `/goal` page's advice on conditions |
| A review verdict is never a done item. After the second read, open findings go under `## For Geoff`. | Assembled |
| A done item names an end state and its check, never a route. | Community (Anthropic's post on evaluating agents) |
| The session that watches a task stops it with `claude stop` once it runs past its clause. A task session pushes after every commit, so a stop loses no work. | Assembled |
| A task's minutes are the repo's measured median for like tasks, and a higher figure gives its reason. | Assembled |
| A spec has a word limit that grows with its tasks, and its evidence moves to a research file. A pull request body folds its goal-item evidence. | Community for the direction; the figures are invented |
| "Direct changes" widens to one commit you asked for that passes the gate. In a path that runs unattended work, only wording lands directly. | Invented, from your rulings |
| Show becomes the tier wherever the files allow it, and four more repos get Ask-only lists. | Community (Ship/Show/Ask) |
| A child task starts after its parent merges. No task builds on an unmerged parent, and the base change, the Current check, and the refresh task go with that rule. | Community (trunk-based development) |
| A launch no longer needs the busy check, and the check ignores what a finished session leaves running. | Assembled |
| A report at the start of each sitting lists what waits on you: blocked sessions with their question, ready pull requests with what the merge waits on, and ended sessions nobody has read. | Assembled, from `claude agents --json` and `gh` |
| An initiative's STATUS takes the 60-line limit a repo's has. | Invented, matches the repo rule |
| The goal always travels in a quoted here-document. | Documented |

## Sources

- Claude Code docs, read on 2026-11-28: <https://code.claude.com/docs/en/goal> and
  <https://code.claude.com/docs/en/permission-modes>. The other docs findings come from a read of
  `code.claude.com/docs` by a research session the same day.
- Anthropic's prompting guide for this model, and its engineering post on evaluating agents.
- Böckeler on spec-driven development tools, on `martinfowler.com`. The Technology Radar entry on spec-driven
  development, on `thoughtworks.com`. The paper is `arXiv` 2602.00180. "Ship / Show / Ask" is at
  <https://www.martinfowler.com/articles/ship-show-ask.html>.
- Your messages and the task sessions' transcripts under `~/.claude/projects/`, `task-report`, `gh`, and
  `claude agents --json --all`. Findings the research could not confirm are left out.
