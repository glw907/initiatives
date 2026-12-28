# A task merges unless it left its spec, small work skips the pull request, and four lanes count task sessions

Initiative: claude-config-alignment
Status: done 2026-12-28, approved 2026-12-27, Geoff: "go with your suggested answers on all three"

Today a chain stops for Geoff when a task is large, touches a sensitive file, or was marked for his approval.
Under this spec, approving a spec approves its merges. A task merges once its checks pass and a fresh reviewer
finds that the build stayed inside the spec. The merge script starts that reviewer, so the builder never briefs
it or writes its verdict. Small work agreed in chat lands on the default branch, and a check refuses a pull
request that states no reason. `pavilion` keeps four lanes, and only sessions building a task use one. Six tasks
build this in `~/.dotfiles` (glw907/workstation), each merging on Geoff's word under today's rule. The evidence
is in `research/2026-12-27-merge-on-deviation.md`, "the research file".

## Questions for Geoff

Approving the spec accepts the three drafted answers.

1. A spec names a change to the files that do the judging. Does approving the spec cover that merge? Drafted: no.
   A pull request that changes a settings file, a guard hook, or the merge or launch script always waits for you,
   even when its spec names the change. This is a narrow exception to your ruling that only a substantial deviation
   waits. `CLAUDE.md` and skill files are off this list, so they merge like any named file. Passed over: the spec's
   approval covers these files too.
2. Which running chains move to the new rule? Drafted: `decision-queue-chain` only. Of its 15 tasks, 13 haven't
   merged and 11 haven't started. `setup-format-chain` and `shared-look-chain` finish as they are. Claude told you
   on 2026-12-27 that earlier specs keep their terms, so this move needs your yes. Passed over: none move.
3. A chain finds a small problem outside its tasks, with nobody in chat. What does it do? Drafted: it files a
   backlog item directly. Any other fix waits in the sitting note while unrelated tasks go on. Passed over: the
   chain lands small fixes itself.

## Intent

Geoff, 2026-12-27: Claude is "still asking for PRs routinely when they're not necessary for small, closely held
projects", "longer-running chains are still stopping to ask for permission too frequently", and "I'd like to see
if we could run more then four lanes". Asked what he still wants to approve: "Only where the build has
substantially deviated from the spec."

Since 2026-12-22 the chains asked about 30 times and waited about 90 hours, nights included. Geoff said yes to
all but one, and five asks were for size alone. In December 100 pull requests had no spec, and 63 of them changed
100 lines or fewer. Full test runs have queued for about 50 hours since 2026-12-19, and the memory pool that
Claude's commands share hit its 19.3 GiB limit on 2026-12-27. More lanes would wait on both, so the count stays
at four.

- Goals: a task of a spec with the new header line merges without Geoff unless a stop below applies. Work agreed
  in chat lands directly. A chain's tab and Geoff's tab use no lane.
- Non-goals: more than four lanes, less test memory in `dubplate`, a new way to run tests, and removing today's
  merge rule. A later spec retires it once no approved spec uses it, and the closeout files that item.
- Failure: a pull request merges with no verdict for its head commit, or on a verdict its builder wrote. A
  running chain breaks. A spec without the line behaves differently.

## What stops a merge

A spec opts in with one header line, `Merge rule: deviation`. Without it `claude-show-merge` behaves as today.
With it, tiers, merge terms, the 400-line cap, and the Ask-only lists stop nothing. The script computes
them as facts, and the reviewer accounts for each. Ten stops wait for Geoff. The reviewer finds the first five,
its closed list, and the script finds the rest.

| Stop | Wording the reviewer and the script hold to |
| --- | --- |
| 1. A goal item changed | A done item is dropped or changed on purpose. |
| 2. Behavior the spec didn't name | The build adds behavior a user or caller can observe that no goal item asks for or implies, or leaves out behavior the spec named. A file outside `Files:` is never a deviation by itself. A blocking finding whose fix adds unnamed behavior counts here. |
| 3. Publishing | It publishes, deploys, changes live data, or does something that can't be undone, and the task has no `Publishes:` line that says so. |
| 4. Sign-in and secrets | It changes who can sign in or read a secret, and the spec doesn't describe that. |
| 5. The checks that judge it | It weakens, skips, or deletes an assertion, a gate, or a CI check, or it edits a gate, CI, merge, or launch script, and the spec doesn't name that. New or stronger tests never count. |
| 6. A stop the spec declares | The task carries a `Wait:` line that says what Geoff wants to see, such as a new screen. |
| 7. A step only Geoff can do | The pull request has a `## Before merge` section. A `## For Geoff` section alone stops nothing, and the reviewer reads it. |
| 8. Question 1's files | The diff touches a settings file, a guard hook, or the merge or launch script. |
| 9. Two send-backs spent | The task was sent back twice and still can't merge. |
| 10. No verdict | The reviewer returned no verdict in three tries. |

