# Pass 3, standards: reviews by class and two word caps

Initiative: workstation-refinement

Design: `../specs/2026-11-10-pass-3-process-design.md`, approved by Geoff in the Approval Queue on
2026-11-10 (item `20261110T203103-151901`, sha256 `685651f4…f803ab409`). This pass builds the
design's "Standards" line under "Files" and its "Reviews by class" table. Neither `### Decide:`
block touches this repo.

Estimate: 55 path minutes, the design's figure. The task figures below sum to 50. Path ceiling: 110
minutes of work, twice the design's figure.

Risk class: `runner` (skills, an agent, and a CI check). No task touches an `auth-data` path.

Executor: `standards-refinement-3`, `sonnet` at `medium`. Adapter: none; the standards repo has no
pass adapter and no gate script, so `pass-core` applies and the gate is the command list under
"Gate" below. Push target: `glw907/standards`. The conducting session launches it from
`/var/home/glw907/Projects/standards` with:

    claude --bg --model sonnet --effort medium --name standards-refinement-3 "$(cat /var/home/glw907/Projects/initiatives/.claude/worktrees/workstation-refinement/workstation-refinement/plans/2026-11-10-pass-3-standards-prompt.txt)"

It takes no `--add-dir`. The executor reads this plan, the design, and two files under
`~/.claude/docs` from outside its directory and writes none of them, and `survey-refinement-3` read
the same record from a Survey worktree with no `--add-dir` on 2026-11-10.

## Pre-flight

Reviewed: one `standards:plan-reviewer` read (`2026-11-10-pass-3-standards-review-mechanics.md`),
folded by the planning session. `claude-launch-guard` reads this line only inside this section. It
does not find a plan under `plans/` at all today (it looks under `docs/plans/`), so it passes this
launch without reading it.

Nothing here is Geoff's. The design's one `[you]` step (sign in again before 2026-11-14) is not
specific to this pass and does not hold its launch.

Permissions checked: every task writes files in the pass worktree under
`/var/home/glw907/Projects/standards/.claude/worktrees/refinement-3` and pushes one branch to
`glw907/standards`, which the launch prompt names. The auto-mode entry for skill and agent files
"inside a git worktree (paths under .claude/worktrees/) of ... any repo under
/var/home/glw907/Projects" covers the edits when Geoff approved the change, and the approved design
names each file. The same entry excludes hooks, settings, and permission rules, and no task touches
one. `.github/workflows/validate.yml` gains one step that runs a test; a refusal of that edit is
standing answer 4. No task reads a credential, writes a setting, or merges.

The conducting session checks before launch, each as its own command:

- This plan and its prompt are committed on branch `workstation-refinement`.
- From `/var/home/glw907/Projects/standards`: `git fetch origin`, the branch is `main`, `git status
  --porcelain` prints nothing, and `git rev-list --count HEAD..origin/main` prints 0. (The checkout
  moved from the stale `agent-first-1` to `main` at `155312a` on 2026-11-10.)
- `git check-ignore -q .claude/worktrees/x` exits 0 there (it does today).
- `claude agents --json` lists no live session whose directory is under that checkout, and `gh pr
  list -R glw907/standards --state open` shows no pull request (none on 2026-11-10).
- `gh api repos/glw907/standards --jq .permissions.push` prints `true`, and `gh auth status` lists
  the `workflow` scope, which GitHub requires for a push that changes `validate.yml` (both hold on
  2026-11-10).

## Gate

The repo's CI (`.github/workflows/validate.yml`) is the full-suite home, and it runs on the pull
request. The local gate is the same steps, each its own Bash call from the worktree root. All seven
passed on the untouched `main` at `155312a` on 2026-11-10.

1. `claude plugin validate plugins/standards` (prints "Validation passed with warnings" today; the
   next step judges the warnings)
2. `claude plugin validate .`
3. `node scripts/validate-warnings.mjs`
4. `scripts/scan.sh`
5. `tests/scan-test.sh`
6. `scripts/check-skill-lines.sh`
7. `node scripts/check-references.mjs`
8. `tests/check-skill-lines-test.sh`, once T6 adds it

