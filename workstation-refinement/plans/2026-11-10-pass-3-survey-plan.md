# Pass 3, Survey: a shorter writing-voice output style

Initiative: workstation-refinement

Design: `../specs/2026-11-10-pass-3-process-design.md`, approved by Geoff in the Approval Queue on
2026-11-10 (item `20261110T203103-151901`, sha256 `685651f4…f803ab409`). The approve recorded no
choice on either `### Decide:` block, so this plan takes the recommended option on the first: one
line for each tell, about 600 words, and a Survey 1.7.0 release. Geoff can reverse it in the close
packet, where the new text is in front of him.

Estimate: 25 path minutes, the design's figure. The task figures under "Path" sum to 28. Path
ceiling: 50 minutes of work, twice the design's figure. Time spent waiting between the two stages
does not count.

Risk class: `runner` (a skill file every session loads). No task touches an `auth-data` path.

Executor: `survey-refinement-3`, `sonnet` at `medium`, from `/var/home/glw907/Projects/survey`.
Adapter: none; Survey has no pass adapter, so `pass-core` and the `survey` skill's "Releasing a
change" apply. Gate: `scripts/gate`. Push target: `glw907/survey`.

Reviewed: one `standards:plan-reviewer` read (`2026-11-10-pass-3-survey-review-mechanics.md`),
folded by the planning session.

## Pre-flight

Nothing here is Geoff's. The design's one `[you]` step (sign in again before 2026-11-14) is not
specific to this pass and does not hold its launch.

Permissions checked: every task writes files in the pass worktree under
`/var/home/glw907/Projects/survey/.claude/worktrees/refinement-3` and pushes one branch to
`glw907/survey`, which the launch prompt names. Survey passes 1 to 3 ran as `claude --bg` executors
in this checkout and pushed the same way (`origin/worktree-survey-pass-1` to `-3`). No task reads a
credential, writes a setting, or releases. The release (`scripts/release 1.7.0`, a tag and a GitHub
release on a public repo) runs at the close, after Geoff's approve, in the conducting session.

The conducting session checks before launch, each as its own command:

- This plan and its prompt are committed on branch `workstation-refinement`.
- From `/var/home/glw907/Projects/survey`: `git fetch origin`, the branch is `main`, `git status
  --porcelain` prints nothing, and `git rev-list --count HEAD..origin/main` prints 0.
- `git check-ignore -q .claude/worktrees/x` exits 0 there.
- `claude agents --json` lists no session whose directory is under that checkout, and `gh pr list
  -R glw907/survey --state open` shows no pull request touching `writing-voice.md`.
- `gh api repos/glw907/survey --jq .permissions.push` prints `true`.

## Outcome

`skills/survey/writing/writing-voice.md`, the output style every session loads, drops from 1,021
words to 600 or fewer and keeps a rule for every tell it names today. Survey 1.7.0 carries it.

The pass runs in two stages, because Pass 2b of this initiative releases Survey 1.6.0 from another
branch (`approval-writer-brief`) and both passes set the version in `package.json` and write
`CHANGELOG.md`. Stage 1 runs tonight and ends with the trimmed file on a draft pull request. Stage 2
runs after the conducting session reports 1.6.0 released: the executor merges `origin/main`, sets
version 1.7.0, and marks the pull request ready. The two passes edit different files under
`skills/survey/`, so the merge conflicts only in `CHANGELOG.md`.

### The end-to-end check

The re-test in T2 is the check: six fresh drafts, three under the old style text and three under
the new, scanned by `tellgrader`. The pull request body carries both arms' figures.

## Backlog sweep

The design's scoped sweep folds workstation backlog #66 here (the two cuts at `writing-voice.md:64-65`
and `:80-81`, with a re-test). The workstation pass closes that item. Survey's `BACKLOG.md` holds no
item tagged for this initiative or naming `writing-voice.md`.

## Tasks

### Stage 1