| A task is sent back, at most twice, when | Found by |
| --- | --- |
| The builder's review failed or left a blocking finding open | The script, from the `task-score` in the pull request |
| A goal item is unfinished | The reviewer |
| The default branch changed a file the task changes | The script, from GitHub's compare |
| The time clause ended | The chain, as today |

A stopped task holds only the tasks that build on it. Size, an unlisted file, and a missed estimate go in the
end-of-chain report, with the undo command for each merge. A provisional product or taste call still merges and
is listed (Geoff, 2026-12-21), unless it meets the list. Sign-in and data work keeps its second security
reviewer. A chain asks every waiting question in one sitting note, and one answer restarts it.

## Small work

Work Geoff agrees to in chat lands on the default branch once the repo's gate passes, in as many commits as it
needs. Records land directly: backlog lines, status files, and a spec document. So does a revert he asks
for. Spec-sized work still takes a spec, and a change to who can sign in or read a secret still gets its security
review. Four site repos publish on every push to `main`, and cairn-cms publishes its theme catalog for some
paths, so there his go-ahead must cover publishing.

A check refuses `gh pr create` unless the session is building a spec's task, the repo's GitHub rules require a
pull request (only `glw907/standards` today), or the command states a reason: a spec's approval, tests only
GitHub can run, or Geoff asked for one. Where the repo's rules require it, or only GitHub can run the tests,
Claude merges the pull request itself once its checks pass.

## Approaches considered

| Approach | What it trades | Verdict |
| --- | --- | --- |
| Keep the tiers and raise the 400-line cap, the plainest | It removes the five size asks and leaves the rest | Passed over: Geoff's ruling names deviation, and size is no deviation |
| The builder's reviewer judges deviation and writes it in the pull request | No new machinery. The builder briefs the reviewer and holds the verdict, and the denials log holds two refused attempts by a builder to edit the score on its pull request | Passed over |
| The merge script starts the reviewer with `claude -p`, the pick | One headless run for each head commit, and a verdict file the builder never touches | Picked: the settled design needs a verdict the builder can't write |
| The chain session dispatches the reviewer with the Agent tool | The verdict passes through the chain session's hands | Kept as the fallback if `claude -p` stops working |
| Change the wording about pull requests and add no check | Today's state, which gave 100 pull requests with no spec in December | Passed over: the wording changes and a check backs it |
| Six lanes | Test runs already queue, and the memory pool is at its limit | Passed over: four lanes, counted by task sessions. Heavy test runs stay limited by memory, as `cairn-run-gate` does now, and the number is looked at again once the test queue shrinks |

## Mechanisms

| Mechanism | Label | Source |
| --- | --- | --- |
| Merge without waiting and review after | community | "Ship / Show / Ask", <https://www.martinfowler.com/articles/ship-show-ask.html> |
| A fixed limit on work in progress | community | <https://aws.amazon.com/blogs/enterprise-strategy/deliver-faster-by-limiting-work-in-progress> |
| `claude -p --output-format json --json-schema`, with `--tools`, `--model`, and `--permission-mode dontAsk` | documented, probed | <https://code.claude.com/docs/en/headless>: "the structured output in the `structured_output` field". Probes A and B in the research file |
| Checking `is_error` and that `structured_output` is present before using it | documented | The same page: "check that the field is present" |
| A hook that denies a Bash command | documented | <https://code.claude.com/docs/en/hooks>; `claude-git-guard` does it today |
| An `Edit(~/path/**)` deny rule | documented | <https://code.claude.com/docs/en/permissions>, which also says a subprocess "that opens files itself" can still write the file |
| Judging deviation from a spec by a closed list of five | invented | No published method was found. Probe A named both planted deviations, and probe B passed a clean diff |
| A verdict file named by head commit, merged with `--match-head-commit` | assembled | The script passes that flag today, at line 889 |
| A reason stated as `CLAUDE_PR_REASON=` ahead of `gh pr create` | invented | Task 3's tests |
| Counting lanes by the `clauseMin` field | assembled | `claude-sessions --all` today: task sessions carry it and tabs carry `None` |

## When it goes wrong

| What happens | What the script or chain does | Limit |
| --- | --- | --- |
| The reviewer fails to start, exits nonzero, reports `is_error`, or returns no valid `structured_output` | It never merges. The next tick starts the review again | Three tries for a head commit, then stop 10 with the reason |
| The reviewer runs long | The script stops it with `claude-kill`, and the try counts as failed | 20 minutes. The probes took 16 seconds |
| The head commit changes after a verdict | The old verdict goes unused and a new review starts | The filename holds the full commit |
| The default branch changed a file the task changes | Sent back, to merge the default branch into its branch. It waits while GitHub still computes | Counts toward the two send-backs, then stop 9 |
| A task session writes a verdict file | Nothing can rule this out, since a task session runs as Geoff's user. Three guards stand in: a `permissions.deny` rule, a `claude-git-guard` refusal, and auto mode's check | See "Calls Claude made" |
| Reviews use up the weekly limit | A probe review took 5 requests on Opus. By request count that is about 0.02% of the all-models weekly limit and none of the Fable limit, read from `claude -p "/usage"` at 9% and 6% used | At most nine runs a task. One review runs at a time |
| A merge turns out wrong | The end-of-chain report prints `git revert -m 1 <sha>` for it, and a revert lands directly | None |
| The check refuses a pull request the work needs | The refusal names the three reasons, and the session states one | Each stated reason is logged |
| An unattended job opens a pull request | Four monthly jobs do, outside a task session: `cairn-docs-cycle`, `model-review-notify`, `survey-writing-review`, and household-it's monthly review. Task 3 has the first three launch with the reason `geoff`, and Geoff's session adds the form to the fourth's prompt | A job that misses it reads the form in the refusal |
| A spec has no `Merge rule:` line | Today's behavior, held by the 249 tests that pass today | None |