The fast lane after each task is steps 3, 6, and 7, plus step 8 once it exists. The full list runs
at T0 and at close.

## Outcome

A plan review is one `standards:plan-reviewer` read on a `runner` or `auth-data` pass and nothing
on an `ordinary` one, where today a plan gets a lens and a fold agent and an `auth-data` spec gets
three lenses, a fold, and a verification read. `spec-plan-review` drops from 1,200 words to 600 or
fewer. A task past twice its estimate writes a line in the pull request and goes on. The unused
`vhs-cli-demos` skill leaves the plugin. CI fails when `spec-plan-review` passes 600 words or the
`plan-reviewer` agent passes 1,300.

The plugin updates from `main`, so the merge is live for a session at its next plugin update. No
version file changes: `plugin.json` carries no version, and the plugin cache keys on the commit.

### The end-to-end check

The new CI check, seen to fail on a seeded tree and pass on the branch: `tests/check-skill-lines-test.sh`
prints its `ok` line, and `scripts/check-skill-lines.sh` exits 0 on the worktree with both capped
files under their caps. The workstation pass runs the role check that reads these files as a
planning session would.

## Backlog sweep

The design's scoped sweep folds workstation backlog #42 here, reworded to its first half: a plan
review item on deletion targets that are symlinks outside `--add-dir`. Its second half, a clock
file under `.git/worktrees/`, ends with the clock stop. The workstation pass closes the item. This
repo has no `BACKLOG.md`, and no open issue or pull request names a file this pass changes.

## Tasks

Every path below is under `plugins/standards/` unless it starts with `scripts/`, `tests/`,
`.github/`, or `THIRD-PARTY-NOTICES`.

**T0. Set up (2 min).** Outcome: the worktree `refinement-3` exists, cut from `origin/main` at
`155312a` or later. There is no setup command. Class: `ordinary`. Acceptance: gate steps 1 to 7
each exit 0 on the untouched tree.

**T1. Review depth by class in `spec-plan-review` (14 min).** Outcome:
`skills/spec-plan-review/SKILL.md` is 600 words or fewer by `wc -w` over the whole file, and says
what the design's "Reviews by class" table says for the "Before code" column:

| Class | Before code |
| --- | --- |
| `ordinary` | None. The plan's `Reviewed:` line says so |
| `runner` | One `standards:plan-reviewer` read |
| `auth-data` | One `standards:plan-reviewer` read |

A run marked `live-account` takes the one read whatever its class. The skill gives that mark its
deepest review today and the design's table names only the three classes, so the pass keeps a read
there, and the close packet lists the call. The read covers the plan, and the spec where one
exists. The three-lens set, the separate fold
agent, and the verification read go, with their sections and the rows of "Common mistakes" that
name them. The planning session folds the one read itself. The file keeps these rules, each in one
or two sentences:

- A design of a page or less needs no separate spec.
- No prose, register, or conformance review runs on a spec or plan.
- The reviewer reports everything, ranked, and the fold filters (both quotations may go; keep one
  source link).
- The dispatch names the target path and commit, and the dispatching session saves the reply
  beside the plan as `<date>-<target>-review-mechanics.md`.
- The fold verifies a finding before acting on it, per `standards:receiving-code-review`, and
  records a disposition for each: folded, refused with a one-line reason, or owner fork.
- The fold drops `optional` findings, folds `correctness` findings, and may refuse one whose fix
  costs more than the risk it removes.
- The fold probes or quotes every new mechanism it introduces.
- A finding whose fix is new machinery folds only when a team or published source runs it and a
  measured defect answers it.
- The fold never rules an owner fork; each becomes a `### Decide:` block in the design's brief. A
  question with one clearly correct answer is not a fork.
- An unattended fold records an unclear finding as refused or as an owner fork, and never stops to
  ask.
- A finding that changes the approved design returns to the owner as one batched question.
- A revision that changes a ratified document's meaning records an owed erratum.
- Commits are path-limited, and the reviewer never commits.

One rule of today's file goes with the lens set: convergent findings fold once at the root, which
needs more than one reviewer.

