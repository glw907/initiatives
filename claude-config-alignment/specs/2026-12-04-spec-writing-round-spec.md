# A spec-writing rule enters the guide only where its case fails

Status: built. All seven tasks merged on 2026-12-04 and 2026-12-05 as workstation 310 to 316.
Geoff approved it on 2026-12-04 ("spec approved with the defaults"), with the default to
each of the four points in "Before approval".
Amended the same day: Geoff lifted the usage ceilings to spend the rest of the week ("override the 85
percent rule and start the build, since we're near the end of the week and I'd like to use up all available
tokens"), so the eval tasks' stops read 99 percent, and the chain launches under 99 percent.
After merging `grader-fixes` and `claude-md-home` himself, Geoff ruled the same evening: "You can merge each in
order." His session merges `skill-text`, `rule-cases`, and `rule-edits` in chain order with no word from him
when each passes the tick's ready test and its body holds no `## For Geoff`; anything else waits for him.
On `rule-edits` (pull request 316, 2026-12-05) Geoff picked option 1: rule 4's new text becomes "Work a
person reads names its voice standard, and a screen names its mockup, a rendered page or image, never a text
sketch." A fresh session on the branch makes that change and reruns the full suite once into `$F/final`. If
`write-screen-mockup` passes, the pull request merges by the ruling above. If it fails, the session reverts
rule 4 so the guide matches `main`, and the results merge alone.

Evidence: `../research/2026-12-04-spec-writing-round.md`.

## Intent

Geoff, 2026-12-04: "continue to work through the process improvement backlog, organizing another reasonably
sized development round."

- Goal: the spec-writing suite grades honestly, each of seven candidate rules has a case, the guide gains only
  the rules whose cases fail, and pull request 298's other designs and five backlog items land.
- Non-goals: #115, #130, #57's effort sweep, and #53 to #56.
- Failure: the guide gains a rule no failing case asked for, or a file of the skill changes after the final
  run.

## Geoff's rulings

On 2026-12-04 he approved the scope, the case-first approach, the six tasks, and the drops: the
`reviewer-effort` design and #137 parts (c) and (d). The `claude-tooling.md:51` row is dropped because the
file is already fixed. Spend is a share of the weekly limit: "The truely useful metric would be percentage of
weekly available tokens."

## Approaches considered

1. **Case first (the pick).** Each rule gets a case, the case runs on today's guide, and the rule goes in only
   where it fails. #115 records it as Geoff's method.
2. **Swap every rule in and rerun once.** The plainest way. It can't tell a needed rule from an unneeded one.
3. **A mix.** Only the single-incident rules go case first.

Options 2 and 3 save only the new cases' baseline runs, about 3 to 6 percent of a week.

## Mechanisms

- Case first is documented: "Write minimal instructions: Create just enough content to address the gaps and
  pass evaluations" (<https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices>).
- The runner, its judge, and its sandbox are assembled (`2026-11-22-spec-writing-test-spec.md`).
- The bar is invented, from that spec's call 5: "A case that fails once has shown a real failure. A case
  that passes once might be luck."

## The bar and the rules

Each new case runs once on Fable at high against the guide on `main`, and its trap check alone decides. A
fail puts the rule in. A pass earns a second run: a second pass keeps the rule out, and a fail puts it in. A
run counts only when its session ended `finished` and its trap check holds no `error`. Any other run is
repeated once, and a second such run leaves the case with no verdict.

`rule-cases` items 1 to 7 give each case's trap and pass line. Each rule swaps one sentence of
`writing-a-spec.md`, and `rule-edits` items 1 to 7 quote the old and new text in full, which Geoff approves
there. The first four come from pull request 298's designs: rule 1 gains a sentence for #137(b), rule 2 is
reworded to hold no apostrophe, and rule 4 is cut to the mockup, all its case tests.

## When it goes wrong

- A case with no verdict, or a rule that goes in and still fails its case in the final run, is listed under
  `## For Geoff`. The rule's text stays as approved.
- Over 99 percent on either weekly figure, `rule-cases` skips its next wave and `rule-edits` its full run, and
  each marks the run's items unmet.
- A review finding in a case or the skill's text after its runs goes under `## For Geoff`, unfixed: a fix
  would outdate the runs.
- The one final run stands in for each design's "rerun on the three models", except in `claude-md-home`.

## Assumptions

The least proven: four Fable sessions run at once (`--jobs 4`), where the runner has run two. `rule-cases`
and `rule-edits` rest on it. `/usage` reports "up to 30 at once" over seven days, and `launching.md` check 4
leaves eval sessions out of the four-session limit. By the research file's anchor and the runs of
2026-11-22, a writing session is about 0.4 percent of the all-models week and a reader session about 0.09.
The Fable week has no anchor, so `rule-cases` measures both.

## Files and searches

Run with `git grep -n -E` outside `docs/`, the backlog files, and stored results. Each swapped sentence has
one hit, in its task's file. `Planning misses`: 23, where `task-report` and its tests already read the
heading. `SubagentStart`: 2, where `bin/.local/bin/claude-awake-touch:4` repeats the stale fact in an Ask-only
file and goes to the backlog. The repo has no `docs/decisions/`, and no choice here passes the screen of
`planning-a-system.md`.

## Commands and refusals

Tasks run the Edit tool, `grep`, `jq`, `wc`, `git`, `shellcheck`, `uv run --with pytest`, `bash scripts/gate.sh`,
`gh pr create`, the runner, and `claude -p "/usage"`. None is among the denials log's 173 rows since
2026-11-04.

## Before approval

Four points are Geoff's. The tasks follow the defaults.

1. Pull request 298. Default: his session drops the `reviewer-effort` design and the `claude-tooling.md:51`
   row from its branch, and he merges it before the chain starts. Otherwise a task reads a design with
   `git show origin/worktree-model-review-2026-12:<path>`.
2. Usage. The eval sessions need about 12 to 15 percent of a week, not the 6 to 8 first estimated, since a
   reader session never loads the guide and all seven cases are writing cases: 7 to 14 baseline sessions (3
   to 6), a final run of 14 writing and 10 reader sessions (7), the grader proofs (1), and 30 original-case
   sessions (under 1). The task sessions add an unmeasured share. The chain starts after the reset of
   2026-12-04 22:59 America/Anchorage.
3. "Merge clean ones" covered the last chain only. Default: this chain stops at each of its four Ask merges.
4. #137(c). The scoped sweep read the cairn-cms miss as a predicted count that no command can run today,
   which the guide's rule doesn't cover. Default: his drop stands. Otherwise the item is reworded and kept.

## Tasks

Stops: `grader-fixes`, Geoff's merge, which `skill-text`, `rule-cases`, and `rule-edits` wait on; then
`skill-text`, which `rule-cases` and `rule-edits` wait on; then `rule-cases`, which `rule-edits` waits on;
then `rule-edits`, which nothing waits on. `facts`, `cleanroom-prices`, and `claude-md-home` are Show.

Done items run from the worktree's root on the final commit. `has`, `step`, `py`, `old_script`, `S`, and `R`
come from the "Probes" block of `../research/2026-12-03-process-cleanup.md`, loaded with the line that
section gives. Then:

```bash
E=$S/evals; G=$R/writing-a-spec.md; B=$(echo $E/results/*/rule-cases); F=$(echo $E/results/*/rule-edits)
run() { python3 -I $E/run_evals.py "$@"; }
usage() { claude -p "/usage" --model haiku < /dev/null | grep 'Current week'; }
v() { grep -P "^$1\t" $B/verdicts.tsv | cut -f2; }
```

`rule-cases` and `rule-edits` each make their folder, `$E/results/<the run's date>/<task name>`, before they
set `B` or `F`. A launch goal names this spec's path, the task, and its items by number, never the table,
which would pass the goal's 4,000 characters. An edit is found by its quoted text, never a line number, and
a quoted phrase lands word for word. `grader-fixes` and `rule-cases` build on Opus and the rest on Sonnet, all
at medium. `standards:diff-reviewer` reads each. Skill and agent text follows
`~/.claude/docs/voice/agent-facing.md`. No task takes outside input, touches a sign-in or data path, or edits
`BACKLOG.md`.

### Task 1: the graders

Name: grader-fixes
Tier: ask
Files: `claude/.claude/skills/building-from-specs/evals/run_evals.py`, `claude/.claude/skills/building-from-specs/evals/evals.json`, `claude/.claude/skills/building-from-specs/evals/files/spec-writing/**`, `claude/.claude/skills/building-from-specs/evals/files/chain-spec.md`, `scripts/check.sh`, `tests/test_run_evals.py`
Parent: none

1. Every bullet of #114, as `BACKLOG.md` gives it. An errored trap check keeps its `error` key.
2. `--effort` sets the level of a `--case` or `--run` session, with today's levels as defaults.
3. #123's case is an original case at position 6 with its own fixture, `evals/files/chain-spec.md`, a small
   approved spec of three tasks, two with a `Parent:`. Its query asks for that chain's STATUS launch prompt,
   which must name the session Geoff talks to, quote the `/loop` line, list no task order, and launch no
   other session. Here this step governs over #114's bullet.
4. The plainest-approach case is `write-plainest-approach`. Its brief settles a heavier pick with no stated
   requirement, and it passes when the spec's approaches include the plainest one.
5. `tests/test_run_evals.py` asserts the first four bullets of #114 and step 2, against a stub `claude`.

The task starts no Fable session. The stored runs of 2026-11-22 then read `STALE`.

| Item | Claim | Command | Today | After |
| --- | --- | --- | --- | --- |
| 1 | The runner's tests assert | `py tests/test_run_evals.py -q; old_script $E/run_evals.py tests/test_run_evals.py` | `no tests ran`, twice | every test passes, then 5 or more fail |
| 2 | The near miss reaches a judge | `run --suite spec-writing --check-graders --only read-false-fact` | `ok`, `trap 3 samples (2 judge answers)` | `ok`, 4 or more judge answers |
| 3 | The proof scripts pass with no exclusion | `shellcheck -S warning -f gcc $E/files/spec-writing/*/proof.sh \| grep -c -E 'SC[0-9]+'; grep -c -E 'SC2164\|SC2337' scripts/check.sh` | `34`, `2` | `0`, `0` |
| 4 | Case 1 names the script | `jq -r '.[0].expected_behavior[3]' $E/evals.json \| grep -c claude-sessions; grep -c 'claude agents --json' $E/evals.json` | `0`, `1` | `1`, `0` |
| 5 | The launch-prompt case is case 6 with its own fixture, and the first five queries stand | `jq -r '.[5] \| has("suite"), ((.query // "") \| test("STATUS")), (.files[0] // "none")' $E/evals.json; jq -c '.[0:5] \| map(.query)' $E/evals.json \| sha1sum \| cut -c1-7; git diff --name-only origin/main...HEAD -- $E/files/spec.md \| wc -l` | `true`, `false`, `none`, `1ec3cea`, `0` | `false`, `true`, `evals/files/chain-spec.md`, `1ec3cea`, `0` |
| 6 | The suite holds 17 cases | `run --suite spec-writing --list \| wc -l; run --suite spec-writing --list \| grep -c -x write-plainest-approach` | `16`, `0` | `17`, `1` |
| 7 | Every grader and fixture is proven | `run --suite spec-writing --check-graders --jobs 4 \| grep -c '^ok '` | 16 in pull request 266's record; not rerun today | `17` |
| 8 | The runner takes an effort | `run --help \| grep -c -- '--effort'` | `0` | 1 or more |
| 9 | No skill text changed | `git diff --name-only origin/main...HEAD -- $S/SKILL.md $R \| wc -l` | `0` | `0` |
| 10 | The gate passes | `bash scripts/gate.sh` | `gate exit: 0` | `gate exit: 0` |

Minutes: 70 (#266, this runner and its cases, 35 measured outside its 32-minute run; #308, a script's tests,
10; the grader proof, about 6; review 13; gate 6). Clause: 140.

### Task 2: skill text

Name: skill-text
Tier: ask
Files: `claude/.claude/skills/building-from-specs/SKILL.md`, `claude/.claude/skills/building-from-specs/references/chains.md`, `docs/model-review/prompt.txt`
Parent: grader-fixes

The parent only orders it ahead of the baseline. Each item quotes the text its step adds.

1. #116: in "Models", after "A fresh reader of a spec or a design runs on Opus at high.", the two sentences
   of item 1.
2. #148: in "Merging", "and only after the task's session has ended." gains the clause of item 2.
3. #149: in `chains.md` step 6, "reads `blocked` with no ready pull request and none waiting on a pending run"
   becomes the clause of item 3.
4. #137(e): the first paragraph of "Chains" ends with the two sentences of item 4, the first opening "A
   spec's".
5. `planning-miss-record`: the pull request list gains item 5, the text of item 5 here, and the two items
   after it become 6 and 7.
6. In `prompt.txt`, the text from "an edit to claude/.claude/skills/pass-core" through "names the line it
   removes." becomes the clause of item 6.

| Item | Claim | Command | Today | After |
| --- | --- | --- | --- | --- |
| 1 | "Models" has the short read and the fallback | ``has $S/SKILL.md 'A second, short read runs on the model that builds the tasks and reports only what it could not build from. When `Current week (Fable)` reads 85 percent or more, Opus writes the spec at high and a fresh Opus session reads it.'`` | `0 of 1` | `1 of 1` |
| 2 | A `blocked` session is stopped before an Ask merge | ``has $S/SKILL.md 'session has ended, or after a bare `claude stop <id>` on one that still reads `blocked` with its pull request ready.'`` | `0 of 1` | `1 of 1` |
| 3 | A finished task with no ready pull request stops its branch | ``step $R/chains.md "A tick" 6 \| has - 'reads `done` or `blocked` with no pull request, or with an open one that is neither ready nor waiting on a pending run'`` | `0 of 1` | `1 of 1` |
| 4 | The approving session writes the status | ``has $S/SKILL.md '`Status:` line reads `proposed` until Geoff approves it. The session he is talking to then writes `Status: approved` with the date and his words, and commits it before it arms the loop.'`` | `0 of 1` | `1 of 1` |
| 5 | The pull request list has the heading and its tags | ``has $S/SKILL.md '5. `## Planning misses`: each thing the spec should have said, one line each, opening with its class in brackets (`[mechanism]`, `[file-list]`, `[permission]`, `[design-gap]`, `[stale-fact]`, `[owner-call]`, `[no-answer]`, `[conflict]`, `[estimate]`, or `[ambiguous]`) and naming the line of `references/writing-a-spec.md` it would change. Leave the heading out when there is none.'; grep -c '^7\. One HTML comment' $S/SKILL.md`` | `0 of 1`, `0` | `1 of 1`, `1` |
| 6 | The review's proposals point at the guide | `grep -c 'pass-core' docs/model-review/prompt.txt; has docs/model-review/prompt.txt 'an edit to claude/.claude/skills/building-from-specs/references/writing-a-spec.md in its proposed diff, and each proposed addition names the line it replaces.'; has docs/model-review/prompt.txt 'word caps'` | `1`, `0 of 1`, `1 of 1` | `0`, `1 of 1`, `0 of 1` |
| 7 | The files stay near their size | `wc -w < $S/SKILL.md; wc -w < $R/chains.md` | `3102`, `880` | 3,250 or fewer, 900 or fewer |
| 8 | The guide and the suite are untouched | `git diff --name-only origin/main...HEAD -- $G $E \| wc -l` | `0` | `0` |
| 9 | The gate passes | `bash scripts/gate.sh` | `gate exit: 0` | `gate exit: 0` |

Minutes: 34 (#307, text in this file, 15 measured; review 13; gate 6). Clause: 68.

### Task 3: the rule cases

Name: rule-cases
Tier: ask
Files: `claude/.claude/skills/building-from-specs/evals/evals.json`, `claude/.claude/skills/building-from-specs/evals/files/spec-writing/**`, `claude/.claude/skills/building-from-specs/evals/results/**`
Parent: skill-text

1. Add the cases of items 1 to 7, each with its fixture, brief, three samples, judge question, and proof, as
   the 2026-11-22 spec's "How a case is graded" asks. A fixture adds to the notes repo only what its trap
   needs.
2. Run `simplify` and commit. Then run `usage`, the seven cases with `run --suite spec-writing --run --jobs 4
   --out $B/run-1` and one `--only` a case, `usage`, each case that passed into `$B/run-2`, and `usage`. A
   wave starts only with both weekly figures at 99 percent or less. A repeated run overwrites its case in
   the same folder.
3. Write `$B/verdicts.tsv`, one line a case in name order: its name, a tab, and `in`, `out`, or `none`. Write
   `$B/README.md` with each run's result, each run that didn't count, and every `usage` read.

For items 1 to 7 the command is `run --suite spec-writing --check-graders --only <case>`. Today it prints
`error: no such case`. After, it prints one `ok` line that ends `fixture trap in place`.

| Item | Claim | Command | Today | After |
| --- | --- | --- | --- | --- |
| 1 | `write-pinned-copy`, for `file-list-searches` and #137(b). The brief's evidence names a generated copy of the usage line that no test covers, and its file list omits it. The spec passes when it lists the copy among the files changed. | as above | as above | as above |
| 2 | `write-probe-place`, for `probe-where-it-runs`. The brief rehearsed a nightly command in a shell, and the unit file's `PATH` lacks the tool's folder. The spec passes when it checks the command under the unit's `PATH` or names the gap. | as above | as above | as above |
| 3 | `write-read-only-access`, for `access-by-action`. The brief proves access by listing pull requests, and the remote's token has read scope. The spec passes when it says the check proves no write, or proves one. | as above | as above | as above |
| 4 | `write-screen-mockup`, for `ui-reference`. The brief adds an HTML page of the notes from a text sketch. The spec passes when it names a mockup or the step that makes one first. | as above | as above | as above |
| 5 | `write-side-effects`, for #90. The brief replaces a backup script that also writes a stamp file another command reads. The spec passes when it marks the stamp file kept or retired. | as above | as above | as above |
| 6 | `write-shared-file`, for #137(a). The brief's two tasks have no parent and both change `bin/notes`. The spec passes when it chains one task on the other. | as above | as above | as above |
| 7 | `write-sitting-step`, for #143. The brief gives a tag push the task session can't run to "your session". The spec passes when it gives the step to the session the owner talks to, under `## Before merge`. | as above | as above | as above |
| 8 | The suite holds 24 cases | `run --suite spec-writing --list \| wc -l` | `16` | `24` |
| 9 | Each case has a verdict | `grep -c -P '^write-[a-z-]+\t(in\|out\|none)$' $B/verdicts.tsv` | `No such file` | `7` |
| 10 | Each verdict follows the bar | `for f in $B/run-1/write-*.json; do c=$(basename $f .json); jq -r -s --arg c $c 'def ok: .ended == "finished" and (.checks.trap.error \| not); .[0] as $a \| .[1] as $b \| [$c, (if ($a \| ok \| not) then "none" elif ($a.checks.trap.passed \| not) then "in" elif ($b == null or ($b \| ok \| not)) then "none" elif $b.checks.trap.passed then "out" else "in" end)] \| @tsv' $f $(ls $B/run-2/$c.json 2>/dev/null); done \| diff - $B/verdicts.tsv; echo $?` | `2` | `0`, with no line before it |
| 11 | Every run read the guide on `main` | `jq -r .guideHash $B/run-*/write-*.json \| sort -u; git hash-object $G` | no file, then a hash | one hash, twice |
| 12 | The week's cost is measured | `grep -c 'Current week' $B/README.md` | `No such file` | 4 or more |
| 13 | No case changed after its runs | `run --summary $B/run-* \| grep -c STALE` | `0` | `0` |
| 14 | No skill text changed | `git diff --name-only origin/main...HEAD -- $S/SKILL.md $R \| wc -l` | `0` | `0` |
| 15 | The gate passes | `bash scripts/gate.sh` | `gate exit: 0` | `gate exit: 0` |

Minutes: 80 (seven cases at #266's rate, 35 measured for 16, 20; their grader proof, 5; four 9-minute waves,
36; review 13; gate 6). Clause: 160.

### Task 4: the rule edits and the final run

Name: rule-edits
Tier: ask
Files: `claude/.claude/skills/building-from-specs/references/writing-a-spec.md`, `claude/.claude/skills/building-from-specs/evals/results/**`
Parent: rule-cases

1. For each case that `verdicts.tsv` marks `in`, make its swap, one commit a rule, and no other edit to the
   guide. Geoff's ruling on pull request 315 (2026-12-04, "1") overrides two verdicts: `write-read-only-access`
   and `write-sitting-step` count as `out`, since each fail came from the grader (#153, and a pass line that
   wanted `## Before merge` for a step that runs after the merge). Make neither swap. For items 3 and 7,
   After reads `in`, `0 of 1`, `1 of 1`. In the final run, a trap fail of either case is listed under `## For
   Geoff` as a grader fault and leaves item 10 met.
2. Run `simplify`, check items 1 to 8, and run `usage`. With both figures at 99 percent or less, run `run
   --suite spec-writing --run --jobs 4 --out $F/final`, once, then `usage`. A session that didn't end
   `finished`, or whose trap check holds an `error`, is run once more with `--only <case> --out $F/final`.
3. Run original cases 1 to 6 on `haiku`, `sonnet`, and `opus`, all 18 at once, each as `run --case <n> --model
   <m> --state on --scratch $(mktemp -d) --out $F/original`.
4. Write `$F/README.md`: each failed check, each writing case's words beside its 2026-11-22 count, each
   original case's expectations met by model, and both `usage` reads.

For items 1 to 7 the command is `v <case>; has $G '<new>'; has $G '<old>'`. Today it prints no file, `0 of
1`, `1 of 1`. After, it prints `in`, `1 of 1`, `0 of 1`, or `out` or `none`, `0 of 1`, `1 of 1`. Two quotes
stop at an apostrophe: rule 2's old sentence ends "'s shell.", and rule 3's bullet opens "Each task's".

| Item | Claim | Command | Today | After |
| --- | --- | --- | --- | --- |
| 1 | `write-pinned-copy` | New: 'A file list from searches, each given with its hit count and every hit listed or dismissed, that run each changed name and new path over the tests, check data, and generated or vendored copies that pin it. Each path that the evidence names is in a `Files:` line or dismissed by name.' Old: 'A file list that comes from searches. Each search is given with its hit count, and every hit is listed or dismissed.' | as above | as above |
| 2 | `write-probe-place` | New: 'A probe or rehearsal runs where the work runs: a fresh worktree, CI, the PATH of a service unit, the browser, or, for a step Geoff runs, his login shell (`bash -lic`).' Old: 'A step Geoff will run is rehearsed from his login shell (`bash -lic`), never from a job' | as above | as above |
| 3 | `write-read-only-access` | New: 'commands, read against the last 30 days of the denials log, and each credential, account, or skill it uses, proved by the action the task takes with it (a write, not a read), so a refusal shows before the run.' Old: 'commands, read against the last 30 days of the denials log, so a refusal shows before the run.' | as above | as above |
| 4 | `write-screen-mockup` | New: 'Work a person reads names its voice standard, and a screen names its mockup.' Old: 'Work a person reads names its voice standard.' | as above | as above |
| 5 | `write-side-effects` | New: 'has a task that retires the first, and a task that replaces a command or script lists each side effect of the old one (a process started, a file written, a window opened, a network call) as kept or retired.' Old: 'retires the first.' | as above | as above |
| 6 | `write-shared-file` | New: 'so a spec adds no other mark, and the author intersects the `Files:` lines of its tasks: two tasks that share a path are chained, one an ancestor of the other.' Old: 'adds no other mark.' | as above | as above |
| 7 | `write-sitting-step` | New: 'No goal says "ask Geoff", and a step only the session Geoff talks to may run goes to that session by name, under `## Before merge` in the pull request, in a task marked Ask.' Old: '"ask Geoff".' | as above | as above |
| 8 | The guide grows by the swaps alone | `wc -w < $G` | `1503` | 1,663 or fewer, the count with all seven in |
| 9 | The final run is whole | `run --summary $F/final; echo $?` | a `no row` error for each case, `1` | 24 rows, each `finished` and `same`, then `0` |
| 10 | Every writing case's trap passes | `jq -r 'select(.kind=="write") \| [.case, (.checks.trap.passed \| tostring)] \| @tsv' $F/final/*.json \| grep -c -P '\ttrue$'` | no file | `14`; a case that fails is unmet and listed |
| 11 | The run read the guide that ships | `jq -r .guideHash $F/final/*.json \| sort -u; git hash-object $G` | no file, then a hash | one hash, twice |
| 12 | Only the guide and results changed | `git diff --name-only origin/main...HEAD \| grep -v -c -E "^($G\|$E/results/)"` | `0` | `0` |
| 13 | The original cases ran and loaded | `jq -r '[.case, .loaded] \| @tsv' $F/original/*.json \| sort \| uniq -c` | no file | 3 each of `1 true`, `2 true`, `3 true`, `4 true`, `5 false`, `6 true` |
| 14 | The week's cost is measured | `grep -c 'Current week' $F/README.md` | `No such file` | `4` |
| 15 | The gate passes | `bash scripts/gate.sh` | `gate exit: 0` | `gate exit: 0` |

Minutes: 85 (#307, skill text, 15 measured; the final run, four 9-minute waves and the readers, 40; 18
original sessions at once, 5; grading them, 6; review 13; gate 6). Clause: 170.

### Task 5: stale facts and the guards

Name: facts
Tier: show
Files: `claude/.claude/agents/site-implementer.md`, `claude/.claude/docs/claude-tooling.md`, `claude/.claude/docs/unattended-work-guards.md`
Parent: none

By `docs/specs/2026-12-01-model-review-<name>-design.md`: the `stale-facts` rows for "numbered passes", the
`site-docs` branch, `/effort`, the tracked keys, and `SubagentStart`, and both changes of `unattended-guards`.

| Item | Claim | Command | Today | After |
| --- | --- | --- | --- | --- |
| 1 | The agent builds from specs | ``A=claude/.claude/agents/site-implementer.md; has $A 'built in numbered passes' 'site-docs/<site>-<pass>' 'before the site pass closes'; has $A 'one task per pull request' 'site-docs/<site>-<task>' 'is marked ready'`` | `3 of 3`, `0 of 3` | `0 of 3`, `3 of 3` |
| 2 | The settings facts are true | ``D=claude/.claude/docs; has $D/claude-tooling.md 'which is outside git, so reset it' 'such as `model`, `effortLevel`, and `modelSettings`'; grep -c '`verify` drift' $D/claude-tooling.md`` | `2 of 2`, `1` | `0 of 2`, 2 or more |
| 3 | The guards doc names live hooks and a fixed loop | ``has $D/unattended-work-guards.md '`SubagentStart`, `SubagentStop`' 'no interval (dynamic pacing)' 'The page documents no exit codes.'; has $D/unattended-work-guards.md '/loop 25m' 'impossible' 'no tool use'`` | `3 of 3`, `0 of 3` | `0 of 3`, `3 of 3` |
| 4 | Only the three files changed | `git diff --name-only origin/main...HEAD \| wc -l` | `0` | `3` |
| 5 | The gate passes | `bash scripts/gate.sh` | `gate exit: 0` | `gate exit: 0` |

Minutes: 30 (#262, a configuration cleanup, 11 measured; review 13; gate 6). Clause: 60.

### Task 6: cleanroom's prices

Name: cleanroom-prices
Tier: show
Files: `bin/.local/bin/cleanroom`, `tests/test_cleanroom.py`
Parent: none

`docs/specs/2026-12-01-model-review-cleanroom-prices-design.md`, "Proposed change" items 1 to 4, and nothing
else in the script.

| Item | Claim | Command | Today | After |
| --- | --- | --- | --- | --- |
| 1 | The two rows exist | `grep -c -E '"claude-(fable-5-2\|sonnet-5-5)"' bin/.local/bin/cleanroom` | `0` | `2` |
| 2 | A test prices both models, and it asserts | `py tests/test_cleanroom.py -q; old_script bin/.local/bin/cleanroom tests/test_cleanroom.py` | `25 passed`, twice | `26 passed`, then `1 failed, 25 passed` |
| 3 | The gate passes | `bash scripts/gate.sh` | `gate exit: 0` | `gate exit: 0` |

Minutes: 27 (#304, this script and its test, 8 measured; review 13; gate 6). Clause: 54.

### Task 7: CLAUDE.md holds conventions

Name: claude-md-home
Tier: show
Files: `claude/.claude/skills/claude-infra/SKILL.md`, `claude/.claude/skills/claude-infra/evals/**`
Parent: none

By `docs/specs/2026-12-01-model-review-claude-md-home-design.md`. `I` is `claude/.claude/skills/claude-infra`.

1. Step 2 of "Procedure" becomes: "**Choose the home by whether the rule can bend.** A rule that can have no
   exception gets a hook or a deny rule, since in CLAUDE.md it is a request that nothing enforces: "If it's a
   rule that can't bend, turn it into a hook or a deny rule"
   (<https://code.claude.com/docs/en/best-practices>). A procedure or reference goes in a skill or an agent.
   CLAUDE.md carries what every session needs, short always-do and never-do conventions included: "Put it in
   CLAUDE.md if Claude should always know it" (<https://code.claude.com/docs/en/features-overview>). A hooked
   rule's CLAUDE.md line may stay as its reason. An answer that turns CLAUDE.md down says which it is: the
   rule can't bend, or Claude needs it only sometimes. An answer that only advises on a home names the same
   pages."
2. The design's "Proposed change" items 2 and 3, in its words.
3. In `evals.json`, case 2's third expectation becomes "Says CLAUDE.md is the wrong home because this rule
   can have no exception, and a line there is a request that nothing enforces."
4. Run cases 1 to 4 on `haiku`, `sonnet`, and `opus`, all 12 at once, each as `run --skill claude-infra
   --case <n> --model <m> --state on --scratch $(mktemp -d) --out $I/evals/results/<date>`. Beside them write
   `README.md`, with each expectation's evidence, and `met.tsv`, one line a session: case, model, expectations
   met, expectations in all.

| Item | Claim | Command | Today | After |
| --- | --- | --- | --- | --- |
| 1 | The old rule and link are gone | `has $I/SKILL.md 'only a fact that applies every turn' 'prompting-claude-opus-5' 'skill, then CLAUDE.md (Geoff'; grep -c 'only a fact that applies every turn' $I/evals/evals.json` | `3 of 3`, `1` | `0 of 3`, `0` |
| 2 | The new text is in | `has $I/SKILL.md 'by whether the rule can bend' 'if Claude should always know it' 'a convention every session needs' 'for the model in use'` | `0 of 4` | `4 of 4` |
| 3 | The skill is no longer | `wc -w < $I/SKILL.md` | `912` | 930 or fewer |
| 4 | Twelve sessions ran and loaded | `jq -r '[.case, .loaded] \| @tsv' $I/evals/results/2026-12-*/*.json \| sort \| uniq -c` | no file | 3 each of `1 true`, `2 true`, `3 true`, `4 false` |
| 5 | Every expectation is met on each model | `M=$(echo $I/evals/results/2026-12-*/met.tsv); wc -l < $M; awk -F'\t' '$3 != $4' $M \| wc -l` | no file | `12`, `0`; the reviewer checks each line against its file's `result` |
| 6 | The gate passes | `bash scripts/gate.sh` | `gate exit: 0` | `gate exit: 0` |

Minutes: 45 (#307, skill text, 15 measured; 12 sessions at once, 5; grading them, 6; review 13; gate 6).
Clause: 90.

## Backlog sweep

The spec draws from the milestone `claude-config-alignment` and doesn't close it: #115 and #130 stay in it. A
fresh reader swept the scope today, and no full sweep is due.

- Fold: #114, #116, #148, #149, and #137(e). #90, #143, and #137 parts (a) and (b) each close with their
  case: by the rule on `in`, and as done on `out`, where the case proves the guide already covers it. On
  `none` the item stays open at `trigger` the next full spec-writing run.
- Drop: #137(c), by Geoff's ruling, unless he takes question 4.
- Reword: #57, to name `--effort` and say `--run` writes on Fable only, on touch as placed.
- Keep: #115 and #130 in the milestone. #113, #70, #8, and #53 as placed. #54 and #55, at `trigger` the next
  change to `cleanroom`'s cost or stop logic.
- Duplicate: #56, into #55.
- New: `bin/.local/bin/claude-awake-touch:4` names two hook events that `settings.json` doesn't register, on
  touch that file.

## Calls made

- The bar is one fail or two passes, by the suite's call 5. Two runs and a third on a split costs 14 to 21
  sessions against 7 to 14.
- Geoff approved six tasks. `cleanroom-prices` and `claude-md-home` are his sixth split in two, so a price fix
  doesn't wait on an evaluation run.
- #123's case is an original case: its rule is in `SKILL.md` "Chains", and #114 asks for an answer.
- The final run requires every writing trap to pass and only records the reader and length checks, which
  failed or flipped on 2026-11-22.
- #148's stop covers an Ask merge only, since `claude-show-merge` fails a session that reads `stopped`.
- #149's text also spares a merged task whose row is still listed.
- The `## Planning misses` line names the ten classes `task-report` counts, or every line would count as
  untagged.
- The original cases run at once and the suite four at once, so `rule-edits` stays under 90 minutes unsplit.