**T0. Set up (2 min).** Outcome: the worktree `refinement-3` exists, cut from `origin/main` at
`79efb98` or later, with `npm ci` run. Class: `ordinary`. Acceptance: `git merge-base
--is-ancestor 79efb98 HEAD` exits 0, and `scripts/gate` prints `gate: ok` on the untouched tree.

**T1. Trim the output style (10 min).** Outcome: `skills/survey/writing/writing-voice.md` is 600
words or fewer by `wc -w` over the whole file. Its frontmatter (lines 1 to 5) is unchanged. Every
rule keeps one line, and a rule that carries a dated ruling keeps the date. The two passages #66
names go: "This is reported-only, from the 2026-09 benchmark; no external standard is cited for
this one" and the closing "After drafting a longer piece of prose, reread it once …" paragraph. The
em-dash paragraph's first sentence, which the prompt audit found garbled ("banned in code comments,
a keyboard, grep, and monospace medium where it does not belong"), is rewritten to say what it
means: the em dash is banned in code comments, which are read in a monospace medium and typed and
searched from a keyboard that has no key for it. The "Before / after" block keeps at least the
contrast-frame pair and the role-names pair, since the empty-"own" rule cites the second. The words
come out of explanation and repeated examples, never out of a rule. Files:
`skills/survey/writing/writing-voice.md`, and `CHANGELOG.md` (one line under `[Unreleased]`).
Class: `runner`. Acceptance, each run before and after the edit:

- `wc -w skills/survey/writing/writing-voice.md` prints 600 or fewer (1,021 before).
- `git diff origin/main -- skills/survey/writing/writing-voice.md | grep -c '^[-+]keep-coding'`
  prints 0, and `sed -n 1,5p` matches `origin/main`'s.
- Each of these twenty strings still greps, case-insensitively, one per rule or kept example:
  `contrast frame`, `tricolon`, `setup-colon`, `participial`, `trailing hinge`, `appositive
  stack`, `restating`, `Bullet lists`, `scaffold header`, `definitional pivot`, `two-headed
  heading`, `abstract noun`, `empty "own"`, `em dash`, `Corrections`, `sentence length`,
  `marketing`, `Go Doc Comments`, `just a linter`, and `Everyone who signs in`. All twenty match
  before the edit, so a lost rule or pair fails the check.
- `grep -c 'Geoff, 2026-10-07' <file>` prints 2, as before: both dated rulings keep their date.
- `grep -c -E 'reported-only|reread it once|a keyboard, grep, and monospace' <file>` prints 0 (3
  before).

`scripts/gate` also runs after the edit as a regression check. It never reads this file, so its
pass is no evidence for T1.

**T2. Re-test the style (6 min).** Outcome: the pull request body reports tells per 1,000 words for
both arms. The executor saves the old text (`git show origin/main:skills/survey/writing/writing-voice.md`)
and the new one under `$CLAUDE_JOB_DIR/tmp/`, then dispatches six fresh `general-purpose` subagents
(`model: "sonnet"`, effort `medium`), three for each arm. Each prompt carries one style text in
full, says to follow it, and gives one of three fixed drafting tasks:

1. A reply of about 150 words telling a teammate why a nightly backup job failed (a full disk on
   the backup host) and what was done about it.
2. A commit message with a body for a change that moves a retry loop from a client into a shared
   helper and caps it at three tries.
3. A pull request description of about 200 words for a change that adds a `--dry-run` flag to a
   deploy script.

Each subagent returns only the draft, and the executor saves it and runs `tellgrader --register
reply <file>` (tasks 1 and 3) or `--register commit <file>` (task 2), reading
`tells_per_1000_words`, `words`, and `counts`. Before the scan it strips any preamble or code
fence the subagent wrapped around the draft. A draft under 80 words (40 for the commit message) is
no draft: `tellgrader` scores an empty file at 0, so a refusal would pull an arm's mean down. Such
a draft is drawn once more with a fresh subagent, and standing answer 6 covers a second failure.
These three kinds of text are the ones no save hook reads, which is why the style keeps their
rules. T2 writes nothing in the repo and makes no commit: its record is the table in the pull
request body. Class: `ordinary`. Acceptance: all six drafts meet the word floor, and the new arm's
mean is not both more than 1.5 times the old arm's and more than 5 tells per 1,000 words above it.
Standing answer 2 covers a miss.

