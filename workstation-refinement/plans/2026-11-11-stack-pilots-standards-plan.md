# Stack pilots, standards: a shorter Go skill, a spot check, and a shorter cobra description

Initiative: workstation-refinement

Design: `../specs/2026-11-10-stack-pilots-design.md`, approved by Geoff on 2026-11-11. On its two
`### Decide:` blocks he chose "Remove it on or after 2026-11-21" and "Leave both and drop the
pilot"; neither touches this repo. This plan builds the design's "Standards" paragraph under
"Files" and the three standards rows of its "Measures" table (Go skill, spot tier, cobra
description). Nothing else in the design is this pass's.

Estimate: 50 path minutes, the design's figure. The task figures below sum to 48 on the path.
Path ceiling: 100 minutes of work, twice the design's figure (design standing answer 1).

Risk class: `runner` (skills and a CI check). No task touches an `auth-data` path.

Executor: `standards-refinement-4`, `claude-opus-5-5` at `medium`, as the design's "Models"
paragraph sets, since choosing which Go advice is stock is judgment. Adapter: none; the standards
repo has no pass adapter and no gate script, so `pass-core` applies and the gate is the command
list under "Gate" below. Push target: `glw907/standards`. The conducting session launches it from
`/var/home/glw907/Projects/standards` with:

    claude --bg --model claude-opus-5-5 --effort medium --name standards-refinement-4 "$(cat /var/home/glw907/Projects/initiatives/.claude/worktrees/workstation-refinement/workstation-refinement/plans/2026-11-11-stack-pilots-standards-prompt.txt)"

It takes no `--add-dir`. The executor reads this plan, the design, one file in the workstation
checkout (`~/.dotfiles/claude/.claude/tooling/vendored-skills.json`), and two files under
`~/.claude/docs`, and writes none of them. `standards-refinement-3` read the same record with no
`--add-dir` on 2026-11-10.

## Pre-flight

Reviewed: one `standards:plan-reviewer` read
(`2026-11-11-stack-pilots-standards-review-mechanics.md`), folded by the planning session.
Verdict `fix`, with one blocking finding and ten notes. Folded: T4's can-fail proof now makes the
copied script executable and requires the new case's name in stderr (blocking); the scratch
writes are in "Permissions checked"; the partial cuts have tokens; T2's check names its line
range; the score's gate row is `null`; the scan patterns are named in "Close"; the post-launch
`state.json` read is in the launch checks; the prompt sends a stop before the pull request exists
to the conductor only; "Outcome" no longer claims an untested missing-file case; and Anchor 6's
line range is corrected. Overruled: folding T2 and T3 into one task. Each is one pilot with its
own measure, and standing answer 7 reverts a pilot by removal, so one commit a pilot keeps that a
single `git revert`.

Permissions checked: every task writes files in the pass worktree under
`/var/home/glw907/Projects/standards/.claude/worktrees/refinement-4` and pushes one branch to
`glw907/standards`, which the launch prompt names. The auto-mode entry for skill and agent files
"inside a git worktree (paths under .claude/worktrees/) of ... any repo under
/var/home/glw907/Projects" covers the edits once Geoff has approved the change, and the approved
design names each file. That entry excludes hooks, settings, and permission rules, and no task
touches one. No task edits `.github/workflows/validate.yml`, so the push needs no `workflow`
scope. T1 fetches two public pages (`go.dev/doc/effective_go` and `go.dev/wiki/CodeReviewComments`)
with WebFetch; a refusal is standing answer 3. No task reads a credential, writes a setting, adds
a permission rule, edits a guard script, or merges. Two checks write outside the worktree, both
in a `mktemp -d` directory the executor removes after: T3's comparison script and T4's copy of
`origin/main`'s script.

### [you: choose how the Go skill reaches 1,400 words]