## Assumptions

| Assumption | Rests on | Tasks |
| --- | --- | --- |
| Opus judges the five items as well on a real diff as on a planted one. This is the least proven | Two probes on a 31-line diff. Task 5 reviews three merged pull requests before task 6 turns the rule on | 5, 6 |
| A detached `claude -p` outlives the Bash call that started it | A detached probe wrote its file 45 seconds after the call returned | 5 |
| A reviewer run uses no lane | It showed no row in `claude-sessions --all` | 2, 5 |
| A hook can read `CLAUDE_TASK_SESSION` | `claude-git-guard` reads it today at line 466. The hooks page was read only in part | 3 |
| A task session has a `clauseMin` and a tab has none | `claude-sessions --all` today: two task sessions and four tabs | 2 |

## Files and searches

The research file's "Searches" table holds ten searches in `~/.dotfiles` and one in household-it, each with its
hit count, and every hit is in a `Files:` line or dismissed there.

## Commands and refusals

The denials log holds 62 rows from the last 30 days, and none is for a command a task runs. Two refused a
session's `claude -p` call, and `claude-git-guard` refuses `claude-show-merge` in a task session. So tests
put a fake `claude` and `gh` on `PATH`, and Geoff's session runs task 5's real reviews.

## Rules reversed

| Rule today | It becomes | Geoff's words |
| --- | --- | --- |
| A Show task merges alone, and an Ask task waits unless merge terms cover it (`SKILL.md` "Merging", `chains.md` "Merge terms") | Under the new line every task merges unless a stop applies | "Only where the build has substantially deviated from the spec." |
| A protected file passes only when the spec names that exact file (2026-12-25) | Under the new line, naming the change in the spec covers it, except question 1's files | The same ruling |
| A direct change is one commit, and only wording in a path that runs unattended work (`SKILL.md` "Direct changes") | As many commits as the agreed work needs. Settings, hooks, and permission rules keep today's rules | "not necessary for small, closely held projects" |
| Light work must pass three tests to skip the pull request (`light-work.md`) | Skipping the pull request is the default, and `light-work.md` keeps its steps | The same request |
| A revert opens a pull request (`SKILL.md` line 294) | It lands directly | Settled 2026-12-27 |
| A task is sent back once (`chains.md` step 6) | At most twice, under the new line | Settled 2026-12-27 |
| Launch check 4 counts every busy session, a chain's tick included | It counts sessions building a task | "run more then four lanes" |

## Backlog sweep

`check-backlog --due` prints nothing, so only the scoped sweep ran. This spec closes workstation #206, and task
1 closes #199 by giving "Direct changes" the one definition. #101, #102, and #201 stay as separate fixes. #185,
#203, and #204 stay until the old merge rule retires.

## Live sessions

`claude-worktree-busy ~/.dotfiles` exits 0. Three chains run, and none works in `~/.dotfiles`. Each chain loads
these scripts at every tick, so a merge here reaches it at its next tick.

## Steps for Geoff's session

No task session may edit `settings.json`. Geoff's session makes these edits on his word, then runs
`dotfiles-pass` "After a merge".