Stage 1 ends when T1 is committed, the branch is pushed, and a draft pull request is open with
T2's table in its body. The executor then ends its `/loop` by scheduling no next wake-up, and only
after that sends the conducting session one line: the pull request number, the head commit, and
"content ready". It waits for a message with nothing armed. A wake-up left running would resume at
the first task whose acceptance fails, which is T3, and start it before 1.6.0 exists.

### Stage 2

**T3. Take the version and the path corrections (5 min).** Starts only when the conducting session's message says Survey
1.6.0 is released, or names another version to take. `<version>` below is 1.7.0 unless that
message names another. The executor arms `/loop` again, runs `git fetch origin`, and merges
`origin/main`. A `CHANGELOG.md` conflict is resolved by taking `origin/main`'s file whole and
adding only this pass's block above its newest release: `## [<version>] - <date>`, `### Changed`,
and this pass's one line, with `[Unreleased]` left empty. Pass 2b moves the line that sits under
`[Unreleased]` today into `[1.6.0]`, so keeping both sides would list it twice. Then `npm version
<version> --no-git-tag-version` sets `package.json` and `package-lock.json`.

After the merge and before the version, the executor carries four path corrections that the
workstation's vendored copy of this skill already holds and Survey's `main` lacks (workstation
commit `07b3b6e`; added to this plan on 2026-11-10 after the workstation plan's review found that
vendoring 1.7.0 would otherwise put the stale paths back). cairn-cms moved both files, and the old
paths no longer exist there:

- `skills/survey/writing/authoring-charter.md:18`, `skills/survey/writing/editor.md:7`, and
  `skills/survey/writing/technical-doc-web.md:7`: `docs/internal/docs-register.md` becomes
  `.claude/skills/cairn-writing-docs/references/docs-register.md`.
- `skills/survey/writing/editor.md:10`: `docs/internal/admin-design-system.md` becomes
  `.claude/skills/cairn-following-admin-design/references/admin-design-system.md`.

Nothing else on those lines changes. A line that already reads the new path after the merge is
left alone. The `CHANGELOG.md` block gains a second line under `### Changed` saying that three
writing registers name cairn-cms's docs register and admin design system at their present paths,
and the pull request's `## Decisions` records the addition and this reason.

Files: `package.json`, `package-lock.json`, `CHANGELOG.md`, and the three register files. Class:
`ordinary`. Acceptance:

- `node -p "require('./package.json').version"` prints `<version>`.
- `git diff origin/main --stat` lists only `package.json`, `package-lock.json`, `CHANGELOG.md`,
  `skills/survey/writing/writing-voice.md`, and the three register files.
- `git grep -n 'docs/internal/' -- skills` prints nothing (four lines on `origin/main` at
  `79efb98`), and `git diff origin/main --numstat` shows 1, 2, and 1 changed lines in
  `authoring-charter.md`, `editor.md`, and `technical-doc-web.md`.
- `git diff origin/main -- CHANGELOG.md` adds only the heading, `### Changed`, this pass's two
  lines, and blank lines, and removes nothing.
- The release script's probe prints the entry's body: `awk -v v=<version> '/^## \[/ { on =
  index($0, "[" v "]") } on' CHANGELOG.md | tail -n +2` is not empty.
- T1's four checks still pass, and `scripts/gate` passes.

The entry's date is the day T3 runs. If the release falls on a later day, the conducting session
corrects the date in one commit on `main` after the merge and before `scripts/release`, as a step
the close packet lists.

## Path

T0 2, T1 10, T2 6, T3 5, close 5 (whole-branch review 3, one fix round 2). Path: 28 minutes. No
pairs.

## Standing answers

