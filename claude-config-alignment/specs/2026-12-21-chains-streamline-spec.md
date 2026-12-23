# Chains stop only for Geoff's calls, end on their own, and the process files get shorter

Initiative: claude-config-alignment
Status: done 2026-12-22, approved 2026-12-21, Geoff: "Approve both, add the settings entries"
Next: claude-config-alignment/specs/2026-12-21-light-lane-review-spec.md

This is the second of three specs from the 2026-12-21 process review
(`research/2026-12-21-process-review/README.md`). Its evidence is in
`research/2026-12-21-process-review/chains-streamline.md`, cited here as "the research file".

Start condition: this chain starts only after every task of `specs/2026-12-21-january-deadlines-spec.md`
(spec 1) has merged. Spec 1's `show-merge-cloudflare` turns the workstation gate green, and its
`brainstorm-fable-reader` rewrites `SKILL.md` "Models" and `claude-tooling.md`, so every task here starts from
that main. Cross-spec order can't be a `Hold:` line, so before it arms the loop, the starting session runs
`gh search prs --owner glw907 --merged "january-deadlines-spec" --json repository,number,title` and needs a
merged pull request for each of spec 1's four tasks. Today it prints `[]`.

## Intent

Geoff, 2026-12-21:

- "It's probably also worth looking at any ways we can simply or streamline existing process without losing
  anything." "So that we won't accumulate cruft over time."
- On the false stops, he chose option "2": fix them, and let a task whose only open item is a product call
  merge on its provisional choice. Sign-in, data, and secret paths still wait, through the Ask-only lists.
- "No." to keeping the `Stops:` line, and "Also when chains end, the clouseout, cleanup, and backlog filing
  should be automatic."
- "Looks right, go ahead", to the plan this spec writes down.

Goals:

- A chain waits for Geoff only at an Ask merge or a real failure, never on a red that `origin/main` shares, a
  non-blocking finding, a finding outside the task, or a product call.
- A task's tier comes from the files it changes.
- When every task has merged, the chain closes itself: sessions, worktrees, branches, backlog filing, records,
  one notice, and the approved next chain.
- Scripts replace the mechanical prose, the process files lose at least 300 words, and the gate holds each file
  under a word ceiling.

Non-goals: spec 1's items (#182, #168, the inventory test, the advisor, January's review) and spec 3's (the
light lane, household-it #96, workstation #127, the monthly review). Also out: #89, #63, #8, and a script that
runs a whole tick.

Failure: a chain merges a change to an Ask-only path without Geoff, a cleanup deletes work that isn't on the
remote, a cut leaves a rule in no file, or a process file grows past its ceiling with the gate still green.

## Approaches considered

1. Edit the prose only. Each rule stays where a session can misread it, and nothing gets shorter.
2. The pick: small scripts for the mechanical steps, the tier from the files, the readiness fix, merge terms
   that `claude-show-merge` checks, a closeout script, the verified cuts, and word ceilings in the gate.
3. A script that runs a whole tick. Passed over: the tick's send-backs are judgment.

## Mechanisms

| Mechanism | Label | Source |
| --- | --- | --- |
| Show merges for low-risk changes | community | Ship/Show/Ask, Wilsenach, <https://www.martinfowler.com/articles/ship-show-ask.html> |
| Tier computed from the diff against an Ask-only list | assembled | `claude-show-merge` already checks each changed path against the list |
| A provisional call recorded and merged | community | Callstack's "Decision taken" pattern, in the README's "Outside practice" |
| A red that `origin/main` shares doesn't block | invented | probe 2 for goal items; `gh run list` on the default branch for CI |
| Merge terms written in the spec and checked by the merge script | assembled | today's advance word, moved into the spec and `claude-show-merge` |
| Closeout and follow-on start | assembled | `claude-task-close`, `claude-as chain --tab`, `standards:log-issue` |
| Word ceilings | assembled | `claude-context-budget`'s token budgets |
| `denyInsteadOfPrompting` | assembled | `launching.md` "The `--settings` value"; three refusals in a row is probe 1 |

## When it goes wrong

- Usage over 85 percent of either weekly figure, or unreadable, launches nothing (`chains.md` step 5). The one
  measured spend is about 2 points of the all-models week for the full spec-writing run (2026-12-06).
- A Show pull request over 400 lines becomes an ask, and Geoff merges it.
- Auto mode pauses after 3 blocks in a row or 20 in all. Probe 1 tests the first.
- No allow entry clearly names `CLAUDE.md` for a task session, so a refused edit there goes to Geoff.
- A task past its clause, twice its minutes, gets one `claude stop`.
- A refused closeout step, or one in a busy repo, goes in the sitting note.
- A refused probe records `unknown`, and the rule it tests stays.

## Assumptions

