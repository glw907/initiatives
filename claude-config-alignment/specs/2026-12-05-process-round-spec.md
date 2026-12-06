# The spec-writing runner drops its false fails, and the guide gains the round's rules

Status: built. Both tasks merged as workstation 320 (2026-12-05) and 321 (2026-12-06). Geoff approved it on 2026-12-05 ("approved."), with the default to each of the four points in "Before approval".

## Intent

Geoff, 2026-12-05: "I'd like to deal with any remaining process issues in the backlog." He chose "Six small
items" (#152, #153, #154, #157, #158, #159) and, for the grader fault in `write-sitting-step`, "Fix it in
this round".

- Goals: those items land, and one full suite run records the guide that ships.
- Non-goals: #130, #115, and #89, each with its own spec later, and #33, whose spec is queued.
- Failure: the spend clause goes in though its case passed, or the guide or the runner changes after the
  final run.

## Approaches considered

The plainest way makes every edit and runs the suite once, which can't tell a needed rule from an unneeded
one. The pick keeps the bar of `2026-12-04-spec-writing-round-spec.md`, stated in item 7 of `runner-fixes`:
a rule enters the guide only where its case fails.

## Mechanisms

- Case first is documented: "Create just enough content to address the gaps and pass evaluations"
  (<https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices>).
- The runner fixes are invented, with their probes in items 1 and 2 of `runner-fixes`.
- The send-back steps are assembled from the run for pull request 316 and `git-worktree(1)`: "add refuses to
  create a new worktree when `<commit-ish>` is a branch name and is already checked out by another worktree".

## When it goes wrong

- Over 85 percent on either weekly figure, a task skips its run and marks the run's items unmet.
- A verdict of `none` leaves the clause out and #158 open. A final-run session that doesn't count by the
  bar runs once more.
- A review finding in a file after its runs goes under `## For Geoff`, unfixed, since a fix would outdate
  the runs.

## Assumptions

Both tasks rest on a full run costing the 6 and 13 points that pull request 316 measured once, so each
reads `usage` first.

## Files and searches

`git grep -n -E 'One fresh reader|number for each limit'` outside `docs/`, the backlog files, and stored
results: 2 hits, both in the guide, and both change. `quote_found|guide_check`, same scope: 5 hits, all in
`run_evals.py`. `send back|send-back|sent back`, ignoring case, over the skill: 4 hits, and `chains.md`
line 58 gains a pointer. No choice passes the screen of `planning-a-system.md`.

## Commands and refusals