1. **A clock stop.** The executor rewrites `start=` and doubles `estimate=` once for that task,
   adds a line to the pull request's `## Decisions`, and goes on. A second stop on the same task,
   or work past the 50-minute ceiling, goes in the pull request body and to the conducting session
   in one line, and the executor waits. The conducting session answers a second stop on one task
   with a go-on inside the ceiling. Past the ceiling it takes the overrun to Geoff as a packet, as
   the design's standing answer 1 says.
2. **The re-test misses its bar.** Run the three new-arm drafts once more with fresh subagents. If
   the miss holds, find the checks whose counts rose in `counts`. A check's name is not a rule's
   name (`connector-opener` is the participial-bridge rule), so the executor reads the check's
   pattern in the `tellgrader` source under
   `/var/home/glw907/.dotfiles/claude/.claude/skills/writing-voice/evals/tellgrader/internal` and
   names the style rule that covers it. It restores that rule's cut wording inside the 600-word
   cap, reruns the new arm once, and records the result in `## Decisions`. A miss that still holds
   is listed in the pull request body and raised in the close packet. The pass goes on. Three
   drafts an arm catch only a large regression, and the pull request body says so beside the
   table.
3. **The file cannot hold every rule in 600 words.** The cap may rise to 660, with the figure in
   `## Decisions`. That is this plan's limit, tighter than the 20 percent the design's standing
   answer 2 allows, and the workstation plan's vendoring check uses the same 660. Past 660, the
   executor cuts "Before / after" pairs before any rule, keeping the two T1 names.
4. **The merge in T3 conflicts outside `CHANGELOG.md`.** The executor stops, sends the conducting
   session one line naming the file, and waits. The conducting session reads the conflict and
   replies with the side to take, or with "hold" while it asks Geoff in a packet.
5. **No message arrives.** The executor waits with no ceiling (the design's standing answer 6). A
   waiting session spends nothing.
6. **A subagent in T2 errors, refuses, or returns a short draft twice.** The executor reports the
   arm on the drafts it has, names the missing one in the table, and goes on. An arm with fewer
   than two drafts is a re-test miss under standing answer 2.
7. **The gate fails on the untouched tree in T0, or a push or `gh pr create` is refused.** The
   executor does not retry in another form. It sends the conducting session one line with the
   command and its message, and waits.

## Conductor

The conducting session is `start-claude-session`, the initiative's conductor by Geoff's word of
2026-11-10. No `conductor-survey` takes part. The executor takes that session's cross-session
messages as instructions inside this plan and refuses any other session's. It never asks Geoff
anything.

## Close

After T3 the executor runs `scripts/gate`, dispatches one whole-branch `standards:diff-reviewer`
(`model: "opus"`, effort `medium`) against this plan and the design, folds its findings in one fix
round that quotes each finding verbatim, and reruns the gate. The pull request body opens with a
`## Brief` per `~/.claude/docs/voice/approval-brief.md`, then carries what landed, T2's table,
`## Decisions`, `## Planning misses`, and the score with its `pass-score` comment. It marks the
pull request ready and sends the conducting session one line naming it and its head commit. That
ends its work. It never merges, never releases, and never runs `approval-queue`: the reminder hook
fires on `gh pr create`, and the executor passes over it, since the conducting session hands over.

The conducting session sends the pull request to Geoff in the one Pass 3 close packet, with the
standards and workstation pull requests. After his approve it merges this one first, releases the version
from a fresh clone per the `survey` skill's "Releasing a change" as Pass 2b leaves it (an
`[irreversible]` step in the packet), then runs the workstation pull request's `## Before merge`
check. It then runs `git -C /var/home/glw907/Projects/survey pull --ff-only`, and after the pull
removes this worktree and its branch (`worktree-refinement-3`, or the name `git worktree list`
shows) with `git worktree remove` and `git branch -d`, no force flag.

## Hosts

Survey changes nothing on a host by itself. Both hosts get the new style when the workstation pull
request, which vendors it, is pulled and stowed.