| Assumption | How it is checked |
| --- | --- |
| A task session with `denyInsteadOfPrompting` keeps working after three refusals in a row | probe 1 |
| A task session can run the gate in a detached worktree of `origin/main` | probe 2 |
| `/goal` takes 8,000 characters on 2.1.354 | probe 3 |
| A tick after a merge and pull reads the new skill text | the first tick after `ready-score` merges quotes `chains.md` step 3's new sentence in its log; otherwise the old rules still merge every task, since every tier here is written out |
| A session can commit and push records to a default branch | this chain's own closeout; a refusal sends the step to the sitting note |
| `claude-as chain --tab` runs from a tick | it ran from approving sessions (cairn-cms #425); the first follow-on proves it from a tick |

## Files and searches

Every task is in glw907/workstation (`~/.dotfiles`). The research file's "Searches" table holds each pattern and
its hit count, and each `Files:` line lists the files those hits change. Every edit anchors on quoted text,
since specs 1 and 3 edit `SKILL.md`, `chains.md`, `writing-a-spec.md`, and `CLAUDE.md` too.

## Commands and refusals

The denials log holds 13 rows from 2026-11-21 to 2026-12-21 (the research file's table). So every script runs
as its own bare call, each `git` step is its own `git -C` call, no task edits `settings.json`, and only probe 1
downloads a tool. No command uses `--discard-unpushed` or `--force-remove-worktree`. Every Today value below ran
today. The research file lists the commands that have not yet run in a chain session.

## Rules reversed

| Rule | Ruling | Geoff, 2026-12-21 |
| --- | --- | --- |
| A task with no `Tier:` line is Ask ("Ask is the default"; "a task with no such line is still Ask") | merge-tiers design, 2026-11-23; commit 1274fec2, 2026-11-28 | "2" |
| A decision record is listed under `## For Geoff`, which stops the merge | commit 968e02b9, 2026-11-28 | "2" |
| `openFindings` and `unmet` count every finding and item | commit 20a213cb, 2026-11-23 | "2" |
| "A pull request with a red check is never ready", and Merging step 2's CI check, even for a red `origin/main` shares | commit ad9e721e, 2026-11-21; commit dde4d87b, 2026-12-04 | "2" |
| Only a word typed in the chain's own tab counts, and a restart loses it | commit 3abdbb5c, 2026-12-16 | "2"; "Looks right, go ahead" |
| Geoff is asked every time before a session starts a chain (now: except the approved `Next:` spec) | commit 10386914, 2026-12-10 | "Also when chains end, the clouseout, cleanup, and backlog filing should be automatic."; "Looks right, go ahead" |
| A chain spec carries a `Stops:` line | chain-stops spec, 2026-11-29; commit cbc1499a | "No." |
| "A lint script that reads a chain spec and prints its stops" was passed over | chain-stops spec, 2026-11-29 | "Looks right, go ahead" |
| "A new script holds a process rule" counts as a failure | process refinement spec, 2026-11-28 | "It's probably also worth looking at any ways we can simply or streamline existing process without losing anything." |
| An `ask` row stops a pull request at every later head | merge-tiers design, 2026-11-23 | "2" |
| A commit lands on the default branch with no pull request only when Geoff asked for it in the session (now also a chain's closing records) | `SKILL.md` "Direct changes", 2026-10-17 and 2026-11-28 | "Also when chains end, the clouseout, cleanup, and backlog filing should be automatic." |

## Backlog sweep

`check-backlog --due` prints nothing, so only the scoped sweep ran. #179 folds into `merge-terms` and
`chain-closeout`, #170 into `prose-cuts`, #167 into `chain-scripts`, and #166 into `word-ceilings`. #63, #8,
#89, #156, #165, #57, #160, #151, and #22 stay (the research file's table). No milestone closes.

## Live sessions

`claude-worktree-busy ~/.dotfiles` exits 0. `claude-sessions --all` shows `mail-corrections` and
`mail-kinds-chain` in household-it, and this review's sessions in `~/Projects/initiatives`. The workstation
`docs/STATUS.md` names three pending chain starts for the Dakota pavilion spec. Spec 1's chain runs here first.

## Before approval

One point is Geoff's, and the tasks follow its default. The closeout commits records straight to the default
branch, which needs a new `autoMode.allow` entry that only he adds. Default: `chain-closeout` writes its exact
text, and until he adds it, those steps go in the sitting note.

The conversation settled two more. Merge terms never cover a pull request that changes an Ask-only path: every
option offered kept those globs. A chain that finishes with every task merged starts the approved spec its
`Next:` line names, because option 1 said "An approved follow-on chain starts by itself" and Geoff's "2" took
option 1 whole.

## Calls Claude made

- The 400-line Show cap stays, and unreadable usage still counts as over.
- `INFER_FROM` is `tier-from-files`' build day, read against each spec's first commit (`git log --diff-filter=A`).
- An `ask` row stops a pull request only at the head it was recorded for.
- The new heading `## Calls to check` stops no merge, and the sitting note lists its items.
- A finding the spec bars from the backlog is marked `(barred)`. Non-blocking findings in the task's files stay
  in the pull request, unfiled.
- A spec approved before `merge-terms` merges gains terms only by an amendment Geoff approves.
- Each word ceiling is the file's count at `word-ceilings`' first commit, rounded up to the next 50.
- The chain seat's model and effort stay. Spec 1 owns "Models", and spec 3 owns the light-lane lines.
- Test files of Ask-only scripts stay off the list, as today.
- No standards change: `standards:diff-reviewer` already labels findings BLOCKING, NON-BLOCKING, and OUT OF SCOPE.
- `glw907/initiatives` keeps no Ask-only list.

Settled by the coordinator after the two spec reads, 2026-12-21:

1. The closeout is `claude-chain-closeout <spec>`. Whichever session merges a chain's last task runs it, the
   tick or Geoff's session in `SKILL.md` "Merging", and then it starts the `Next:` chain. Waiting for an Ask
   merge is not a stop.
2. Spec 3's light-work raises a ceiling by exactly the net words it adds and says so in its pull request.
   `word-ceilings` records that later approved specs may do the same.
3. `claude-show-merge --terms` checks merge terms, so the existing allow entry covers those merges.
4. Before the default flips, `tier-from-files` puts on the Ask-only list the files that take over Ask-only
   rules, `claude-as`, `task-report`, the four new scripts, and `claude-chain-closeout`.
5. A shared red covers CI checks as well as goal items: a check whose same job failed on the default branch's
   newest completed run doesn't block.
6. The `secret-receive` and `claude-pass` rules stay in `CLAUDE.md`, since they guard before any skill loads.
   If the moves miss 1,100 words, the ceiling comes from the real count.
7. Geoff applies `chain-scripts`' four `permissions.allow` lines before he merges it.
8. In a spec from before `INFER_FROM`, an untiered task is Ask. `Tier: show` with no `Files:` line is Show.
9. #166 folds into `word-ceilings`.
10. Probe 3 tests 8,000 characters.
11. A finding from a reviewer that doesn't label BLOCKING counts as blocking.

## Merge terms

Geoff gave every task in this spec his merge approval in advance on 2026-12-21: "You have pre-approval to merge
all." Under the chain's advance word, a pull request merges by `SKILL.md` "Merging" steps 1 to 5 when all four
hold:

1. It is marked ready, not a draft.
2. Its CI passes, by "Merging" step 2.
3. Every done item holds, or the reason given for an unmet item is a failure that `origin/main` shows too.
4. Its review left no open BLOCKING finding. A finding from a reviewer that labels none counts as blocking.

A pull request that fails a term holds itself and its children, and the sitting note says which term failed.

## Tasks

Stops: `tier-from-files`, Geoff's merge, which `ready-score` waits on; `claude-md-moves`, Geoff's merge, which
`word-ceilings` waits on; `ready-score`, which `chain-scripts` waits on; `chain-scripts`, which `merge-terms`
waits on; `merge-terms`, which `chain-closeout` waits on; `chain-closeout`, which `prose-cuts` waits on;
`prose-cuts`, which `word-ceilings` waits on; then `word-ceilings`, which nothing waits on.

The four Show tasks merge before `tier-from-files` puts their files on the Ask-only list. Each rule governs the
chain once it merges and the session pulls, and this chain's own end is the closeout's first run.

`claude-md-moves` builds on Sonnet at medium, since this spec names each change. The rest build on Opus at
medium. `standards:diff-reviewer` on Opus reads every task, with `standards:python-conventions` for Python. A
fresh reader on Opus at high and a short read on the builder's model check the spec before approval. No task
takes outside input or touches a sign-in or data path. Skill text follows `~/.claude/docs/voice/agent-facing.md`,
and quoted text lands word for word. Done items run from the worktree's root on the final commit, after this
block. The research file's "Minute estimates" holds each task's breakdown.

```bash
export PYTHONDONTWRITEBYTECODE=1; S=claude/.claude/skills/building-from-specs; R=$S/references; B=bin/.local/bin
T() { uv run --with pytest --no-project python -m pytest "$@" -q -p no:cacheprovider; }
run() { env -u ANTHROPIC_API_KEY python3 -I $S/evals/run_evals.py "$@"; }
usage() { env -u ANTHROPIC_API_KEY claude -p "/usage" --model haiku < /dev/null | grep 'Current week'; }
only() { git diff --name-only origin/main...HEAD | grep -v -c -E "$1"; }
body() { gh pr view --json body -q .body; }
P="$S/SKILL.md $R/chains.md $R/launching.md $R/watcher.md $R/tidying.md $R/writing-a-spec.md $R/planning-a-system.md $R/repo-files.md claude/.claude/skills/site-pass/SKILL.md claude/.claude/skills/cairn-pass/SKILL.md .claude/skills/dotfiles-pass/SKILL.md"
```

Today the gate fails only on `test_cairn_cms_list_follows_cairn_build`, until spec 1's `show-merge-cloudflare`
merges.

### Task 1: three probes

Name: chain-probes
Tier: show
Files: `docs/research/2026-12-21-chain-probes.md`
Parent: none

1. Run the research file's "Probe designs", each command its own bare call, in sessions named `probe-deny-on`,
   `probe-deny-off`, and `probe-goal-length`. Stop and remove only those.
2. Write the file: each probe's commands and output; a `Refused: <ts> <session> <reason>` line for each
   refusal, copied from `~/.local/state/claude-denials.jsonl`; a `Goal characters: <n>` line from
   `tr -d '\n' < <goal file> | wc -m`; and lines `Verdict 1:` to `Verdict 3:`, each reading `holds`, `fails`,
   or `unknown` when a step was refused.

| Item | Claim | Command | Today | After |
| --- | --- | --- | --- | --- |
| 1 | Each probe has its verdict | `grep -c -E '^Verdict [123]: (holds\|fails\|unknown)$' docs/research/2026-12-21-chain-probes.md` | `No such file` | `3` |
| 2 | Probe 1's three refusals happened in each session | `grep -c '^Refused: ' docs/research/2026-12-21-chain-probes.md` | `No such file` | `6`, or probe 1's verdict reads `unknown` |
| 3 | Each refusal is a real row in the denials log | `jq -r .ts ~/.local/state/claude-denials.jsonl \| grep -c -x -F -f <(grep '^Refused: ' docs/research/2026-12-21-chain-probes.md \| cut -d' ' -f2)` | `No such file` | the item 2 count |
| 4 | Probe 3 sent 8,000 characters | `grep -c -x 'Goal characters: 8000' docs/research/2026-12-21-chain-probes.md` | `No such file` | `1` |
| 5 | No probe session is left working | `claude-sessions --all \| jq '[.[] \| select(.name \| startswith("probe-")) \| select(.state=="working")] \| length'` | `0` | `0` |
| 6 | Only the task's files changed | `only '^docs/research/2026-12-21-chain-probes\.md$'` | `0` | `0` |
| 7 | The gate passes | `bash scripts/gate.sh` | fails until spec 1's `show-merge-cloudflare` merges | `gate exit: 0` |

Minutes: 45. Clause: 90.

### Task 2: the watch and close scripts

Name: watch-close-scripts
Tier: show
Files: `bin/.local/bin/claude-task-watch`, `bin/.local/bin/claude-task-close`, `tests/test_claude_task_scripts.py`
Parent: none

1. Write `claude-task-watch <name> <clause-minutes>` in Bash. It polls `claude-sessions --all` every 60
   seconds, as `watcher.md`'s loop does. It exits 0 when the newest row with that name isn't `working`, and
   exits 3 and prints the row's id once the clause has passed. It never stops a session.
2. Write `claude-task-close <owner/repo> <number> [--send-back] [--dry-run]` in Bash. It runs `SKILL.md`
   "Merging" step 5 and `launching.md` "A send-back launch" steps 1 to 3, printing each command before it runs:
   a bare `claude stop <id>` when the row is alive, a bare `claude rm <id>`, `git worktree unlock`,
   `git worktree remove` with no force, `git branch -d`, then `git push origin --delete`.
3. Without `--send-back`, it refuses unless `gh pr view` reads `MERGED`. With it, it refuses unless the
   worktree is clean and its `HEAD` equals the remote branch, and it keeps the remote branch. A failing step
   stops it with exit 1 and prints the steps left. `--dry-run` runs none. A missing row, worktree, or branch is
   skipped, so a second run is safe.
4. Test both with a fake `PATH` whose `gh`, `git`, `claude`, and `claude-sessions` log their arguments.

| Item | Claim | Command | Today | After |
| --- | --- | --- | --- | --- |
| 1 | The tests pass: a refusal on an open pull request, a send-back that keeps the remote branch, a send-back refused on a dirty worktree, a failing step that prints the rest, `--dry-run` that runs nothing, a second run that is safe, the watch's two exits, and a watch that never calls `claude stop` | `T tests/test_claude_task_scripts.py` | `no tests ran` | 9 or more passed |
| 2 | Neither script can force | `grep -c -E -- '--force\|--discard-unpushed\|-D( \|$)' $B/claude-task-close $B/claude-task-watch` | `No such file`, twice | `0`, `0` |
| 3 | The change stays under the Show cap | `git diff --shortstat origin/main...HEAD` | nothing | under 400 lines added plus deleted |
| 4 | Only the task's files changed | `only '^(bin/\.local/bin/claude-task-(watch\|close)\|tests/test_claude_task_scripts\.py)$'` | `0` | `0` |
| 5 | The gate passes | `bash scripts/gate.sh` | fails until spec 1's `show-merge-cloudflare` merges | `gate exit: 0` |

Minutes: 36. Clause: 72.

### Task 3: the launch script

Name: launch-script
Tier: show
Files: `bin/.local/bin/claude-task-launch`, `tests/test_claude_task_launch.py`
Parent: none
Hold: chain-probes

1. Write `claude-task-launch --name <n> --model <m> --effort <e> --goal-file <f> --spec <path> --repo
   <owner/repo> [--tick] [--print]` in stdlib Python, run as `python3 -I`. It runs `launching.md` checks 3 to 6,
   skipping check 3 under `--tick`. Check 3 reads the repo's workflow files and any waiver in the spec. It then
   runs the launch line of `SKILL.md` "Launching a task" with its `--settings` value word for word. `--print`
   prints that line and runs nothing.
2. The goal limit is 8,000 characters when probe 3's verdict reads `holds`, and 4,000 otherwise.
3. A failing check prints its number and what it read, and exits 1.

| Item | Claim | Command | Today | After |
| --- | --- | --- | --- | --- |
| 1 | The tests pass: one for each check, a spec that waives the repo, the limit at both lengths, `--tick`, `--print`, and a failing check's message and exit | `T tests/test_claude_task_launch.py` | `no tests ran` | 8 or more passed |
| 2 | The settings value matches the skill's | `grep -c -F 'denyInsteadOfPrompting":true},"env":{"CLAUDE_TASK_SESSION":"1"},"worktree":{"baseRef":"fresh"}}' $B/claude-task-launch $S/SKILL.md` | `No such file`, `1` | `1`, `1` |
| 3 | The limit follows probe 3 | `grep '^Verdict 3: ' docs/research/2026-12-21-chain-probes.md; grep -c -E '8000\|4000' $B/claude-task-launch` | `No such file`, twice | the verdict, then 1 or more, with 8000 only on `holds` |
| 4 | The change stays under the Show cap | `git diff --shortstat origin/main...HEAD` | nothing | under 400 lines added plus deleted |
| 5 | Only the task's files changed | `only '^(bin/\.local/bin/claude-task-launch\|tests/test_claude_task_launch\.py)$'` | `0` | `0` |
| 6 | The gate passes | `bash scripts/gate.sh` | fails until spec 1's `show-merge-cloudflare` merges | `gate exit: 0` |

Minutes: 45. Clause: 90.

### Task 4: the stops script

Name: stops-script
Tier: show
Files: `bin/.local/bin/claude-chain-stops`, `tests/test_claude_chain_stops.py`
Parent: none

1. Write `claude-chain-stops <spec> --repo <owner/repo>` in stdlib Python. It loads `claude-show-merge` with
   `importlib.machinery.SourceFileLoader` and reuses its task reader and Ask-only lists.
2. A task is Ask when its `Tier:` line reads `ask`, when its repo has no list, or when a glob on its `Files:`
   line falls under an Ask-only glob. It is Show when its `Tier:` line reads `show`, or with no `Tier:` line
   when its `Files:` line clears the list, and `unknown` with neither line. Ask wins when both apply, as in `claude-show-merge`. It prints one line per Ask task in
   merge order: `<name>: Ask, then <tasks that wait on it by Parent: or Hold:>`.

| Item | Claim | Command | Today | After |
| --- | --- | --- | --- | --- |
| 1 | The tests pass: `Tier: ask`, a repo with no list, a `Files:` glob on the list, `Files:` clear of it with no `Tier:` line, `Tier: show` with no `Files:` line, `Tier: show` with a listed glob, neither line, and the waiting tasks by `Parent:` and `Hold:` | `T tests/test_claude_chain_stops.py` | `no tests ran` | 8 or more passed |
| 2 | It finds this spec's eight Ask merges | `python3 -I $B/claude-chain-stops ~/Projects/initiatives/claude-config-alignment/specs/2026-12-21-chains-streamline-spec.md --repo glw907/workstation \| grep -c ': Ask'` | `No such file` | `8` |
| 3 | Only the task's files changed | `only '^(bin/\.local/bin/claude-chain-stops\|tests/test_claude_chain_stops\.py)$'` | `0` | `0` |
| 4 | The gate passes | `bash scripts/gate.sh` | fails until spec 1's `show-merge-cloudflare` merges | `gate exit: 0` |

Minutes: 35. Clause: 70.

### Task 5: the tier from the files

Name: tier-from-files
Tier: ask
Files: `bin/.local/bin/claude-show-merge`, `bin/.local/bin/claude-waiting`, `tests/test_claude_show_merge.py`, `tests/test_claude_waiting.py`, `claude/.claude/skills/building-from-specs/SKILL.md`, `claude/.claude/skills/building-from-specs/references/writing-a-spec.md`, `claude/.claude/skills/building-from-specs/references/chains.md`
Parent: none
Hold: watch-close-scripts, launch-script, stops-script

1. Audit the lists. Add a test ending in `_follows_roles` that holds each household-it `roles/*` folder on its
   list or in an exemption set with a reason, and class `roles/health/` under `## Decisions`. Read standards and
   cc-desk with `gh api`, and add a `_follows_` test where the repo names its risk classes or record a hand
   check under `## Decisions`. A test skips when its checkout is missing.
2. Add to the workstation list: `claude/.claude/skills/proton-pass/**`, `claude/.claude/skills/bluefin-admin/**`,
   `claude/.claude/skills/claude-infra/**`, the `secrets.md`, `software-tiers.md`, `calm-desktop.md`, and
   `google-workspace.md` files under `claude/.claude/docs/bluefin-admin/`, and the `bin/.local/bin` files
   `claude-as`, `task-report`, `claude-task-close`, `claude-task-launch`, `claude-task-watch`,
   `claude-chain-stops`, and `claude-chain-closeout`.
3. Flip the rule in `claude-show-merge` and `claude-waiting`. With no `Tier:` line, a task of a spec first
   committed on or after the constant `INFER_FROM` is Show when no changed path is on its repo's list, and Ask
   before it. `Tier: ask` forces Ask, `Tier: show` with no `Files:` line is Show, and a repo with no list stays
   Ask. `check_spec` no longer requires `Files:`, and still fails a path a present one doesn't cover.
4. Compare `From spec` and `--spec` paths after resolving each. Let an `ask` row block only at its own head.
5. Replace each quoted sentence with "A task with no `Tier:` line is Show when no path it changes is on its
   repo's Ask-only list.": in `SKILL.md`, "A spec's author marks `Tier: show` wherever the files allow it, and a
   task with no such line is still Ask."; in `writing-a-spec.md`, "The spec's author marks `Tier: show`
   wherever the files allow it, and a task with no such line is Ask." Reword to the new rule `chains.md` step
   4's "a ready task whose spec section reads `Tier: show` (no such line means Ask)", and `SKILL.md`'s "or for a
   task he marked `Tier: show` when the spec was approved", "A task whose spec section reads `Tier: show`, a tier
   Geoff approved with the spec", and "whose task section reads `Tier: show`". `writing-a-spec.md`'s "A Show
   task's `Files:` line has backticked globs that cover every path it will change" gains that the line is
   optional.
6. Under `## Before merge`, give Geoff `autoMode.allow`'s spec-task entry with "for a task his approved spec
   marks Show, through `claude-show-merge`" reworded as "when `claude-show-merge` passes it".

| Item | Claim | Command | Today | After |
| --- | --- | --- | --- | --- |
| 1 | The tier decision holds on fixtures: clear files with no `Tier:` line, a listed path with none, `Tier: ask`, `Tier: show` with no `Files:` line, a repo with no list, a spec from before `INFER_FROM`, resolved paths, and an `ask` row at an older head | `T tests/test_claude_show_merge.py tests/test_claude_waiting.py -k 'inferred or no_list or before_infer or declared_show or same_head or resolved'` | `106 deselected` | 9 or more passed |
| 2 | Each list has its drift test | `T tests/test_claude_show_merge.py -k follow` | `1 failed, 5 passed` | 7 or more passed, none failed |
| 3 | Both suites pass | `T tests/test_claude_show_merge.py tests/test_claude_waiting.py` | `1 failed, 105 passed` | no failure |
| 4 | A repo with no list stays Ask | `python3 -I $B/claude-show-merge --ask-only glw907/initiatives; echo $?` | `glw907/initiatives has no Ask-only list, so its tasks stay Ask`, `1` | the same |
| 5 | The fourteen globs are on the list | `python3 -I $B/claude-show-merge --ask-only glw907/workstation \| grep -c -E 'proton-pass\|bluefin-admin\|claude-infra\|claude-as$\|task-report\|claude-task-\|claude-chain-'` | `0` | `14` |
| 6 | The old sentences are gone | `grep -c -E 'no such line\|marked .Tier: show.\|reads .Tier: show.' $S/SKILL.md $R/writing-a-spec.md $R/chains.md` | `4`, `1`, `1` | `0`, `0`, `0` |
| 7 | The new rule is written | `grep -c -F 'is Show when no path it changes is on its' $S/SKILL.md $R/writing-a-spec.md` | `0`, `0` | `1`, `1` |
| 8 | Geoff has the reworded entry | `body \| grep -c 'when .claude-show-merge. passes it'` | no pull request | 1 or more |
| 9 | Only the task's files changed | `only '^(bin/\.local/bin/claude-(show-merge\|waiting)\|tests/test_claude_(show_merge\|waiting)\.py\|claude/\.claude/skills/building-from-specs/(SKILL\|references/(writing-a-spec\|chains))\.md)$'` | `0` | `0` |
| 10 | The gate passes | `bash scripts/gate.sh` | fails until spec 1's `show-merge-cloudflare` merges | `gate exit: 0` |

Minutes: 75. Clause: 150.

### Task 6: moves out of the global CLAUDE.md

Name: claude-md-moves
Tier: ask
Files: `claude/.claude/CLAUDE.md`, `claude/.claude/skills/proton-pass/SKILL.md`, `claude/.claude/skills/bluefin-admin/SKILL.md`, `claude/.claude/skills/claude-infra/SKILL.md`
Parent: none

1. From "## Secrets", move to `proton-pass` the sentence that opens "A new long-lived secret originates" and the
   bullet that opens "Full flows, exceptions, and store order", and delete the bullet that opens "Proton Pass is
   the authoritative record", which the skill already holds. The `secret-receive` and `claude-pass` sentences
   stay. Leave: "- The `proton-pass` skill holds where a new secret starts, the check before calling a
   credential missing, and the store order." Add "before saying a credential is missing" to its description.
2. From "## Sysadmin Preferences", move to `bluefin-admin` the bullets that open "Software tiers", "Calm
   desktop", and "Google Workspace". Leave: "- The `bluefin-admin` skill holds the software tiers and their
   manifests, the calm desktop, and the Google Workspace tools."
3. From "## In every repo", move the bullet that opens "Tool languages" to `claude-infra`. Leave: "- A new
   tool's language follows the `claude-infra` skill." Add "or choosing a new tool's language" to its description.

| Item | Claim | Command | Today | After |
| --- | --- | --- | --- | --- |
| 1 | The age-store sentence moved | `grep -c -F 'originates in the workstation age store' claude/.claude/CLAUDE.md claude/.claude/skills/proton-pass/SKILL.md` | `1`, `0` | `0`, `1` |
| 2 | The authoritative-record rule is in one place | `grep -c -F 'is the authoritative record of every credential' claude/.claude/CLAUDE.md claude/.claude/skills/proton-pass/SKILL.md` | `1`, `1` | `0`, `1` |
| 3 | The store-order pointer moved | `grep -c -F 'Full flows, exceptions, and store order' claude/.claude/CLAUDE.md claude/.claude/skills/proton-pass/SKILL.md` | `1`, `0` | `0`, `1` |
| 4 | Software tiers moved | `grep -c -F 'records itself in its tier' claude/.claude/CLAUDE.md claude/.claude/skills/bluefin-admin/SKILL.md` | `1`, `0` | `0`, `1` |
| 5 | Calm desktop moved | `grep -c -F 'only critical items interrupt' claude/.claude/CLAUDE.md claude/.claude/skills/bluefin-admin/SKILL.md` | `1`, `0` | `0`, `1` |
| 6 | Google Workspace moved | `grep -c -F 'never MCP' claude/.claude/CLAUDE.md claude/.claude/skills/bluefin-admin/SKILL.md` | `1`, `0` | `0`, `1` |
| 7 | Tool languages moved | `grep -c -F 'Tool languages' claude/.claude/CLAUDE.md claude/.claude/skills/claude-infra/SKILL.md` | `1`, `0` | `0`, `1` |
| 8 | The three pointers are in place | `grep -c -E 'The .proton-pass. skill holds where\|The .bluefin-admin. skill holds the software\|follows the .claude-infra. skill' claude/.claude/CLAUDE.md` | `0` | `3` |
| 9 | The early guards stay | `grep -c -F 'secret-receive NAME' claude/.claude/CLAUDE.md; grep -c -F '(values on stdin)' claude/.claude/CLAUDE.md` | `1`, `1` | `1`, `1` |
| 10 | The descriptions carry the new triggers | `grep -c -F 'before saying a credential is missing' claude/.claude/skills/proton-pass/SKILL.md; grep -c -F "choosing a new tool's language" claude/.claude/skills/claude-infra/SKILL.md` | `0`, `0` | `1`, `1` |
| 11 | `CLAUDE.md` is shorter and in budget | `wc -w < claude/.claude/CLAUDE.md; bash $B/claude-context-budget claude/.claude/CLAUDE.md; echo $?` | `1220`, `0` | 1,100 or fewer, or the count under `## Decisions`; `0` |
| 12 | Only the task's files changed | `only '^claude/\.claude/(CLAUDE\.md\|skills/(proton-pass\|bluefin-admin\|claude-infra)/SKILL\.md)$'` | `0` | `0` |
| 13 | The gate passes | `bash scripts/gate.sh` | fails until spec 1's `show-merge-cloudflare` merges | `gate exit: 0` |

Minutes: 35. Clause: 70.

### Task 7: what counts against a task

Name: ready-score
Tier: ask
Files: `claude/.claude/skills/building-from-specs/SKILL.md`, `claude/.claude/skills/building-from-specs/references/chains.md`, `bin/.local/bin/task-report`, `tests/test_task_report.py`, `bin/.local/bin/claude-show-merge`, `tests/test_claude_show_merge.py`
Parent: tier-from-files
Hold: chain-probes

1. In "The pull request" item 3, "`openFindings` counts only findings in the task's files, and the rest go under
   `## Findings outside the task`." becomes "`openFindings` counts only BLOCKING findings in the task's files,
   and a finding with no such label counts. Other findings in its files stay in the body, unfiled, and findings
   in other files go under `## Findings outside the task`."
2. In "Gates and review", "Findings still open after the second read go under `## For Geoff`." becomes "BLOCKING
   findings still open after the second read go under `## For Geoff`, and the rest stay in the body."
3. Add the shared-red rule. A goal item whose every failing test, leg, or line also fails on `origin/main`, run
   there by probe 2's form, is left out of `unmet` and listed with both outputs under `## Findings outside the
   task`; the `task-score` adds `"unmetOnMain"`. When probe 2 reads `fails` or `unknown`, skip this part and
   say why under `## Decisions`. A failing CI check whose same workflow job failed on the default branch's
   newest completed run doesn't block: `claude-show-merge`'s CI check, "Merging" step 2, and `chains.md` step 3
   say so.
4. In "In place of a question", the method row's "lists it under `## For Geoff`. That heading stops
   `claude-show-merge`, and Geoff's approval of the pull request accepts the record." becomes "lists it under
   `## Calls to check`, and the merge accepts the record." The product row lists its option there too. Add
   `## Calls to check` to "The pull request" before item 6, which stops no merge; step 7's sitting note lists it.
5. Drop `"reds": 0` from the example and from `task-report`.

| Item | Claim | Command | Today | After |
| --- | --- | --- | --- | --- |
| 1 | The new heading is in both files | `grep -c -F 'Calls to check' $S/SKILL.md $R/chains.md` | `0`, `0` | 3 or more, 1 or more |
| 2 | Only blocking findings count, and unlabeled ones do | `grep -c -F 'BLOCKING' $S/SKILL.md; grep -c -F 'a finding with no such label counts' $S/SKILL.md` | `0`, `0` | 2 or more, `1` |
| 3 | The second-read sentence is reworded | `grep -c -F 'Findings still open after the second read go under' $S/SKILL.md; grep -c -F 'BLOCKING findings still open' $S/SKILL.md` | `1`, `0` | `0`, `1` |
| 4 | A red the default branch shares doesn't block, and one it doesn't share still does | `T tests/test_claude_show_merge.py -k shared_red` | `91 deselected` | 3 or more passed |
| 5 | The goal-item rule follows probe 2 | `grep '^Verdict 2: ' docs/research/2026-12-21-chain-probes.md; grep -c -F 'unmetOnMain' $S/SKILL.md; body \| grep -c -F 'probe 2'` | the verdict, `0`, no pull request | on `holds`, 1 or more then any; otherwise `0` then 1 or more |
| 6 | `reds` is gone and the score keeps its keys | `grep -c -F '"reds"' $B/task-report $S/SKILL.md; grep -c -F '"unmet"' $S/SKILL.md` | `1`, `1`, then 1 or more | `0`, `0`, then 1 or more |
| 7 | Both suites pass | `T tests/test_task_report.py tests/test_claude_show_merge.py` | `1 failed, 122 passed` | no failure |
| 8 | Only the task's files changed | `only '^(claude/\.claude/skills/building-from-specs/(SKILL\|references/chains)\.md\|bin/\.local/bin/(task-report\|claude-show-merge)\|tests/test_(task_report\|claude_show_merge)\.py)$'` | `0` | `0` |
| 9 | The gate passes | `bash scripts/gate.sh` | fails until spec 1's `show-merge-cloudflare` merges | `gate exit: 0` |

Minutes: 65. Clause: 130.

### Task 8: the scripts take over the steps

Name: chain-scripts
Tier: ask
Files: `claude/.claude/skills/building-from-specs/SKILL.md`, `claude/.claude/skills/building-from-specs/references/chains.md`, `claude/.claude/skills/building-from-specs/references/launching.md`, `claude/.claude/skills/building-from-specs/references/watcher.md`, `claude/.claude/skills/building-from-specs/references/repo-files.md`, `claude/.claude/skills/building-from-specs/evals/evals.json`, `.claude/skills/dotfiles-pass/SKILL.md`, `scripts/check.sh`
Parent: ready-score

1. `SKILL.md` "Merging" step 5 becomes: run `claude-task-close <r> <n>` as its own call, and when it stops on a
   refusal, run the steps it printed bare, one call each. `chains.md` tick step 4 runs the same on exit 0.
   `launching.md` "A send-back launch" steps 1 to 3 become `claude-task-close <r> <n> --send-back`.
2. "Launching a task" and `launching.md` checks 3 to 6 point to `claude-task-launch`, with `--print` as the
   fallback. `watcher.md` uses `claude-task-watch`.
3. Write probe 1's and probe 3's verdicts into `chains.md`'s "Auto mode pauses after 3 blocks in a row or 20 in
   all, which halts the chain." and "a goal holds 4,000 characters", and into `launching.md` check 6.
4. Remove the `Reviewed <sha>` mentions from `chains.md` step 6 and `launching.md`.
5. Add the four scripts to `dotfiles-pass` "Paths" and to the `check.sh` pytest leg's file pattern.
6. Fold #167: run the repo pass skill's "After a merge" only when it has one.
7. Reword the `evals.json` trigger case that names "Merging steps 4 and 5" only if it no longer fits.
8. Under `## Before merge`, give `Bash(claude-task-close *)`, `Bash(claude-task-launch *)`,
   `Bash(claude-task-watch *)`, and `Bash(claude-chain-stops *)` for Geoff's session to apply through
   `claude-tooling-sync` before he merges.

| Item | Claim | Command | Today | After |
| --- | --- | --- | --- | --- |
| 1 | The skill calls the close script, tick step 4 included | `grep -c -F 'claude-task-close' $S/SKILL.md $R/launching.md $R/chains.md; awk '/^4\. /,/^5\. /' $R/chains.md \| grep -c -F 'claude-task-close'` | `0`, `0`, `0`, then `0` | 1 or more in each, then 1 or more |
| 2 | The hand-run cleanup lives only in the script | `grep -c -E 'claude rm\|git worktree remove' $S/SKILL.md $R/chains.md $R/launching.md $B/claude-task-close` | `2`, `0`, `1`, `No such file` | `0`, `0`, `0`, 2 or more |
| 3 | The `Reviewed <sha>` line is gone, and `reviewedSha` stays | `grep -c -F 'Reviewed <sha>' $R/chains.md $R/launching.md; grep -c -F 'reviewedSha' $S/SKILL.md` | `1`, `1`, then `2` | `0`, `0`, then `2` |
| 4 | The launch and watch scripts replace their prose | `grep -c -F 'claude-task-launch' $S/SKILL.md $R/launching.md; grep -c -F 'until claude-sessions' $R/watcher.md; grep -c -F 'claude-task-watch' $R/watcher.md` | `0`, `0`, then `1`, then `0` | 1 or more each, then `0`, then 1 or more |
| 5 | Check 6 states probe 3's limit | `grep '^Verdict 3: ' docs/research/2026-12-21-chain-probes.md; grep -c -F 'holds 8,000 characters' $R/launching.md` | `No such file`, `0` | `Verdict 3: holds` then `1`, or another verdict then `0` |
| 6 | Paths and the leg name the scripts | `grep -c -E 'claude-(task-(close\|launch\|watch)\|chain-stops)' .claude/skills/dotfiles-pass/SKILL.md scripts/check.sh` | `0`, `0` | 4 or more, 1 or more |
| 7 | #167 is folded | `grep -c -F 'only when it has one' $R/chains.md` | `0` | 1 or more |
| 8 | `evals.json` still parses | `python3 -I -m json.tool $S/evals/evals.json > /dev/null; echo $?` | `0` | `0` |
| 9 | Geoff has the four lines | `body \| grep -c -E 'Bash\(claude-(task-(close\|launch\|watch)\|chain-stops) \*\)'` | no pull request | `4` |
| 10 | Only the task's files changed | `only '^(claude/\.claude/skills/building-from-specs/(SKILL\.md\|references/(chains\|launching\|watcher\|repo-files)\.md\|evals/evals\.json)\|\.claude/skills/dotfiles-pass/SKILL\.md\|scripts/check\.sh)$'` | `0` | `0` |
| 11 | The gate passes | `bash scripts/gate.sh` | fails until spec 1's `show-merge-cloudflare` merges | `gate exit: 0` |

Minutes: 45. Clause: 90.

### Task 9: merge terms and the next chain

Name: merge-terms
Tier: ask
Files: `claude/.claude/skills/building-from-specs/references/chains.md`, `claude/.claude/skills/building-from-specs/references/launching.md`, `claude/.claude/skills/building-from-specs/references/writing-a-spec.md`, `claude/.claude/skills/building-from-specs/SKILL.md`, `bin/.local/bin/claude-show-merge`, `tests/test_claude_show_merge.py`, `bin/.local/bin/claude-as`, `tests/claude-as.test.sh`, `claude/.claude/CLAUDE.md`
Parent: chain-scripts

1. Rename `chains.md` "## An advance word" to "## Merge terms". A spec may hold a `## Merge terms` section,
   approved with it, which the tick reads from the default branch, so it survives a restart. No typed word adds
   to it, and it never covers a pull request that changes an Ask-only path. Rename each "advance word" in step 6
   and `launching.md`.
2. Add `--terms` to `claude-show-merge`. For an Ask task it passes the tier check only when the spec as approved
   holds `## Merge terms` naming the task and no changed path is on the list; every other check still runs. Tick
   step 4 uses it for such a task.
3. In `SKILL.md` "Chains", "Geoff is asked every time before a session starts one (Geoff, 2026-12-10)" gains
   "except the approved spec a finished chain's `Next:` line names (Geoff, 2026-12-21)".
4. `writing-a-spec.md` describes the optional `Next:` header line and `## Merge terms` section.
5. The start prompt in `SKILL.md` "Chains" and in `claude-as` says "under 85 percent of the weekly usage" after
   "the usage read". The test holds the two equal.
6. In `CLAUDE.md`, "or, for a task his approved spec marks Show, when `claude-show-merge` passes" becomes "or,
   for a Show task or one its approved spec's merge terms cover, when `claude-show-merge` passes".

| Item | Claim | Command | Today | After |
| --- | --- | --- | --- | --- |
| 1 | The advance word became merge terms | `grep -c -F 'advance word' $R/chains.md $R/launching.md; grep -c -F '## Merge terms' $R/chains.md $R/writing-a-spec.md` | `4`, `1`, then `0`, `0` | `0`, `0`, then 1 or more each |
| 2 | Terms pass a covered task and never an Ask-only path, a task they don't name, or a spec without them | `T tests/test_claude_show_merge.py -k terms` | `91 deselected` | 4 or more passed |
| 3 | The tick uses `--terms` | `awk '/^4\. /,/^5\. /' $R/chains.md \| grep -c -F -- '--terms'` | `0` | 1 or more |
| 4 | `Next:` is written, with its exception | `grep -c -F 'Next:' $R/chains.md $R/writing-a-spec.md $S/SKILL.md` | `0`, `0`, `0` | 1 or more each |
| 5 | The prompt names the ceiling, and its test passes | `grep -c -F '85 percent' $B/claude-as; bash tests/claude-as.test.sh` | `0`, `claude-as: OK` | `1`, `claude-as: OK` |
| 6 | `CLAUDE.md` names terms | `grep -c -F 'his approved spec marks Show' claude/.claude/CLAUDE.md; grep -c -F 'merge terms cover' claude/.claude/CLAUDE.md` | `1`, `0` | `0`, `1` |
| 7 | Only the task's files changed | `only '^(claude/\.claude/skills/building-from-specs/(SKILL\|references/(chains\|launching\|writing-a-spec))\.md\|bin/\.local/bin/(claude-as\|claude-show-merge)\|tests/(claude-as\.test\.sh\|test_claude_show_merge\.py)\|claude/\.claude/CLAUDE\.md)$'` | `0` | `0` |
| 8 | The gate passes | `bash scripts/gate.sh` | fails until spec 1's `show-merge-cloudflare` merges | `gate exit: 0` |

Minutes: 70. Clause: 140.

### Task 10: the closeout

Name: chain-closeout
Tier: ask
Files: `bin/.local/bin/claude-chain-closeout`, `tests/test_claude_chain_closeout.py`, `claude/.claude/skills/building-from-specs/references/chains.md`, `claude/.claude/skills/building-from-specs/SKILL.md`, `claude/.claude/skills/building-from-specs/references/writing-a-spec.md`, `bin/.local/bin/claude-notify`, `tests/claude-notify.test.sh`, `scripts/check.sh`
Parent: merge-terms

1. Write `claude-chain-closeout <spec> --repo <owner/repo> --checkout <path> [--next] [--dry-run]` in stdlib
   Python. `--repo` names where the tasks' pull requests are, and `--checkout` the primary checkout whose
   `docs/STATUS.md` it edits; the spec's own repo is found from the spec's path. It refuses unless every task
   has a merged pull request whose `From spec` line names the spec. It runs `claude-task-close` for each task with a
   row or branch left, sets the spec's `Status:` to `done` with the date, adds a closing line to the repo's
   `docs/STATUS.md`, and commits and pushes each, one `git -C` call at a time. It prints a `File:` line for each
   `## Findings outside the task` item not marked `(barred)`, and a `Done:` line for each backlog item the spec
   folds. `--next` sends `claude-notify --chain done` and runs `claude-as chain --tab <path>` when the `Next:`
   spec's `Status:` reads `approved`. A second run is safe.
2. Add `chains.md` "## Closeout". The session that merges a chain's last task, the tick or Geoff's session in
   `SKILL.md` "Merging", runs the script. It files each `File:` item through `standards:log-issue` after a
   `grep` of that backlog, marks each `Done:` item, closes the initiative record through `log-project`, and then
   runs `--next`. Step 7 says waiting for an Ask merge is not a stop.
3. Add `--chain waiting|done <text>` to `claude-notify`, at normal urgency with one replace-id per chain, per
   `calm-desktop.md`. Under `CLAUDE_TASK_SESSION=1` it sends nothing and exits 1. Step 7 sends `waiting` once
   when it stops for Geoff.
4. `SKILL.md`: a barred finding is marked `(barred)`. `writing-a-spec.md`: a chain's last task carries the repo's
   close checklist (cairn-cms #409). Add `check.sh` legs for the two tests.
5. Under `## Before merge`, give Geoff `Bash(claude-chain-closeout *)` and the exact `autoMode.allow` entry for
   a chain session's closing commits and pushes of the records step 1 names, once every task of an approved
   spec has merged.

| Item | Claim | Command | Today | After |
| --- | --- | --- | --- | --- |
| 1 | The script's tests pass: a refusal with an open task, a pull request in another repo ignored, `--dry-run`, a barred finding left out, a folded item printed, `--next` with an approved and an unapproved `Next:` spec, and a safe second run | `T tests/test_claude_chain_closeout.py` | `no tests ran` | 8 or more passed |
| 2 | The closeout is written, with its filing and both runners | `grep -c -F '## Closeout' $R/chains.md; grep -c -F 'log-issue' $R/chains.md; grep -c -F 'claude-chain-closeout' $S/SKILL.md $R/chains.md` | `0`, `0`, `0`, `0` | `1`, 1 or more, 1 or more each |
| 3 | An Ask wait is not a stop | `grep -c -F 'not a stop' $R/chains.md` | `0` | 1 or more |
| 4 | The notice works and stays out of task sessions | `bash tests/claude-notify.test.sh` | `No such file` | `claude-notify: OK` |
| 5 | Barred findings and the last task's checklist are written | `grep -c -F '(barred)' $S/SKILL.md; grep -c -F 'close checklist' $R/writing-a-spec.md` | `0`, `0` | 1 or more each |
| 6 | The gate runs both tests | `grep -c -E 'claude-notify\.test\|claude-chain-closeout' scripts/check.sh` | `0` | 2 or more |
| 7 | Geoff has the allow line and entry | `body \| grep -c -E 'claude-chain-closeout \*\|autoMode\.allow'` | no pull request | 2 or more |
| 8 | Only the task's files changed | `only '^(bin/\.local/bin/(claude-chain-closeout\|claude-notify)\|tests/(test_claude_chain_closeout\.py\|claude-notify\.test\.sh)\|claude/\.claude/skills/building-from-specs/(SKILL\|references/(chains\|writing-a-spec))\.md\|scripts/check\.sh)$'` | `0` | `0` |
| 9 | The gate passes | `bash scripts/gate.sh` | fails until spec 1's `show-merge-cloudflare` merges | `gate exit: 0` |

Minutes: 80. Clause: 160.

### Task 11: the cuts

Name: prose-cuts
Tier: ask
Files: `claude/.claude/skills/building-from-specs/SKILL.md`, `claude/.claude/skills/building-from-specs/references/*.md`, `claude/.claude/skills/site-pass/SKILL.md`, `claude/.claude/skills/cairn-pass/SKILL.md`, `.claude/skills/dotfiles-pass/SKILL.md`, `claude/.claude/skills/building-from-specs/evals/files/spec-writing/write-shared-file/samples/*.md`
Parent: chain-closeout

1. Make each cut in the research file's "The cuts, quoted", anchored on its quote. Skip a cut whose text an
   earlier task already changed, and name it under `## Decisions`.
2. Replace `site-pass`'s "Add the task's design decisions to the site's architecture doc" with the
   `docs/decisions/` rule of `repo-files.md`.
3. Remove `Stops:` from `writing-a-spec.md` and the three `write-shared-file` samples. "Before approval" says to
   run `claude-chain-stops <spec> --repo <r>` and show Geoff its output.
4. Fold #170 as its backlog entry says.

| Item | Claim | Command | Today | After |
| --- | --- | --- | --- | --- |
| 1 | This task alone cuts at least 300 words: the branch's base against its head | `for f in $P; do git show $(git merge-base origin/main HEAD):$f; done \| wc -w; cat $P \| wc -w` | `11613`, `11613` | the second 300 or more below the first |
| 2 | Each cut rule keeps its home | `grep -c -F 'starts a watcher in the same turn' $R/watcher.md; grep -c -F 'changes no behavior (Beck' $R/tidying.md; grep -c -F 'Exempt:' $R/writing-a-spec.md; grep -c -F 'fresh reader' $S/SKILL.md; grep -c -F 'is never ready' $S/SKILL.md; grep -c -F 'npx svelte-kit sync' claude/.claude/skills/site-pass/SKILL.md; grep -c -F 'reviewedSha' $S/SKILL.md; grep -c -F 'gitleaks git' .claude/skills/dotfiles-pass/SKILL.md; grep -c -E 'SIZE_CAP = 400\|def check_body' $B/claude-show-merge` | 1 or more in each | 1 or more in each, and `2` for the last |
| 3 | `Stops:` is gone, and approval runs the script | `grep -c -F 'Stops:' $R/writing-a-spec.md $S/evals/files/spec-writing/write-shared-file/samples/*.md; grep -c -F 'claude-chain-stops' $R/writing-a-spec.md` | `3`, `1`, `1`, `1`, then `0` | `0`, `0`, `0`, `0`, then 1 or more |
| 4 | The case's graders still hold | `run --suite spec-writing --check-graders --only write-shared-file --max-total-usd 2` | `ok write-shared-file trap 3 samples (6 judge answers), length 2, built 2, guide 2; fixture trap in place` | the same |
| 5 | Decisions go to `docs/decisions/` | `grep -c -F 'architecture doc' claude/.claude/skills/site-pass/SKILL.md; grep -c -F 'docs/decisions/' claude/.claude/skills/site-pass/SKILL.md` | `1`, `0` | `0`, 1 or more |
| 6 | #170 is folded | `body \| grep -c -F '#170'` | no pull request | 1 or more |
| 7 | Only the task's files changed | `only '^(claude/\.claude/skills/(building-from-specs/(SKILL\.md\|references/[^/]+\.md\|evals/files/spec-writing/write-shared-file/samples/[^/]+\.md)\|site-pass/SKILL\.md\|cairn-pass/SKILL\.md)\|\.claude/skills/dotfiles-pass/SKILL\.md)$'` | `0` | `0` |
| 8 | The gate passes | `bash scripts/gate.sh` | fails until spec 1's `show-merge-cloudflare` merges | `gate exit: 0` |

Minutes: 60. Clause: 120.

### Task 12: word ceilings, #166, and the final run

Name: word-ceilings
Tier: ask
Files: `bin/.local/bin/claude-context-budget`, `tests/claude-context-budget.test.sh`, `scripts/check.sh`, `claude/.claude/skills/building-from-specs/evals/run_evals.py`, `tests/test_run_evals.py`, `claude/.claude/skills/building-from-specs/evals/results/2026-12-21/word-ceilings/**`
Parent: prose-cuts
Hold: claude-md-moves

1. Add `--words` to `claude-context-budget`: a table of the eleven files in `$P` and the global `CLAUDE.md`, each
   with its ceiling, exiting 2 with each file over it named. Its comment and error say an approved spec may
   raise a ceiling by exactly the net words it adds, stated in its pull request. Add a `check.sh` leg named
   `word-ceilings` that runs it.
2. Fold #166: `guide_check` in `run_evals.py` expands a variable set earlier in the same Bash call.
3. Commit, then run `usage`, `run --suite spec-writing --run --jobs 4 --out $F/final` with
   `F=$S/evals/results/2026-12-21/word-ceilings`, and `usage`. A failing case runs once more with
   `--only <case>`. Over 85 percent, skip the run and mark items 5 and 6 unmet.
4. Write `$F/README.md` with each `usage` read and each case that ran twice.

| Item | Claim | Command | Today | After |
| --- | --- | --- | --- | --- |
| 1 | The ceilings exist, with the raise rule | `grep -c -F -- '--words' $B/claude-context-budget scripts/check.sh; grep -c -F 'net words' $B/claude-context-budget` | `0`, `0`, then `0` | 1 or more each, then 1 or more |
| 2 | A file over its ceiling fails the gate's leg | `printf ' w%.0s' $(seq 400) >> claude/.claude/CLAUDE.md; bash scripts/check.sh --leg word-ceilings; echo $?; git checkout -- claude/.claude/CLAUDE.md` | `check: no leg named word-ceilings; the legs are:`, `2` | names `CLAUDE.md`, nonzero |
| 3 | Its test passes, including a file over its ceiling | `bash tests/claude-context-budget.test.sh; echo $?` | `0` | `0` |
| 4 | #166 is fixed | `T tests/test_run_evals.py -k variable` | `32 deselected` | 1 or more passed |
| 5 | The spec-writing suite passes on the final commit | `run --summary $F/final --require-pass; echo $?` | on the 2026-12-06 run: `error: a check failed`, `1` | `0` |
| 6 | The usage reads are recorded | `grep -c 'Current week' $F/README.md` | `No such file` | 4 or more |
| 7 | Only the task's files changed | `only '^(bin/\.local/bin/claude-context-budget\|tests/(claude-context-budget\.test\.sh\|test_run_evals\.py)\|scripts/check\.sh\|claude/\.claude/skills/building-from-specs/evals/(run_evals\.py\|results/2026-12-21/word-ceilings/.*))$'` | `0` | `0` |
| 8 | The gate passes | `bash scripts/gate.sh` | fails until spec 1's `show-merge-cloudflare` merges | `gate exit: 0` |

Minutes: 80. Clause: 160.