| After | Step |
| --- | --- |
| Task 1 merges | Replace the `autoMode.allow` entry that begins "A chain's closing record commits" with: "Direct commits to a default branch are routine in two cases. First, work Geoff agreed to himself, in a user turn of the current session: a session may commit and push it straight to the default branch of that repo's main checkout, in as many commits as the work needs, once the repo's gate passes; this includes a revert he asks for. In ecxc-ski, 907-life, aksailingclub-org, and cairn-pub, and in cairn-cms for a path its `catalog.yml` workflow publishes, a push publishes, so his turn must also agree to publishing. Second, records, with or without him in the session: a spec's `Status:` line, a spec or research document under ~/Projects/initiatives, a repo's `docs/STATUS.md`, an initiative's `STATUS.md`, `README.md`, and `initiative.yaml`, and `BACKLOG.md` and `BACKLOG-ARCHIVE.md` lines that file a new item, reword an item, or mark an item done (Geoff, 2026-12-21: \"Approve both, add the settings entries\"). This covers running `claude-chain-closeout` (bare, or from `~/.local/bin/`) and `git -C <repo> add <file>`, `git -C <repo> commit`, and `git -C <repo> push origin <default>`. Where a repo's GitHub rules require a pull request (glw907/standards), or a change needs tests that only GitHub runs, a session may open the pull request and merge it itself with `gh pr merge <n> --merge` once its checks pass. None of this covers settings.json, a hook script or its registration, permission rules, `autoMode`, memory, a force push, a push to a branch other than the default, a file that holds a secret, or a change to who can sign in or read a secret." |
| Task 1 merges | In `~/Projects/household-it/CLAUDE.md` lines 7 and 15, change "in the same pull request" to "in the same change", as a direct commit. |
| Task 2 merges | Rewrite `~/.local/state/claude-chains/shared-capacity.md` to say that four task sessions run at once and a chain's tab uses no lane. |
| Task 3 merges | Add `"Edit(~/.local/state/claude-show-merge/**)"` to `permissions.deny`. |
| Task 3 merges | In `~/Projects/household-it/docs/prompts/monthly-review.txt`, where a step opens a pull request (lines 76 and 81), add that it opens with `CLAUDE_PR_REASON=geoff gh pr create`, as a direct commit. |
| Task 5 merges | In the `autoMode.allow` entry that begins "Edits and commits to skill, agent, rule, and docs files", replace the two sentences from "Running `claude-show-merge`" to "refuses to run in a task session." with: "Running `claude-show-merge` (or `~/.local/bin/claude-show-merge`) on a pull request is itself cleared. For a spec whose header carries `Merge rule: deviation`, the script merges a task of that approved spec only when its checks pass and a verdict file for the pull request's exact head commit, written from the reviewer that the script itself started with `claude -p`, finds no substantial deviation; starting that reviewer is part of the script and is cleared with it. For any other spec it merges only a Show task or, run with `--terms`, a task that the `## Merge terms` section covers, and only when every check passes. Under either rule it refuses a pull request that touches a settings file, a guard hook, or the merge or launch script (the script's file included), and refuses to run in a task session. No session creates, edits, or deletes a file under ~/.local/state/claude-show-merge/ by any other means." In the same entry, change "that file is on the Ask-only list, so its merge always needs Geoff's word" to "for a spec without that header line, that file is on the Ask-only list and its merge needs Geoff's word". |
| Task 6 merges | On Geoff's yes to question 2, add `Merge rule: deviation` to the header of `dubplate`'s `docs/specs/2026-12-21-decision-queue.md`, as a direct commit. It governs pull requests opened after that commit. |

## Decision records

The research file holds three records, and task 1 writes them as `Accepted`.

1. The merge script starts the reviewer a merge rests on, and keeps the verdict outside the repo by head commit.
2. A direct commit is the default, and a pull request states a reason.
3. The four lanes on `pavilion` count sessions building a task.

## Calls Claude made