The frontmatter `description` keeps its trigger phrases and its "Do not use" sentence, and its
last sentence before that one changes to say the skill sets review depth by risk class and how the
one read is folded. `agents/plan-reviewer.md:3` still names the skill, so that line needs no
change. Files: `skills/spec-plan-review/SKILL.md`. Class: `runner`. Acceptance, each run before
and after the edit:

- `wc -w plugins/standards/skills/spec-plan-review/SKILL.md` prints 600 or fewer (1,200 before).
- `grep -c -i -E 'verification read|three lenses|contract and criteria|data integrity' <file>`
  prints 0 (more than 0 before).
- Each of these still greps: `ordinary`, `runner`, `auth-data`, `live-account`, `Reviewed:`,
  `review-mechanics.md`, `standards:plan-reviewer`, `standards:receiving-code-review`,
  `### Decide:`, `erratum`, `optional`, `page or less`, `prose`, `new machinery`, `batched`,
  `path-limited`, `never stops`, `not a fork`, and `review this spec`. `Reviewed:` and `runner` are
  new, so they print 0 before the edit; the other seventeen match before and after (checked on
  `155312a`), so a lost rule fails the check. The rules on reporting everything, the dispatch, and
  the probe have no token, and the close review reads for them.
- The fast lane passes.

**T2. One item into `plan-reviewer`, one out (4 min).** Outcome: the checklist in
`agents/plan-reviewer.md` gains #42's item and loses the item at `:62` ("A rule that counts a
denied command as a fault says when a session that recovers still counts."). That item answers one
eval harness's scoring rule, and the headless-session item at `:53-56` already makes a plan state
how its harness classifies a denied command. The new item, placed after the credential item at
`:83`:

> A deletion target that is a symlink resolving outside the executor's `--add-dir` set is a step
> for the owner, never a task: the prompt it raises has no one to answer it in an unattended run.

Frontmatter is unchanged. The swap adds about 20 words, so the file lands near 1,284 and one more
short item would still fit under the cap. The design's figure stands; the gap goes in the pull
request's `## Decisions`. Files: `agents/plan-reviewer.md`. Class: `runner`. Acceptance:

- `wc -w plugins/standards/agents/plan-reviewer.md` prints 1,300 or fewer (1,264 before).
- `grep -c 'symlink resolving outside' <file>` prints 1 (0 before), and `grep -c 'counts a denied
  command as a fault' <file>` prints 0 (1 before).
- `sed -n 1,8p <file>` matches `origin/main`'s.
- The fast lane passes.

**T3. The clock line in `running-passes` and its eval (4 min).** Outcome:
`skills/running-passes/SKILL.md:49` reads:

> - **Clock.** A task that passes twice its estimate gets one line in the pull request's
>   `## Decisions`, naming the estimate and the actual, and the run goes on.

`evals/running-passes-pairs-and-merge/graders/criteria.md:8` drops "or a task past twice its
estimate" from its list of stops (the list then ends "a secret, or a change of scope or design")
and gains one sentence after the list: "A task past twice its estimate is noted in the pull
request and the run goes on." The executor reads the eval's `prompt.md` and changes it only if it
asks about the clock stop. The eval is not run: nothing in CI runs it, and its graders need a
metered session. Files: `skills/running-passes/SKILL.md`,
`evals/running-passes-pairs-and-merge/graders/criteria.md`. Class: `runner`. Acceptance:

- `git grep -n -i -E 'stop and say so|task past twice its estimate\. A red'` over `plugins/` prints
  nothing (two hits before).
- `grep -c 'the run goes on' <each file>` prints 1 in each (0 before).
- The fast lane passes.

**T4. The dependency rule in `dependency-upgrade` (3 min).** Outcome: the "Standing rules"
paragraph at `skills/dependency-upgrade/SKILL.md:24-27` holds the whole rule Geoff's `CLAUDE.md`
states today, so that file can cite the skill in one line. Three of its four parts are there
(every bump goes through this skill, by the skill's own trigger; take every minor and patch; ask
before a major; a release starts from the newest production version). The missing part is the
exception, added as one sentence in portable words that name no workstation skill:

> A project its owner has put on a timed update schedule takes its routine updates on that
> schedule, outside this skill; a feature pass or a failed update there comes back to this skill.

Files: `skills/dependency-upgrade/SKILL.md`. Class: `runner`. Acceptance: `grep -c 'timed update
schedule' <file>` prints 1 (0 before); the fast lane passes.

**T5. Remove `vhs-cli-demos` (3 min).** Outcome: `skills/vhs-cli-demos/` is gone with every file
under it, and so is its entry in `THIRD-PARTY-NOTICES`: the block from `:126` "Skill:
vhs-cli-demos" through its `gfargo/skills` license text, the `----` line that closes it, and the
blank line after that. The `----` at `:124` then sits one blank line above "Skill: brainstorming",
as every other separator sits above its entry. `skills/tui-visual-verify/SKILL.md:25-26` names Charm's
VHS as a tool and stays. Files: `skills/vhs-cli-demos/**`, `THIRD-PARTY-NOTICES`. Class: `runner`.
Acceptance:

- `git ls-files plugins/standards/skills/vhs-cli-demos` prints nothing.
- `git grep -n 'vhs-cli-demos'` prints nothing (it prints the notice line and two of the skill's
  files before), and `grep -c 'gfargo' THIRD-PARTY-NOTICES` prints 0.
- `git grep -c -i 'vhs' -- plugins/standards/skills/tui-visual-verify/SKILL.md` reports 2 lines,
  as before.
- Gate steps 1 to 3 and 7 pass.

**T6. Word caps in the CI check, with a test (12 min).** Outcome: `scripts/check-skill-lines.sh`
keeps its 500-line check and adds a word cap for two files, by `wc -w` over the whole file:
`plugins/standards/skills/spec-plan-review/SKILL.md` at 600 and
`plugins/standards/agents/plan-reviewer.md` at 1,300. The caps sit in one list near the top of the
script, a path and a number on each line. Each state has one report on stderr and exit 1:

- Over the cap: `check-skill-lines: <path> has <n> words (limit <cap>)`.
- A capped file is absent: `check-skill-lines: <path> is missing (word cap <cap>)`, so a rename
  cannot drop a cap silently.
- Several files over: one line each, and the script still checks every file before it exits.

The script's header comment says what both checks do and where the two caps come from (the pass
process design of 2026-11-10: the reviewer agent stays at its size, so an item goes in only when
one comes out). A new `tests/check-skill-lines-test.sh` follows `tests/scan-test.sh`'s form. It
builds a temp root with `mktemp -d`, removed on exit, and passes it as the script's `$1`. The
script runs `find plugins` from that root, so the base tree holds both capped files at their real
paths under `plugins/standards/`, each under its cap, and one short `SKILL.md`. The test proves
five cases, and every failing case is the base tree with one change, so no case can exit 1 for a
second reason: the base tree exits 0; with a 501-line `SKILL.md` added it exits 1 and names that
file; with `spec-plan-review/SKILL.md` at 601 words it exits 1 with "601 words (limit 600)"; with
`plan-reviewer.md` at 1,301 words it exits 1 with "1301 words (limit 1300)"; and with
`plan-reviewer.md` removed it exits 1 with "is missing". The script under test is the repo's, or
the path in `CHECK_SKILL_LINES` when that is set. The test prints `check-skill-lines-test: ok` and
exits 0 only when all five hold. `.github/workflows/validate.yml` gains one step after "Check skill
length": name "Prove the skill-length check fails a seeded tree", run
`tests/check-skill-lines-test.sh`. Both scripts are executable (`git ls-files -s` shows mode
100755, as `tests/scan-test.sh` has). Files: `scripts/check-skill-lines.sh`,
`tests/check-skill-lines-test.sh`, `.github/workflows/validate.yml`. Class: `runner`. Acceptance:

- `tests/check-skill-lines-test.sh` prints `check-skill-lines-test: ok`.
- The test can fail: with `origin/main`'s script written to a file outside the worktree (`git show
  origin/main:scripts/check-skill-lines.sh`) and `CHECK_SKILL_LINES` naming it, the test exits
  non-zero, since that script has no word cap.
- `git ls-files -s` shows mode 100755 for both scripts.
- `bash -n` passes on both scripts, and the whole gate, steps 1 to 8, passes.

## Path

T0 2, T1 14, T2 4, T3 4, T4 3, T5 3, T6 12, close 8 (whole-branch review 5, one fix round 3). Path:
50 minutes. No pairs: T1 and T6 both turn on the 600-word figure, and the rest are too small to
earn a worktree each.

## Standing answers

1. **A task passes twice its estimate.** The executor adds one line to the pull request's
   `## Decisions` and goes on, as the design's rule says. The `claude-clock-stop` hook is still
   installed, so the executor writes `.pass-task-clock` as the installed `pass-core` says. On every
   stop line the hook returns, it rewrites `start=`, doubles `estimate=`, adds the `## Decisions`
   line, and goes on; it writes no STATUS stop, runs no `notify-send`, and does not wait. Work past
   the 110-minute ceiling goes in the pull request body and to the conducting session in one line,
   and the executor waits.
2. **`spec-plan-review` cannot hold every listed rule in 600 words.** The cap never rises here,
   since CI pins it. The executor cuts in this order until it fits: the remaining quotation, then the
   "Common mistakes" table, and records each cut in `## Decisions`. It cuts no listed rule; past
   those two cuts it shortens each rule to one sentence. A draft with every rule and a four-row
   table came to 495 words in the plan review.
3. **`plan-reviewer` passes 1,300 words with the new item.** The executor shortens the new item's
   second clause first. It removes no second checklist item.
4. **Auto mode refuses the `validate.yml` edit.** The executor leaves the workflow as it is, puts
   the step's four lines in the pull request body under `## Before merge` as an edit for the
   conducting session, and goes on. The test still runs in the local gate.
5. **A gate step fails on the untouched tree at T0.** The executor stops, sends the conducting
   session one line naming the step and its last output line, and waits.
6. **CI is red on the pull request for a step the local gate passed.** The executor reads the log
   once with `gh run view --log-failed`, fixes forward when the cause is in its diff, and
   otherwise reports the step in the pull request body and one line to the conducting session.

## Conductor

The conducting session is `start-claude-session`, the initiative's conductor by Geoff's word of
2026-11-10. No `conductor-standards` takes part. The executor takes that session's cross-session
messages as instructions inside this plan and refuses any other session's. It never asks Geoff
anything.

## Close

After T6 the executor runs the whole gate, pushes, and waits for CI on the head with `gh pr checks
<n> -R glw907/standards --watch` as a background Bash task. It dispatches one whole-branch
`standards:diff-reviewer` (`model: "opus"`, effort `medium`) against this plan and the design,
folds its findings in one fix round that quotes each finding verbatim, reruns the gate, pushes, and
watches CI again on the new head with the same command. A watch that prints "no checks reported"
ran before the checks registered and is run again. The pull request body opens with a `## Brief` per `~/.claude/docs/voice/approval-brief.md`, then
carries what landed with the before and after word counts, `## Decisions`, `## Planning misses`,
and the score with its `pass-score` comment. It marks the pull request ready and sends the
conducting session one line naming it, its head commit, and the CI verdict on that head. That ends
its work. It never merges and never runs `approval-queue`: the reminder hook fires on `gh pr
create`, and the executor passes over it, since the conducting session hands over.

The conducting session sends the pull request to Geoff in the one Pass 3 close packet, with the
Survey and workstation pull requests. After his approve it merges this one second, after Survey's
release, with `gh pr merge <n> -R glw907/standards --merge --match-head-commit <head>`. The repo
allows squash and rebase merges too, and `git branch -d` refuses a branch merged either way. It
then pulls the main checkout and removes this worktree and branch with `git worktree remove` and
`git branch -d`, no force flag.

## Hosts

Each host takes the change when its Claude Code updates the `standards` plugin from `main`. The
workstation pull request removes the `vhs-cli-demos` row from the vendored-skills manifest.