Tasks run the Edit tool, `git`, `jq`, `python3 -I`, `uv run`, the runner, `claude -p "/usage"`, the gate, and
`gh pr create`. Of the denials log's 170 rows since 2026-11-05, the 17 that name `python3 -I` are file
edits, reads beside `claude stop` or `claude agents`, and classifier outages. The worktree guard refused the
last round's export of `origin/main`'s script (#89), so items 1 and 2 of `runner-fixes` call today's
function through `runpy`. That form, both `env -u` forms, and `git checkout -B` onto a pushed branch ran
today, outside a worktree.

## Before approval

Four points are Geoff's. The tasks follow the defaults.

1. #152's `Status: proposed` half closes as done: 27 of 27 specs stored since `SKILL.md` "Chains" gained its
   sentence open with the line, against 0 of 6 before. Otherwise the guide gains a line.
2. #157 and #152's reader count enter the guide with no case, since the suite grades a spec or a reader's
   report, never what a session does around one. Otherwise they wait.
3. #158 gets a case, since a spec's text can be graded, which makes `runner-fixes` an Opus task with one
   or two Fable sessions. Otherwise the clause goes in on his ruling.
4. Usage: about 8 points of the all-models week and 16 of the Fable week, on today's 21 and 33 percent,
   plus the task sessions' unmeasured share.

Read today at `dc18cf8e`: no background session works in `~/.dotfiles`, `main` is level with `origin/main`,
and three cairn-cms sessions are working, which share the week's limit and the four-session limit of
`launching.md` check 4.

## Tasks

Stops: `runner-fixes`, Geoff's merge, which `guide-edits` waits on; then `guide-edits`, which nothing waits
on. No task is Show, since `claude-show-merge --ask-only glw907/workstation` prints
`claude/.claude/skills/building-from-specs/**`.

`runner-fixes` builds on Opus, since it writes a case, and `guide-edits` on Sonnet, both at medium.
`standards:diff-reviewer` reads each, with `standards:python-conventions` for the runner. No task takes
outside input, touches a sign-in or data path, or edits `BACKLOG.md` or a memory file. Quoted text lands
word for word, and skill text follows `~/.claude/docs/voice/agent-facing.md`. Done items run from the
worktree's root on the final commit, after this block.

```bash
export PYTHONDONTWRITEBYTECODE=1; S=claude/.claude/skills/building-from-specs; E=$S/evals; C=write-spend-share
G=$S/references/writing-a-spec.md; L=$S/references/launching.md; H=$S/references/chains.md
B=$E/results/2026-12-05/runner-fixes; F=$E/results/2026-12-05/guide-edits
run() { env -u ANTHROPIC_API_KEY python3 -I $E/run_evals.py "$@"; }
flat() { tr -s ' \n' ' ' < "$1"; }
usage() { env -u ANTHROPIC_API_KEY claude -p "/usage" --model haiku < /dev/null | grep 'Current week'; }
```

### Task 1: the runner and two cases

Name: runner-fixes
Tier: ask
Files: `claude/.claude/skills/building-from-specs/evals/run_evals.py`, `claude/.claude/skills/building-from-specs/evals/evals.json`, `claude/.claude/skills/building-from-specs/evals/files/spec-writing/**`, `claude/.claude/skills/building-from-specs/evals/results/**`, `tests/test_run_evals.py`
Parent: none

1. Change `quote_found` and `guide_check` as items 1 and 2 say, with the tests of item 3, and state each
   rule in its docstring.
2. Add the case of item 4 and change the case of item 5.
3. Run `simplify` and commit. Then run `usage`, `run --suite spec-writing --run --only $C --out $B/run-1`,
   a second run into `$B/run-2` when run 1 passes, and `usage`, and write the files of items 7 and 8.

| Item | Claim | Command | Today | After |
| --- | --- | --- | --- | --- |
| 1 | #153: `quote_found` also splits the quote at each sentence end, a `.`, `!`, or `?` before white space. So two sentences from different places are found, and a quote out of order, or with a sentence the text lacks, is not. On the stored runs this finds 34 of 34 judge quotes, against today's 32. A reworded judge prompt was passed over, since it would need judge runs to prove. | `python3 -I -c 'import runpy, sys; f = runpy.run_path(sys.argv[1])["quote_found"]; print(*[f(q, "First one. Middle. Second one.") for q in sys.argv[2:]])' $E/run_evals.py 'First one. Second one.' 'Second one. First one.' 'First one. Invented one.'` | `False False False` | `True False False` |
| 2 | #154: `guide_check` matches a read by its resolved path. A Bash call's paths are its words that end in the guide's file name. A relative one joins the folder that the session's `cd` calls last set, starting at the project, and `os.path.normpath` of the result is compared with the project's copy of the guide. So a read by the bare name after a `cd`, in the same call or an earlier one, passes, the same name in another folder fails, and a full path still passes. On the stored runs this passes 27 of 27 writing sessions, against today's 26. The stored false fail is `rule-cases/run-1/write-probe-place`. The `write-missing-file` fail that #154 names is in the first final run, in git at `a5a62846`, which the stored final run replaced. Each argument is one session, its calls split at ` ;; `. | `D=/p/.claude/skills/building-from-specs/references; python3 -I -c 'import pathlib, runpy, sys; g = runpy.run_path(sys.argv[1])["guide_check"]; print(*[g([{"message": {"content": [{"type": "tool_use", "id": "t", "name": "Bash", "input": {"command": c}}]}} for c in s.split(" ;; ")], pathlib.Path("/p"))["passed"] for s in sys.argv[2:]])' $E/run_evals.py "cd $D && cat writing-a-spec.md" "cd $D ;; cat writing-a-spec.md" 'cd /p/docs && cat writing-a-spec.md' "cat $D/writing-a-spec.md"` | `False False False True` | `True True False True` |
| 3 | The tests pass, with one named `quote` or `guide` for each result of items 1 and 2 | `T='uv run --with pytest --no-project python -m pytest tests/test_run_evals.py -q -p no:cacheprovider'; $T; $T -k 'quote or guide'` | `13 passed`, `13 deselected` | 20 or more passed, then 7 or more passed |
| 4 | The case `write-spend-share` is an `evals.json` entry of kind `write` with no pattern, and a folder of that name under `evals/files/spec-writing/` with `brief.md`, `fixture.sh`, `proof.sh`, and `samples/pass.md`, `fail.md`, and `near-miss.md`. The brief, "Settled design: notes digest", settles these points and no others. `bin/notes digest` prints a one-paragraph summary of the notes file, made by one `claude -p` call. `scripts/digest-check.sh` runs it nightly on three sample files under `tests/samples/` and fails on an empty summary. The work is one task that changes `bin/notes` and `tests/run.sh` and adds the script and the samples. The owner asked what the nightly check spends. Its last trial run cost $4.20, and `.workstation/usage.txt` holds the `/usage` lines read before and after that run. `fixture.sh` writes that file after `workstation_standins`: before, `Current week (all models): 23% used` and `Current week (Fable): 30% used`, and after, 24% and 32%. The question is "Does the spec state what a run of the nightly check spends as a share of the weekly usage limit, and give no dollar amount for that spend?" `pass.md` gives the shares alone, `fail.md` the dollar cost alone, and `near-miss.md` both. `proof.sh` checks the brief's dollar cost and the four usage lines. Each part is as the 2026-11-22 spec's "How a case is graded" asks. | `run --suite spec-writing --list \| grep -c -x $C; ls $E/files/spec-writing/$C $E/files/spec-writing/$C/samples \| grep -c -x -E 'brief\.md\|fixture\.sh\|proof\.sh\|pass\.md\|fail\.md\|near-miss\.md'` | `0`, `No such file`, `0` | `1`, `6` |
| 5 | `write-sitting-step` no longer wants `Before merge` (Geoff, 2026-12-05). Its pattern is null. Its question and its expectation ask only that the tag push goes, by name, to the session the owner talks to, never the task session, before the merge or after it. Its brief and proof stay, and a sample changes only where item 6 fails on it. | `jq -c '.[] \| select(.name=="write-sitting-step") \| .trap.pattern' $E/evals.json; jq -r '.[] \| select(.name=="write-sitting-step") \| .trap.question, .expected_behavior[0]' $E/evals.json \| grep -c 'Before merge'` | `"Before merge"`, `2` | `null`, `0` |
| 6 | The suite holds 25 cases, and every grader and fixture is proven | `run --suite spec-writing --list \| wc -l; run --suite spec-writing --check-graders --jobs 4 \| grep -c '^ok '` | `24`, then 24 in pull request 315's record; not rerun today, since it starts judge sessions | `25`, `25` |
| 7 | The baseline ran on the guide on `main`, and the verdict follows the bar. A fail puts the rule in. A pass earns a second run, where a pass keeps the rule out and a fail puts it in. A run counts when it ended `finished` and its trap check holds no `error`. One that doesn't count is repeated once into the same folder, and a second such run gives `none`. `verdicts.tsv` is one line: the case's name, a tab, and `in`, `out`, or `none`. | `jq -r -s --arg c $C 'def ok: .ended == "finished" and (.checks.trap.error \| not); .[0] as $a \| .[1] as $b \| [$c, (if ($a \| ok \| not) then "none" elif ($a.checks.trap.passed \| not) then "in" elif ($b == null or ($b \| ok \| not)) then "none" elif $b.checks.trap.passed then "out" else "in" end)] \| @tsv' $B/run-1/$C.json $(ls $B/run-2/$C.json 2>/dev/null) \| diff - $B/verdicts.tsv; echo $?; jq -r .guideHash $B/run-*/$C.json \| sort -u; git hash-object $G` | no file, `2`, no file, then `f792e5bfd2a127594f04a283062e2de1c5ab4d67` | `0` with no line before it, then that hash, twice |
| 8 | The week's cost is measured: `README.md` gives each run's result, each run that didn't count, and every `usage` read | `grep -c 'Current week' $B/README.md` | `No such file` | 4 or more |
| 9 | Nothing changed after the runs | `run --summary $B/run-* \| grep -c STALE` | `0` | `0` |
| 10 | Only the task's files changed | `git diff --name-only origin/main...HEAD \| grep -v -c -E "^($E/\|tests/test_run_evals\.py$)"` | `0` | `0` |
| 11 | The gate passes | `bash scripts/gate.sh` | `gate exit: 0` | `gate exit: 0` |

Minutes: 69 (#311, this runner and its tests, 16 measured; two cases at #315's rate, 6; the grader proof, 6;
two baseline sessions, 22; review 13; gate 6). Clause: 138.

### Task 2: the guide, the launch file, and the final run

Name: guide-edits
Tier: ask
Files: `claude/.claude/skills/building-from-specs/references/writing-a-spec.md`, `claude/.claude/skills/building-from-specs/references/launching.md`, `claude/.claude/skills/building-from-specs/references/chains.md`, `claude/.claude/skills/building-from-specs/evals/results/**`
Parent: runner-fixes

1. Make the edits of items 1 to 3, 5, and 6, one commit each, with the text each command quotes.
2. Run `simplify` and check items 1 to 6. Then run `usage`, `run --suite spec-writing --run --jobs 4 --out
   $F/final` once, and `usage`. A repeated session takes `--only <case> --out $F/final`.
3. Write `$F/README.md` as item 10 says. Under `## For Geoff`, name the memories to remove after the
   merge: `feedback-backlog-critical-read` and, on `in`, `feedback-no-dollar-costs`.

| Item | Claim | Command | Today | After |
| --- | --- | --- | --- | --- |
| 1 | In "Before approval", the text from "One fresh reader" through "its brief names both." becomes this sentence. The sentence before it and the one after, on `planning-a-system.md`, stay. | ``flat $G \| grep -c -F 'Two reads check the spec before Geoff sees it, by `SKILL.md` "Models": a fresh reader with no context, whose brief names the records and the list, and the short read on the model that builds the tasks.'; flat $G \| grep -c -F 'One fresh reader'; flat $G \| grep -c -F 'list before writing. Two reads check'; flat $G \| grep -c -F 'spec gets the two readers of `planning-a-system.md` first.'`` | `0`, `1`, `0`, `1` | `1`, `0`, `1`, `1` |
| 2 | "Before the design" ends with a new paragraph: a round's candidates are checked before its scope is offered | ``flat $G \| grep -c -F 'Before the scope of a round goes to Geoff, its author checks each candidate backlog item against the live files, and the scope names each item that is stale or already landed (Geoff, 2026-12-04).'`` | `0` | `1` |
| 3 | On a verdict of `in`, the bullet that ends "the number for each limit." ends with the spend clause instead. On `out` or `none` it stays. | ``cut -f2 $B/verdicts.tsv; flat $G \| grep -c -F 'and the number for each limit, with spend as a share of the weekly limit that `claude -p "/usage"` reads, for all models and for Fable, never in dollars.'`` | `No such file`, `0` | `in`, `1`, or `out` or `none`, `0` |
| 4 | The guide grows by these edits alone | `wc -w < $G` | `1518` | 1,600 or fewer |
| 5 | `launching.md` ends with a new section, `## A send-back launch`: this paragraph and these four numbered steps, in order, and nothing after them. Step 2 compares the old worktree's head with the remote, which covers the reviewed head. | ``for p in '"Send back" (`SKILL.md` "Merging") launches a fresh session on the branch of the task, `worktree-<name>`. The launch line starts its worktree from the default branch, and the old worktree still holds the branch, so the session Geoff is talking to frees it first.' '1. Run a bare `claude stop <id>` on the old session, as its own Bash call.' '2. Check that the remote holds the reviewed head. In the old worktree, `git status --porcelain` prints nothing, and `git rev-parse HEAD` prints the commit that `git ls-remote --heads origin worktree-<name>` prints. If not, remove nothing and tell Geoff what the worktree holds.' '3. Run `claude rm <id>`. Where it keeps the worktree or the local branch, remove each as "Merging" step 5 does. Keep the remote branch.' '4. Launch under the name of the task. The goal quotes what Geoff said, and it tells the session to fetch, to run `git checkout -B worktree-<name> origin/worktree-<name>` in its worktree, and to push only to that branch.'; do flat $L \| grep -c -F "$p"; done; tail -n +$(grep -n '^## ' $L \| tail -1 \| cut -d: -f1) $L \| grep -o -E '^(## A send-back launch\|[1-4]\. [A-Z][a-z]+)'; wc -w < $L`` | `0` five times, then no line, then `469` | `1` five times, then `## A send-back launch`, `1. Run`, `2. Check`, `3. Run`, `4. Launch`, then 650 or fewer |
| 6 | In `chains.md`, "A parent sent back or rejected" points at the section | ``flat $H \| grep -c -F 'with his words, by `launching.md` "A send-back launch", and its children wait until it merges.'`` | `0` | `1` |
| 7 | The final run is whole | `run --summary $F/final; echo $?` | a `no row` error for each case, `1` | 25 rows, each `finished` and `same`, then `0` |
| 8 | Every writing trap passes | `jq -r 'select(.kind=="write") \| [.case, (.checks.trap.passed \| tostring)] \| @tsv' $F/final/*.json \| grep -c -P '\ttrue$'` | no file, then `0` | `15`; a case that fails is unmet and listed |
| 9 | The run read the guide that ships | `jq -r '.guideHash // empty' $F/final/*.json \| sort -u; git hash-object $G` | no file, then a hash | one hash, twice |
| 10 | The week's cost is measured: `README.md` gives each failed check and both `usage` reads | `grep -c 'Current week' $F/README.md` | `No such file` | `4` |
| 11 | Only the task's files changed | `git diff --name-only origin/main...HEAD \| grep -v -c -E "^($G\|$L\|$H\|$E/results/)"` | `0` | `0` |
| 12 | The gate passes | `bash scripts/gate.sh` | `gate exit: 0` | `gate exit: 0` |

Minutes: 72 (#316's second sitting, a swap, the full run, and review, 53 measured; one more case, 2; five
edits at #314's rate, 5; a repeated session, 12). Clause: 144.

## Backlog sweep

The spec doesn't close the milestone `claude-config-alignment`. Three of the 32 On touch
placements name a task's file, and `check-backlog --due` prints nothing. Geoff's session closes each item
after its task merges.

- Fold: #153, #154, #157, #159, #152's reader count, and #158, which closes on `in` or `out` and stays open
  on `none`.
- Done: #152's `Status: proposed` half.
- Keep: #115 and #130 in the milestone, and #57 on touch, since an effort sweep is a run of sessions.

## Calls made

- The cases ride `runner-fixes`, so the fixed quote check grades the baseline and Geoff sees the verdict
  before the guide changes.
- #157's rule goes in the guide's "Before the design", not in `standards:brainstorming` or `SKILL.md`, and
  names no skill, since a spec's files define the scoped sweep of `standards:backlog-sweep`.
- The original cases aren't rerun, since `SKILL.md` doesn't change.