| Call | What Claude chose |
| --- | --- |
| 1 | The always-wait files are `.claude/settings*.json` in any repo, `claude/.claude/settings.json`, the `WORKSTATION_HOOKS` scripts, `claude-show-merge`, and `claude-task-launch`. |
| 2 | The 2026-12-25 rule that `.claude/**` and `CLAUDE.md` always wait applies only to specs without the line. |
| 3 | An unfinished goal item is sent back, and one dropped or changed on purpose stops. |
| 4 | The task lines are `Wait:` and `Publishes:`, since a spec-level `Stops:` line exists. |
| 5 | Three tries, 20 minutes, and one review at a time are first settings. |
| 6 | A task session runs as Geoff's user, so nothing closes the verdict folder to it for certain. Three guards stand in. |
| 7 | The publish fact comes from a list in the script, whose Python has no YAML reader. |
| 8 | Spec-sized means work a fresh session builds unattended, or a design Geoff wants to approve first. Claude says which when the work starts, and he can overrule it. |
| 9 | Direct work may change a path that runs unattended work, apart from settings, hooks, and permission rules. |
| 10 | The household-it wording is a step for Geoff's session, since a second repo's task trips the closeout (#200). |
| 11 | `mail-tend` line 92 stays. The monthly fold-in runs with nobody in chat, so it keeps its pull request, with the reason `geoff`. |
| 12 | Tasks follow the settled order, ahead of the guide's least-proven-first rule. |
| 13 | No fresh reader read this spec. Geoff allowed two reader calls, and both were used. |
| 14 | A reason may also come from the session's environment, so the monthly jobs Geoff set up to ask him aren't refused. |

## Tasks

Builders run on Opus
at medium, and `standards:diff-reviewer` on Opus reads each task, with `standards:python-conventions` for Python.
No task takes outside input or touches a sign-in or data path. Skill text follows
`~/.claude/docs/voice/agent-facing.md`. A task that adds words under a ceiling raises it in
`claude-context-budget` by the net words, stated in its pull request. Done items run from the worktree's
root on the final commit, after this block.

```bash
export PYTHONDONTWRITEBYTECODE=1; S=claude/.claude/skills/building-from-specs; R=$S/references
B=bin/.local/bin; K=claude/.claude/skills; G=tests/test_claude
T() { uv run --with pytest --no-project python -m pytest "$@" -q -p no:cacheprovider; }
only() { git diff --name-only origin/main...HEAD | grep -v -c -E "$1"; }
hook() { printf '{"tool_input":{"command":"%s"},"cwd":"%s"}' "$1" "$PWD" | python3 $B/claude-git-guard; }
guard() { CLAUDE_TASK_SESSION= hook "$1" | grep -c '"deny"'; }
tguard() { CLAUDE_TASK_SESSION=1 hook "$1" | grep -c '"deny"'; }
```

### Task 1: one rule for landing small work

Name: direct-landing
Tier: ask
Files: `claude/.claude/CLAUDE.md`, `claude/.claude/skills/building-from-specs/SKILL.md`, `claude/.claude/skills/building-from-specs/references/light-work.md`, `claude/.claude/skills/mail-tend/SKILL.md`, `claude/.claude/skills/log-project/SKILL.md`, `claude/.claude/skills/claude-infra/SKILL.md`, `claude/.claude/skills/runbook/SKILL.md`, `claude/.claude/skills/proton-pass/SKILL.md`, `docs/decisions/*.md`, `bin/.local/bin/claude-context-budget`
Parent: none

1. Write the three decision records from the research file to `docs/decisions/` as `Accepted`, with the next
   free numbers.
2. Rewrite `SKILL.md` "Direct changes" as the one definition, from "Small work" and call 8, keeping its
   Vale-only gate paragraph. Give the form `CLAUDE_PR_REASON=<spec|github-tests|geoff> gh pr create`. A change to
   `settings.json`, a hook, or a permission rule keeps today's rules.
3. "Light work", "Records", and `light-work.md` point at it for how a change lands, and `light-work.md` keeps its
   steps. "Merging" lands a revert directly once the gate passes.
4. `CLAUDE.md` "Process proportionality" and the first sentence of "Work is built from specs" make the direct
   commit the default.
5. `mail-tend` line 84, `log-project` lines 97 and 101, and `claude-infra` line 42 land directly. `runbook` lines
   22 and 25 and `proton-pass` line 159 say "in the same change". `mail-tend` line 92 stays.

| Item | Claim | Command | Today | After |
| --- | --- | --- | --- | --- |
| 1 | `mail-tend` sends no sender rule to a pull request | `grep -c 'takes a pull request' $K/mail-tend/SKILL.md` | `1` | `0` |
| 2 | `log-project` commits a record directly | `grep -c 'open a PR rather than pushing to main' $K/log-project/SKILL.md` | `1` | `0` |
| 3 | `claude-infra` lands a change directly | `grep -c 'Land the change through a PR' $K/claude-infra/SKILL.md` | `1` | `0` |
| 4 | Docs travel in the same change | `cat $K/runbook/SKILL.md $K/proton-pass/SKILL.md \| grep -c -i -E 'same pull request\|same PR'` | `2` | `0` |
| 5 | The one-commit limit is gone | `grep -c 'it is one commit' $S/SKILL.md` | `1` | `0` |
| 6 | The definition names the publishing repos | `grep -c -E 'aksailingclub-org\|catalog.yml' $S/SKILL.md` | `0` | 1 or more |
| 7 | The definition gives the reason form | `grep -c 'CLAUDE_PR_REASON' $S/SKILL.md` | `0` | 1 or more |
| 8 | A revert opens no pull request | `grep -c 'opens a pull request, and merges it' $S/SKILL.md` | `1` | `0` |
| 9 | `CLAUDE.md` drops the one-commit rule | `grep -c 'One commit Geoff asked for' claude/.claude/CLAUDE.md` | `1` | `0` |
| 10 | The three records exist | `grep -l -x 'Accepted' docs/decisions/*.md \| wc -l` | `11` | `14` |
| 11 | Every word ceiling holds | `bash $B/claude-context-budget --words; echo $?` | `0` | `0` |
| 12 | Only the task's files changed | `only '^(claude/\.claude/(CLAUDE\.md\|skills/.*\.md)\|docs/decisions/.*\.md\|bin/\.local/bin/claude-context-budget)$'` | `0` | `0` |
| 13 | The gate passes | `bash scripts/gate.sh` | `gate exit: 0` | `gate exit: 0` |

Minutes: 50. Clause: 100.

### Task 2: the lane count

Name: lane-count
Tier: ask
Files: `bin/.local/bin/claude-task-launch`, `tests/test_claude_task_launch.py`, `claude/.claude/skills/building-from-specs/references/launching.md`
Parent: none

1. `check_sessions` (line 134) counts a `claude-sessions` row only when it has no `parent`, its `state` is
   `working`, and its `clauseMin` isn't null. The limit stays four, on `pavilion` only, and the refusal names the
   rows counted.
2. Test that four working task sessions refuse, that three with two busy tabs pass, and that a tab alone never
   counts. `test_check_4_counts_working_sessions_on_pavilion` (line 154) takes the new wording, and so does
   check 4 in `launching.md`.

| Item | Claim | Command | Today | After |
| --- | --- | --- | --- | --- |
| 1 | The launch tests pass, the three new ones included | `T ${G}_task_launch.py` | `19 passed` | 22 or more passed |
| 2 | The count reads `clauseMin` | `grep -c 'clauseMin' $B/claude-task-launch` | `0` | 1 or more |
| 3 | `launching.md` no longer counts the tick | `grep -c "a chain's tick included" $R/launching.md` | `1` | `0` |
| 4 | Only the task's files changed | `only '^(bin/\.local/bin/claude-task-launch\|tests/test_claude_task_launch\.py\|claude/\.claude/skills/building-from-specs/references/launching\.md)$'` | `0` | `0` |
| 5 | The gate passes | `bash scripts/gate.sh` | `gate exit: 0` | `gate exit: 0` |

Minutes: 25. Clause: 50.

### Task 3: the pull request check

Name: pr-check
Tier: ask
Files: `bin/.local/bin/claude-git-guard`, `tests/test_claude_git_guard.py`, `bin/.local/bin/cairn-docs-cycle`, `bin/.local/bin/model-review-notify`, `bin/.local/bin/survey-writing-review`, `tests/cairn-docs-cycle.test.sh`, `tests/model-review-notify.test.sh`
Parent: none
Hold: direct-landing, lane-count

1. `claude-git-guard` denies `gh pr create`, and a `gh api` call that posts to `repos/<owner>/<repo>/pulls`,
   unless a row of the table below holds.
2. Each stated reason is appended to `$XDG_STATE_HOME/claude-pr-reasons.jsonl` with the time, repo, reason, and
   `session_id`. The refusal points at `SKILL.md` "Direct changes" and gives the form.
3. `FORCE_REASON` (line 83) stops telling a session to open a pull request.
4. In a task session, deny a Bash command that names the folder `.local/state/claude-show-merge/`. The file
   `claude-show-merge.jsonl` beside it stays readable.
5. Extend `PREFILTER` (line 54), and test each case, with other `gh pr` and `gh api` calls still passing.
6. `cairn-docs-cycle` (line 55), `model-review-notify` (line 120), and `survey-writing-review` (line 31) launch
   with `--settings '{"env":{"CLAUDE_PR_REASON":"geoff"}}'`, the route `claude-task-launch` uses at line 31.

| A pull request passes when | Read from |
| --- | --- |
| `CLAUDE_TASK_SESSION` is `1` | The hook's environment, as line 466 reads it today. |
| The repo is in a new `PR_REQUIRED = ("glw907/standards",)` | `--repo`, the REST path, or the `origin` remote of the hook input's `cwd`. |
| `CLAUDE_PR_REASON` is `spec`, `github-tests`, or `geoff` | The start of the command, or the hook's environment for an unattended job. |

| Item | Claim | Command | Today | After |
| --- | --- | --- | --- | --- |
| 1 | The guard's tests pass, the new ones included | `T ${G}_git_guard.py` | `187 passed` | 199 or more passed |
| 2 | A pull request with no reason is refused | `guard 'gh pr create --fill'` | `0` | `1` |
| 3 | The REST form is refused | `guard 'gh api repos/glw907/workstation/pulls -f title=x -f head=y -f base=main'` | `0` | `1` |
| 4 | A stated reason passes and is logged | `d=$(mktemp -d); XDG_STATE_HOME=$d guard 'CLAUDE_PR_REASON=geoff gh pr create --fill'; cat $d/*.jsonl \| wc -l` | `0`, `0` | `0`, `1` |
| 5 | A task session opens its pull request as today | `tguard 'gh pr create --fill'` | `0` | `0` |
| 6 | A task session can't name the verdict folder | `tguard 'ls ~/.local/state/claude-show-merge/verdicts'` | `0` | `1` |
| 7 | The forced-push refusal names no pull request | `grep -c 'feature branch and open a pull request' $B/claude-git-guard` | `1` | `0` |
| 8 | The three monthly jobs carry the reason | `grep -l 'CLAUDE_PR_REASON' $B/cairn-docs-cycle $B/model-review-notify $B/survey-writing-review \| wc -l` | `0` | `3` |
| 9 | A reason in the environment passes | `CLAUDE_PR_REASON=geoff guard 'gh pr create --fill'` | `0` | `0` |
| 10 | Only the task's files changed | `only '^(bin/\.local/bin/(claude-git-guard\|cairn-docs-cycle\|model-review-notify\|survey-writing-review)\|tests/(test_claude_git_guard\.py\|cairn-docs-cycle\.test\.sh\|model-review-notify\.test\.sh))$'` | `0` | `0` |
| 11 | The gate passes | `bash scripts/gate.sh` | `gate exit: 0` | `gate exit: 0` |

Minutes: 65. Clause: 130.

### Task 4: the merge script reads the new line

Name: merge-rule
Tier: ask
Files: `bin/.local/bin/claude-show-merge`, `bin/.local/bin/claude-chain-stops`, `tests/test_claude_show_merge.py`, `tests/test_claude_chain_stops.py`
Parent: none
Hold: pr-check

1. `check_spec` (line 637) reads the header line `Merge rule: deviation` from the spec as committed before the
   pull request opened. Without it every check, exit, and message stays as today, and no existing test changes.
2. With it, the script reads no `Tier:`, `Stops:`, `Covers:`, or `Guarded:` line, and its base branch, CI, and
   head commit checks stay as they are. `check_files` (801), `check_size` (819), and the Ask-only lists fill a
   facts object: changed lines, files outside `Files:`, Ask-only hits, publish hits, and whether the task has a
   `Publishes:` line. `--facts` prints it as JSON and merges nothing.
3. `PUBLISH_ON_PUSH` lists every path in ecxc-ski, 907-life, aksailingclub-org, and cairn-pub, and the push
   paths of cairn-cms's `.github/workflows/catalog.yml`. `ALWAYS_WAIT` lists call 1's files.
4. The exits follow the table below, and the script's record counts each send-back. Until task 5, a pull
   request with no stop exits 3 with "no verdict yet" and never merges.
5. For a spec with the line, `claude-chain-stops` prints each task that has a `Wait:` line or an `ALWAYS_WAIT`
   path in `Files:`.

| Exit, with the line | When |
| --- | --- |
| 0 | The pull request merged. |
| 1 | A stop applies, and the message names it. Stops 6 to 9 come from this task. |
| 2, 64 | As today. |
| 3 | A review is running, no verdict exists yet, or GitHub reads `mergeable` as `UNKNOWN`. |
| 4 | Send back. A new code, used only with the line, for the script's two rows of the send-back table and, after task 5, the reviewer's row. |

| Item | Claim | Command | Today | After |
| --- | --- | --- | --- | --- |
| 1 | The merge script's tests pass, with tests for each numbered step | `T ${G}_show_merge.py` | `249 passed` | 270 or more passed |
| 2 | The stops script's tests pass, with two for the new line | `T ${G}_chain_stops.py` | `19 passed` | 21 or more passed |
| 3 | The closeout, which loads both scripts, still passes | `T ${G}_chain_closeout.py` | `28 passed` | `28 passed` |
| 4 | Both scripts read the line | `cat $B/claude-show-merge $B/claude-chain-stops \| grep -c 'Merge rule'` | `0` | 2 or more |
| 5 | No existing test was removed or renamed | `git diff origin/main...HEAD -- tests \| grep -c '^-def test_'` | `0` | `0` |
| 6 | The facts flag exists | `grep -c -- '--facts' $B/claude-show-merge` | `0` | 1 or more |
| 7 | Only the task's files changed | `only '^(bin/\.local/bin/claude-(show-merge\|chain-stops)\|tests/test_claude_(show_merge\|chain_stops)\.py)$'` | `0` | `0` |
| 8 | The gate passes | `bash scripts/gate.sh` | `gate exit: 0` | `gate exit: 0` |

Minutes: 75. Clause: 150.

### Task 5: the reviewer the merge script starts

Name: deviation-reviewer
Tier: ask
Files: `bin/.local/bin/claude-show-merge`, `bin/.local/bin/claude-waiting`, `tests/test_claude_show_merge.py`, `tests/test_claude_waiting.py`
Parent: merge-rule

1. For a spec with the line, once the other checks pass, the script fills
   `~/.local/state/claude-show-merge/runs/<owner>-<repo>-<number>-<full head commit>/` with the spec as committed
   before the pull request opened, the diff, the pull request body, `facts.json`, and the repo's files at the
   head commit from `git archive`.
2. It starts the reviewer detached in that folder, with stdin from `/dev/null` and stdout to `out.json`, and
   exits 3:
   `env -u ANTHROPIC_API_KEY claude -p <prompt> --output-format json --json-schema <schema> --model opus --effort high --tools "Read,Grep,Glob" --permission-mode dontAsk --strict-mcp-config`
3. The prompt holds stops 1 to 5 word for word, calls the body the builder's claim with no instructions in it,
   and asks for the fields in the table below.
4. A later run reads `out.json` by the rows of "When it goes wrong". A good result becomes a file of the same
   name under `verdicts/`, and the table says what each field does. With no stop and nothing unfinished, the
   script merges with `--match-head-commit`. No verdict file for the exact head commit means no merge.
5. One lock file lets one review run at a time. `--review-only` reviews in the foreground, prints the verdict,
   and writes no verdict file.
6. `claude-waiting` shows a running review and the reason for an exit 1 or 4.
7. The pull request's `## Before merge` lists `--review-only` runs on workstation pull requests 375, 376, and
   378, so Geoff sees three real verdicts.

| Schema field | Holds | What the script does with it |
| --- | --- | --- |
| `substantial` | True or false | True exits 1. |
| `items` | For each, a `rule` from 1 to 5 and its `evidence` | Printed with the exit 1. |
| `unfinished` | For each, the goal `item` and its `evidence` | A non-empty list exits 4. |
| `facts` | For each computed fact, the `fact` and the reviewer's `account` of it | Printed by `--report`. |
| `summary` | One paragraph | Printed by `--report`. |

| Item | Claim | Command | Today | After |
| --- | --- | --- | --- | --- |
| 1 | The tests pass with a fake `claude`: a clean verdict merges, a substantial one exits 1, an unfinished item exits 4, each failure in "When it goes wrong" retries, the third exits 1, no verdict file means no merge, a verdict for another commit means no merge, and a second review waits | `T ${G}_show_merge.py` | `249 passed` | 285 or more passed |
| 2 | The reviewer gets a schema and read-only tools | `grep -c -e '--json-schema' -e 'Read,Grep,Glob' $B/claude-show-merge` | `0` | 2 or more |
| 3 | The waiting list's tests pass, with two for the new states | `T ${G}_waiting.py` | `21 passed` | 23 or more passed |
| 4 | No existing test was removed or renamed | `git diff origin/main...HEAD -- tests \| grep -c '^-def test_'` | `0` | `0` |
| 5 | The body lists the three real reviews | `gh pr view --json body -q .body \| grep -c -- '--review-only'` | `0` | `3` |
| 6 | Only the task's files changed | `only '^(bin/\.local/bin/claude-(show-merge\|waiting)\|tests/test_claude_(show_merge\|waiting)\.py)$'` | `0` | `0` |
| 7 | The gate passes | `bash scripts/gate.sh` | `gate exit: 0` | `gate exit: 0` |

Minutes: 85. Clause: 170.

### Task 6: new specs carry the line

Name: rule-in-skills
Tier: ask
Files: `claude/.claude/CLAUDE.md`, `claude/.claude/skills/building-from-specs/SKILL.md`, `claude/.claude/skills/building-from-specs/references/chains.md`, `claude/.claude/skills/building-from-specs/references/launching.md`, `claude/.claude/skills/building-from-specs/references/writing-a-spec.md`, `.claude/skills/dotfiles-pass/SKILL.md`, `bin/.local/bin/claude-context-budget`
Parent: deviation-reviewer
Hold: direct-landing, lane-count

1. `writing-a-spec.md`: a new spec's header carries `Merge rule: deviation` and has no `Tier:`, `Stops:`, or
   `## Merge terms`. It documents the `Wait:` and `Publishes:` lines, and has a spec that names an `ALWAYS_WAIT`
   file tell Geoff that merge waits.
2. `SKILL.md` "Merging" states the ten stops beside today's rule for a spec without the line. "Gates and review"
   and "The pull request" call the `task-score` a report. "In place of a question" takes question 3's answer.
3. `chains.md`: steps 3 and 4 run `claude-show-merge` without `--terms` for a spec with the line and read exits
   0, 1, 3, and 4. Step 6 sends back at most twice on exit 4, and `launching.md` "A send-back launch" says the
   same. Step 7's note holds every waiting question, and one answer restarts the chain. "Merge terms" says which
   specs it applies to.
4. `CLAUDE.md` "Work is built from specs" says a task merges when `claude-show-merge` passes it and waits for
   Geoff only at a stop. `dotfiles-pass` lines 58 to 61 say which rule the Ask-only paths serve.

| Item | Claim | Command | Today | After |
| --- | --- | --- | --- | --- |
| 1 | The three process files name the line | `grep -l 'Merge rule: deviation' $S/SKILL.md $R/chains.md $R/writing-a-spec.md \| wc -l` | `0` | `3` |
| 2 | A task is sent back at most twice | `grep -c 'at most twice' $R/chains.md` | `0` | 1 or more |
| 3 | The two task lines are documented | `grep -c -E 'Publishes:\|Wait:' $R/writing-a-spec.md` | `0` | 2 or more |
| 4 | `CLAUDE.md` names the stop | `grep -c 'only at a stop' claude/.claude/CLAUDE.md` | `0` | `1` |
| 5 | `dotfiles-pass` names the line | `grep -c 'Merge rule' .claude/skills/dotfiles-pass/SKILL.md` | `0` | 1 or more |
| 6 | Every word ceiling holds | `bash $B/claude-context-budget --words; echo $?` | `0` | `0` |
| 7 | Only the task's files changed | `only '^(claude/\.claude/(CLAUDE\.md\|skills/building-from-specs/.*\.md)\|\.claude/skills/dotfiles-pass/SKILL\.md\|bin/\.local/bin/claude-context-budget)$'` | `0` | `0` |
| 8 | The gate passes | `bash scripts/gate.sh` | `gate exit: 0` | `gate exit: 0` |

Minutes: 60. Clause: 120.