The design says only advice that restates Effective Go or Go Code Review Comments goes, every
house rule stays, and the skill lands at 1,400 words or fewer. At `e651bf8` those two cannot both
hold. The planner read the skill against both guides on 2026-11-11: the passages that restate them
come to about 200 words (the candidate table in T1), so restatement cuts alone take the file from
2,147 to about 1,950. The rest of the file is house rules. This item holds the launch for a
pre-launch packet, and it is a planning miss of the design (the 1,400 figure came from the
audit's "about 40% stock Effective Go", which no one counted).

- **Move whole house sections into `references/`, unchanged (recommended).** The restatement cuts
  go as the design says. Then the Testing and Build System sections move word for word into
  `references/testing.md` and `references/build.md`, each replaced in `SKILL.md` by one line that
  says when to read it. The skill already keeps its comment, lint, and stdlib rules this way. The
  file lands near 1,370 words, and every rule's text is kept. The cost: a session reads the test
  rules only when it writes or changes a test and follows the line.
- **Cut the restatements only, and cap at the result.** Every rule stays in the one load. The
  file lands near 1,950 words, the CI cap is set to the count T1 reaches, and the pull request
  reports the 1,400 measure as missed.

Rewording house rules to fit was weighed and set aside: it changes the text of a mandatory rule,
and it still falls short without dropping one.

Check: the owner's choice is recorded in the conducting session's launch message to the executor
(one of the two bullets, by its bold words). T1 and T4 below are written for the recommended
reading; "If the owner cuts restatements only" in each says what changes.

### The design's sign-in step

The design's one `[you]` step (sign in again before 2026-11-14) is not specific to this pass, but
a background launch needs a live sign-in. The conducting session runs its check before launch:
`claude -p "say ok" --model haiku` prints no line that starts with "Warning: this sign-in". A
warning line holds the launch.

### The conducting session checks before launch

Each is its own command.

- This plan and its prompt are committed on branch `workstation-refinement`, with the `Reviewed:`
  line completed.
- `gh pr view 18 -R glw907/standards --json state` prints `MERGED`.
- From `/var/home/glw907/Projects/standards`: `git fetch origin`, the branch is `main`, `git status
  --porcelain` prints nothing, and `git rev-list --count HEAD..origin/main` prints 0.
- `git check-ignore -q .claude/worktrees/x` exits 0 there.
- `claude agents --json` lists no live session whose directory is under that checkout, and `gh pr
  list -R glw907/standards --state open` shows no pull request.
- `gh api repos/glw907/standards --jq .permissions.push` prints `true`.
- After the launch, the job's `~/.claude/jobs/<id>/state.json` is read once. `needs: "send a
  prompt to start"` is a failed launch: that job is stopped with `claude stop <id>` and launched
  again.
- Every line under "Anchors" holds on `origin/main`. A line that moved is corrected in this plan
  and committed before launch; a line whose fact changed is a planning miss and goes to Geoff with
  the owner item above.

## Anchors

Read at `e651bf8f5ce3c22b6c1fed1e7ab4840644c97888`, the head of `glw907/standards#18`, on
2026-11-11. That pull request merged the same day as `a5a9330`, and `git diff e651bf8
origin/main` prints nothing, so every anchor holds on `origin/main` at `a5a9330`. If `origin/main`
has moved past `a5a9330` at launch, the conducting session re-checks each anchor, as the last
check above says.

Paths are under `plugins/standards/` unless they start with `scripts/`, `tests/`, `.github/`, or
`THIRD-PARTY-NOTICES`.

1. `skills/go-conventions/SKILL.md` is 2,147 words and 377 lines (`wc`). Its sections: Principles
   `:22-35`, Anti-Patterns `:37-74`, Modern Stdlib Idioms `:76-83`, Project Structure `:85-109`,
   CLI Framework `:111-143`, main.go `:145-166`, Error Handling `:168-201`, File Writes
   `:203-215`, Testing `:217-284` (about 440 words with its four subsections), Build System
   `:286-316` (about 185 words, linking `references/linting.md` at `:315-316`), Dependencies
   `:318-324`, Naming `:326-333`, Comments `:335-365`, Output `:367-371`, Module Naming
   `:373-377`. `references/` holds `comments.md` (60 lines), `linting.md` (46), and
   `modern-stdlib.md` (108).
2. `evals/go-conventions-wrap-and-write/graders/criteria.md` grades error wrapping and an atomic
   write. Both rules live in Error Handling and File Writes, which stay in `SKILL.md` under either
   reading. `agents/go-architecture-reader.md:32` and `skills/go-ship/SKILL.md:13` name the skill,
   not a section, and need no change.
3. `skills/tui-visual-verify/SKILL.md` is 838 words. The rule that a claim is verified only by a
   context that did not build the change is `:15-18`. "The matrix" is `:66-76` and has no smaller
   tier. "Grading" is `:78-90` and opens "the builder never grades" at `:80`.
4. `skills/golang-spf13-cobra/SKILL.md:3` is a one-line quoted `description:` of 720 characters,
   carrying one em dash. The frontmatter has `paths: - "**/*.go"` at `:20-21`. The only commit
   that touched the skill is `baee1fa`. `THIRD-PARTY-NOTICES:38-42` credits samber/cc-skills-golang
   at commit `19a0626ae856`, MIT.
5. Which file carries the cobra description. The plugin loads the committed
   `skills/golang-spf13-cobra/SKILL.md` in this repo; nothing generates it at build time. The
   workstation repo's `claude/.claude/tooling/vendored-skills.json` holds an overlay
   `description` for the entry (484 characters, `"home": "standards"`, the same at workstation
   `main` `f711e99` and at its `refinement-3` worktree `e9587ff`). The overlay was added in
   workstation `4c1ffa9` and has never reached this repo. `claude-tooling-sync`'s
   `update_standards_skills` (`bin/.local/bin/claude-tooling-sync:471-500` at `f711e99`) drops only
   the `note` overlay, so the next refetch writes the overlay's `description` into this repo's
   `SKILL.md`, in the `description: >-` block that `folded_description` (`:318-322`, wrapped at 78
   columns, two-space indent) emits. `lint_overlays` reads only the workstation's own
   `claude/.claude/skills`, and the 500-character `description-cap` (`:617`) exempts a skill with
   `paths:`. So this pass edits this repo's `SKILL.md`, and the overlay is the text a refetch would
   write.
6. `scripts/check-skill-lines.sh`: header comment `:2-9` names two word caps and their source,
   `WORD_CAPS` `:13-17` holds two entries, and the script exits 1 on a capped file over its cap or
   absent. `tests/check-skill-lines-test.sh` builds its clean tree in `fresh()` with both capped
   files and proves five cases. `.github/workflows/validate.yml` runs both under "Check skill
   length" and "Prove the skill-length check fails a seeded tree".
7. Gate steps 6, 7, and 8 exited 0 on the untouched tree at `e651bf8` (run on 2026-11-11). Steps 1
   to 5 were not run by the planner; T0 runs them.

## Gate

The repo's CI (`.github/workflows/validate.yml`, job `validate`) is the full-suite home, and it
runs on the pull request. The local gate is the same steps, each its own Bash call from the
worktree root:

1. `claude plugin validate plugins/standards`
2. `claude plugin validate .`
3. `node scripts/validate-warnings.mjs`
4. `scripts/scan.sh`
5. `tests/scan-test.sh`
6. `scripts/check-skill-lines.sh`
7. `node scripts/check-references.mjs`
8. `tests/check-skill-lines-test.sh`

The fast lane after each task is steps 3, 6, 7, and 8. The full list runs at T0 and at close.
The steps run as bare Bash calls, with no gate wrapper, so no gate record exists and the score's
gate row is `null`.

## Outcome

`go-conventions` loses the advice that restates Effective Go or Go Code Review Comments, and its
`SKILL.md` lands at 1,400 words or fewer with every house rule kept. `tui-visual-verify` has a
one-screenshot spot check for a small edit. The cobra skill's description is 500 characters or
fewer and matches the workstation overlay. CI fails when `go-conventions/SKILL.md` passes 1,400
words.

The plugin updates from `main`, so the merge is live for a session at its next plugin update. No
version file changes: `plugin.json` carries no version, and the plugin cache keys on the commit.

### The end-to-end check

`scripts/check-skill-lines.sh` exits 0 on the branch with all three capped files under their
caps, and `tests/check-skill-lines-test.sh` prints its `ok` line on the branch and fails against
`origin/main`'s script. The pull request carries the ledger of cuts, each row with the passage of
the public guide it restates. The conducting session reads the three measures after the merge.

## Backlog sweep

The design's scoped sweep read the workstation backlog and folds nothing into this repo. This repo
has no `BACKLOG.md`, and no open issue or pull request names a file this pass changes (checked
before launch).

## Tasks

**T0. Set up (2 min).** Outcome: the worktree `refinement-4` exists, cut from `origin/main` after
`glw907/standards#18` merged. There is no setup command. Class: `ordinary`. Acceptance: gate steps
1 to 8 each exit 0 on the untouched tree.

**T1. Cut the Go skill to 1,400 words (20 min).** Outcome: `skills/go-conventions/SKILL.md` is
1,400 words or fewer by `wc -w` over the whole file, by two kinds of change, each recorded for the
pull request as it is made.

Cuts. A passage goes only when Effective Go (<https://go.dev/doc/effective_go>) or Go Code Review
Comments (<https://go.dev/wiki/CodeReviewComments>) says the same thing. Where the house text goes
further than the guide, only the restated part goes and the house part stays, reworded as little
as the cut needs. The executor fetches both pages and quotes each passage from the live page; the
quotes below were read on 2026-11-11 and are what the executor checks against. Candidates, by line
at `e651bf8`:

| Lines | House passage | Guide passage it restates | Planner's reading |
| --- | --- | --- | --- |
| `:47-49` | Deep nesting, no `else` after an exit | CRC "Indent Error Flow": "Try to keep the normal code path at a minimal indentation"; EG "If": "the unnecessary `else` is omitted." | Cut whole |
| `:59-60` | `this`, `self`, `me` receivers | CRC "Receiver Names": "Don't use generic names such as "me", "this" or "self"" | Cut whole |
| `:61-62` | `Get` prefix | EG "Getters": "it's neither idiomatic nor necessary to put `Get` into the getter's name." | Cut whole |
| `:64-65` | `SCREAMING_SNAKE_CASE` | EG "MixedCaps": "the convention in Go is to use `MixedCaps` or `mixedCaps` rather than underscores to write multiword names." | Cut whole |
| `:66-68` | Vague package names | CRC "Package Names": "Avoid meaningless package names like util, common, misc, api, types, and interfaces." | Partial: the names CRC lacks (`utils`, `helper`, `shared`) stay |
| `:69-71` | Context stored in a struct | CRC "Contexts": "Most functions that use a Context should accept it as their first parameter" | Cut whole; the executor quotes the section's sentence on struct members |
| `:72-74` | `[]T{}` for an empty slice | CRC "Declaring Empty Slices": "the nil slice is the preferred style." | Partial: "comment why" stays |
| `:183-185` | Lowercase, no trailing period | CRC "Error Strings": "Error strings should not be capitalized (unless beginning with proper nouns or acronyms) or end with punctuation" | Partial: the package-prefix exception stays if CRC lacks it |
| `:186-188` | Context-first prefix | EG "Errors": "error strings should identify their origin, such as by having a prefix naming the operation or package that generated the error." | Partial: the noun-verb form and "never start with failed to" stay |
| `:198-199` | Location context in custom errors | EG "Errors" (`PathError`): "includes the problematic file name, the operation, and the operating system error it triggered" | Cut whole |
| `:328-330` | Short names, descriptive exports, `NewX()` | CRC "Variable Names": "the further from its declaration that a name is used, the more descriptive the name must be."; EG "Constructors and composite literals": "would normally be called `NewRing`" | Cut whole; `:331-333` stay |

These stay, since the house rule is stricter than the guide: unnecessary interfaces (`:41-42`, the
second-consumer threshold), gratuitous goroutines (`:43-44`, which CRC "Synchronous Functions"
only leans toward), `interface{}` (`:63`, in neither guide), and table-driven tests (`:222`, which
CRC "Useful Test Failures" offers as an option and the house makes the shape). The executor may
find a further restatement; it cuts one only with a quoted passage, and lists it in the ledger.
The executor may keep a candidate when its reading differs, with the reason in `## Decisions`.

Moves. Then the Testing section (`:217-284`, all four subsections) moves word for word into a new
`references/testing.md`, and the Build System section (`:286-316`) into a new
`references/build.md`. Each opens with one line saying it is a reference for the `go-conventions`
skill, as the three existing references do. In `SKILL.md`, each section's heading stays with one
line that says when to read the file (before writing or changing a test; before writing or
changing a Makefile, a gate, or the lint config). The Build System line keeps the direct link to
`references/linting.md`, so no reference is reached only through another. If the file is still
over 1,400 words after both moves, Project Structure (`:85-109`) moves into `references/build.md`
the same way. Nothing else moves. The frontmatter (`:1-11`) is unchanged.

Files: `skills/go-conventions/SKILL.md`, `skills/go-conventions/references/testing.md` (new),
`skills/go-conventions/references/build.md` (new). Class: `runner`. Acceptance, each run before
and after the edit:

- `wc -w plugins/standards/skills/go-conventions/SKILL.md` prints 1,400 or fewer (2,147 before).
- Every house rule is kept. With the text of `SKILL.md` and `references/*.md` joined and every run
  of whitespace folded to one space, each of these tokens matches at least once after, as it does
  before (checked at `e651bf8`): `consumer exists`, `functional options`, `Error types as
  classes`, `Overuse of generics`, `fmt.Sprintf`, `Defensive nil checks`, `used once`, `init()`,
  `interface{}`, `failed to`, `only when callers branch`, `Adjacent error sites`, `No function
  name`, `temp + sync + rename`, `0600`, `Same package as source`, `No third-party assertion`,
  `Silent-success fakes`, `Self-derived`, `Trivially-true`, `Cmd-shape`, `Skipped placeholder`,
  `Goldens are last-resort`, `mutation`, `TestMain`, `update-golden`, `command -v`,
  `tools/go.mod`, `No code generation`, `build tags`, `DI containers`, `// indirect`, `positive
  sense`, `*bool`, `paraphrase`, `opt-in`, `Data goes to stdout`, `github.com/<owner>`,
  `newRootCmd`, `SilenceErrors`, `four known conflicts`, `only place that prints`, `` No `pkg/` ``,
  `One concern per file`, `Gratuitous goroutines`, `comment why`. A lost rule fails the check.
- `failed to`, `only when callers branch`, `temp + sync + rename`, and `newRootCmd` match in
  `SKILL.md` itself, so the eval's two rules stay in the one load.
- Each of `SCREAMING_SNAKE_CASE`, `GetName`, `func (self`, `stored in a struct`, `Short names in
  narrow scope`, `NewX()`, and `Deep nesting` matches 0 times in the skill directory after (once
  each in `SKILL.md` before). A restatement left in place fails the check.
- The four partial cuts are checked the same way. Each of `` `misc` ``, `no elements are being
  added`, `mid-sentence`, and `json: unknown field` matches 0 times in the skill directory after
  (once each before), while `helper`, `comment why`, `package name used as the prefix`, and
  `failed to` still match. A candidate the executor keeps, with its reason in `## Decisions`, is
  exempt from its token.
- The ledger holds one row per cut, with its line at the base commit, the removed words, the
  guide, its section, and the quoted passage, and one row per move with its target file and word
  count. A cut with no quoted passage fails the close review.
- The fast lane passes, including step 7 on the two new references.

If the owner cuts restatements only: the Moves paragraph and the second, third, and last
acceptance bullets' references to `references/*.md` drop, the first bullet reads "prints the count
the ledger states, about 1,950", and the estimate is 14 minutes.

**T2. A spot check in `tui-visual-verify` (5 min).** Outcome: one paragraph headed "Spot check"
(a bold lead or a `###` heading) sits under "The matrix" in `skills/tui-visual-verify/SKILL.md`,
after `:76` and before "## Grading". It says, in this order:

- A small edit takes one screenshot in place of the matrix: one surface, the owner's default theme,
  the owner's real window size, painted by `kitty-headless-shot`.
- A small edit is one confined to one surface that changes no color or theme value, layout or
  resize rung, glyph, pointer binding, or state reached only through the fixture viewer (a label,
  a column's content, or a key's help text). Any other change runs the matrix.
- The main loop reads that one screenshot itself, with no grader fan-out. This is the one
  exception to the rule at `:15-18` and to "the builder never grades", and it says so.

The frontmatter and every other section are unchanged. Files: `skills/tui-visual-verify/SKILL.md`.
Class: `runner`. Acceptance:

- `grep -c 'Spot check' <file>` prints 1 (0 before), and its line number is above the line of
  `## Grading` and below `## The matrix`.
- In the lines from the `Spot check` line up to, and not including, `## Grading`, each of `one
  surface`, `default theme`, `window size`, `main loop`, and `exception` matches. That range does
  not exist before. `window size` (`:68`) and `main loop` (`:89`) already match elsewhere in the
  file, so a count over the whole file proves nothing.
- `git diff origin/main -- <file>` shows only added lines.
- The fast lane passes.

**T3. The cobra description to the overlay's text (4 min).** Outcome: the `description:` of
`skills/golang-spf13-cobra/SKILL.md` is, after whitespace is folded, the exact text of the
`description` in the `golang-spf13-cobra` entry of
`/var/home/glw907/.dotfiles/claude/.claude/tooling/vendored-skills.json` (484 characters), written
as the `description: >-` block that `claude-tooling-sync`'s `folded_description` emits (Anchor
5). The overlay keeps upstream's trigger sentence and drops the two sentences that point at
skills this plugin does not carry. So the next `update-skills` refetch writes the same
description, and the workstation pass has nothing to mirror unless this text changes. Every other
frontmatter key and the body are unchanged. `THIRD-PARTY-NOTICES` is unchanged, since the source
and commit are the same. Files: `skills/golang-spf13-cobra/SKILL.md`. Class: `runner`.
Acceptance:

- A `python3 -I` check run from outside the worktree reads the folded block, joins its lines with
  single spaces, and prints its length (500 or fewer; 720 before) and whether it equals the
  manifest's `description` (true; false before).
- `git diff origin/main -- <file>` touches only the description lines.
- Gate steps 1 and 3 pass (the frontmatter still parses), and the fast lane passes.

**T4. A word cap for `go-conventions` in CI, with its test (7 min).** Outcome:
`scripts/check-skill-lines.sh` gains a third `WORD_CAPS` line,
`plugins/standards/skills/go-conventions/SKILL.md 1400`, and its header comment names three caps
and the source of the third (the stack pilots design of 2026-11-10, which measures the Go skill in
words per load). No other line of the script changes. `tests/check-skill-lines-test.sh`'s `fresh()`
writes `go-conventions/SKILL.md` at its real path at 1,000 words, so the clean tree still exits 0,
and the test gains one case built the same way as the others: that file at 1,401 words exits 1
with "1401 words (limit 1400)". The header comment of the test is unchanged unless it counts
cases. Both scripts keep mode 100755. Files: `scripts/check-skill-lines.sh`,
`tests/check-skill-lines-test.sh`. Class: `runner`. Acceptance:

- `tests/check-skill-lines-test.sh` prints `check-skill-lines-test: ok`.
- The test can fail: with `origin/main`'s script written to a file in a `mktemp -d` directory
  (`git show origin/main:scripts/check-skill-lines.sh`), made executable with `chmod +x`, and
  `CHECK_SKILL_LINES` naming it, the test exits 1 and its stderr names the new `go-conventions`
  case with `exit 0, want 1`. A failure on the clean-tree case, or an exit 126, proves nothing and
  fails this check.
- `scripts/check-skill-lines.sh` exits 0 on the worktree (it would exit 1 before T1 landed).
- `git ls-files -s` shows mode 100755 for both scripts, `bash -n` passes on both, and the whole
  gate, steps 1 to 8, passes.

If the owner cuts restatements only: the cap is the count T1's ledger states, and the header
comment says the design's 1,400 was not reached and why.

## Path

T0 2, T1 20, T2 5, T3 4, T4 7, close 10 (whole-branch review 5, one fix round 3, the pull request
body 2). Path: 48 minutes (42 if the owner cuts restatements only). No pairs: T4 needs T1 landed
for the gate to pass, and T2 and T3 are too small to earn a worktree each.

## Standing answers

The design's standing answers 1 and 7 bear on this pass; 2 to 6 concern the workstation repo and
do not.

1. **A task passes twice its estimate.** The executor adds one line to the pull request's
   `## Decisions` naming the estimate and the actual, from commit times, and goes on, as
   `pass-core` "Clock stop" says. It writes no `.pass-task-clock`. Work past the 100-minute path
   ceiling goes in the pull request body and to the conducting session in one line, and the
   executor waits (design standing answer 1).
2. **T1 is still over its cap after every move it allows.** The cap never rises in this pass. The
   executor records the count in `## Decisions`, sends the conducting session one line, and waits.
   It moves nothing past Project Structure and drops no rule.
3. **WebFetch is refused or a guide page does not load.** The executor does not try another form.
   It quotes the passages from T1's table, notes in `## Decisions` that they were not re-read
   live, and cuts no passage beyond the table.
4. **Auto mode refuses any action.** The executor does not try another form. It records the
   refusal in the pull request body, goes on with the rest, and the close review reads the gap.
5. **A gate step fails on the untouched tree at T0.** The executor stops, sends the conducting
   session one line naming the step and its last output line, and waits.
6. **CI is red on the pull request for a step the local gate passed.** The executor reads the log
   once with `gh run view --log-failed`, fixes forward when the cause is in its diff, and
   otherwise reports the step in the pull request body and one line to the conducting session.
7. **A pilot's measure does not move** (design standing answer 7). That reading and any revert are
   the conducting session's after the merge. The executor reports the three measures with before
   and after figures and does nothing further.

## Conductor

The conducting session is `conductor-workstation-refinement`, a fresh session (`sonnet`,
`medium`) named in place of a `conductor-standards`. `start-claude-session`, the initiative's
conductor by Geoff's word of 2026-11-10, launches it once Geoff's pre-launch choice is in, from
`workstation-refinement/plans/2026-11-11-stack-pilots-conductor-prompt.txt`, and stays the
initiative's owner. The executor takes the conductor's
cross-session messages as instructions inside this plan and refuses any other session's. It never
asks Geoff anything and runs no `notify-send`.

## Close

After T4 the executor runs the whole gate, pushes, and waits for CI on the head with `gh pr checks
<n> -R glw907/standards --watch` as a background Bash task. A watch that prints "no checks
reported" ran before the checks registered and is run again. It dispatches one whole-branch
`standards:diff-reviewer` (`model: "opus"`, effort `medium`) against this plan and the design,
folds its findings in one fix round that quotes each finding verbatim, reruns the gate, pushes,
and watches CI again on the new head with the same command. Job `validate` must pass on the final
head.

The pull request body opens with a `## Brief` per `~/.claude/docs/voice/approval-brief.md`, then
carries:

- What landed, with the before and after figures: `go-conventions/SKILL.md` words (2,147 to the
  new count), the cobra description's characters (720 to 484), and the screenshots a small edit
  takes (the full matrix to one).
- `## Ledger of cuts`: T1's table, one row per cut with the base line, the removed words, the guide,
  its section, and the quoted passage, then one row per move.
- `## Decisions`, `## Planning misses` (the owner item in "Pre-flight" is one), and the score with
  its `pass-score` comment per the `pass-core` executor reference.

The repo is public: no commit message or pull request text names a personal host or a person, and
nothing is copied from this record's tables beyond what the tasks name. Gate step 4 also fails on
any pattern in `scripts/scan-patterns.txt` in a tracked file or a commit's diff: a home path, the
owner's name, a host name, or one of the workstation's tool names listed there. So the two new
references, the spot-check paragraph, and T4's header comment name the design by its date and
title only, and T3 never writes the overlay's path into the repo. The executor marks the
pull request ready and sends the conducting session one line naming it, its head commit, and the
CI verdict on that head. Its work ends there. The `approval-queue` reminder hook fires on `gh pr
create`; the executor passes over it, since the conducting session lands or hands over the pull
request under the rule live then and pulls the checkout and removes the worktree after.

## Hosts

Each host takes the change when its Claude Code updates the `standards` plugin from `main`. The
workstation pass, which merges after this one, mirrors the cobra description into its overlay only
if T3's text differs from the overlay's.
