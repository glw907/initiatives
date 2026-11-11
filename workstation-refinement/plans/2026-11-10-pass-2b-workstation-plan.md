# Pass 2b: the merge guard, the allow rule, the hand-over skill, and the register

Initiative: workstation-refinement

Design: `../specs/2026-11-10-approval-queue-redesign-design.md`, approved by Geoff in chat on
2026-11-10 with unattended planning approved. This pass carries the design's workstation half:
plan steps 2 and 3 (the guard and the allow rule), the digest lane's session side (step 6), and
"How a packet is written" (step 8's replacement). It builds against the interfaces in
`2026-11-10-pass-2a-approval-queue-plan.md`, "Interfaces".

Estimate: 120 path minutes, set from scores. The raw task figures sum to 170 path minutes. The last
14 scored workstation passes ran at a median 0.3 and a p90 0.7 of their planned path
(`pass-report --since 2026-10-01 --repo workstation`), so each task estimate below is the raw figure
times 0.7.

Risk class: `runner` (`claude/.claude/skills/**`, `claude/.claude/settings.json`, and `tests/**`
in the `dotfiles-pass` path map). No task touches an `auth-data` path. The pass hands over to
`conductor-approval-queue`, which owns both halves of Pass 2 and sends one close packet (see
"Conductor" below).

Executor: `dotfiles-pass-2b`, `sonnet` at `medium`, from `/var/home/glw907/.dotfiles`. Adapter:
`dotfiles-pass`. Push targets: `glw907/workstation` and, if Geoff rules yes on the Survey call,
`glw907/survey`.

Reviewed: one `standards:plan-reviewer` read and the fold
(`2026-11-10-pass-2b-workstation-review-mechanics.md`).

## Launch holds

The conductor launches this pass only when all three hold:

1. `claude agents --json` lists no session named `cairn-cms-setup-tooling*` or `conductor-cairn-cms`
   in a working state. The setup-tooling run merges under today's guard, and this pass replaces it.
2. Pass 1 of the refinement plan has merged, or has not launched and no `dotfiles-refinement-1*`
   executor is listed. Pass 1 edits `settings.json` too, so this pass branches after it lands
   (Pass 1's planner, 2026-11-10).
3. Pass 2a is at PR-ready, since this pass's tests and skill text name its command forms.

## Pre-flight

Two items the design did not foresee. Both went to Geoff in a pre-launch packet, and his answers
are recorded here before launch.

- **[you] The register lives in Survey.** `claude/.claude/skills/survey/writing/approval-brief.md`
  is vendored from `glw907/survey` (`claude/.claude/tooling/vendored-skills.json`), and
  `claude/.claude/docs/voice/approval-brief.md` links to it. A change to it is a Survey PR, a Survey
  release (a tag and a GitHub release on a public repo), and a vendoring change in this pass's PR
  with a `## Before merge` step, per the `survey` skill's "Releasing a change". The design said the
  workstation pass changes the register and named no third repo. Ruling: _(pending; recorded from
  the pre-launch packet)_. Check: this line names the ruling.
- **[you] The settings edit runs from Geoff's shell at cutover.** A background executor's auto
  mode refuses writes to Claude's settings (glw907/workstation#221: "A background executor's auto
  mode refuses writes to Claude's settings, so the planning session made these edits
  interactively"). T2 writes a tested script, and Geoff runs it once in the close sitting with `!
  bash <path>`. Check: the packet's steps name the command, and the conductor sees the commit it
  makes on `main`.

Permissions checked: T1, T3, T4, and T5 write repo files in the pass worktree, which a past
`claude --bg` executor in this repo did to the same skill (`dotfiles-docs-cutover`, which edited
`approval-packet/SKILL.md` and `pass-core`'s neighbors in glw907/workstation#153).
T2 writes a script and runs it only against a copy of `settings.json` in `$CLAUDE_JOB_DIR/tmp`,
never the tracked or the live file. T5's Survey branch is pushed to `glw907/survey` only under a yes
ruling, and the release runs at cutover after Geoff's approve, from a fresh clone, per the
`survey` skill. `claude-tooling-sync apply`, which writes the live settings, is in the [you]
script.

The conductor checks before launch, each as its own command:

- The three launch holds above.
- This plan and its prompt are committed on branch `workstation-refinement` in
  `/var/home/glw907/Projects/initiatives/.claude/worktrees/workstation-refinement`, and the Survey
  ruling line is filled in.
- From `/var/home/glw907/.dotfiles`: `git fetch origin`, the branch is `main`, `git status
  --porcelain` prints nothing, and `git rev-list --count HEAD..origin/main` prints 0.
- From `/var/home/glw907/Projects/survey` (yes ruling only): `git fetch origin` and `git rev-list
  --count HEAD..origin/main` prints 0.
- `gh auth status` answers.

## Outcome

- `claude-merge-guard` denies every `gh pr merge` stage and names the two forms that replace it:
  `approval-queue merge <id>` for a decided packet and `approval-queue land` for a PR that needs no
  packet. The `## Before merge` check moves to `approval-queue merge`, so the guard no longer reads
  a PR body (workstation #67 done) and parses stages with `claude-launch-guard`'s mask (#49).
- `settings.json` allows `Bash(approval-queue merge *)` in place of `Bash(gh pr merge *
  --match-head-commit *)`, and its merge entry in `autoMode` becomes one sentence about the two
  forms (D1's lane included). The three run-sheet entries stay; their initiatives remove them.
- The `approval-packet` skill holds only the fact-file rules and the hand-over steps: when each of
  the three packets is sent, what counts as a call, how a fact cites its source, the writer
  dispatch, the check, the wait, and acting on the decision (merge, replies, send-back, D1's
  `land`, digest notes).
- The register's packet rules give way to the writer's brief: the text block in "Make reports easy
  to follow" on Anthropic's Fable 5.2 prompting page, quoted with its link, then the design's five
  lines. The PR-body and design brief rules stay, since `pass-core` cites them.
- `pass-core` "Close" and the two Survey skill lines that name `gh pr merge` name the new forms.

### The end-to-end check

CT runs it in the pass worktree, with pass 2a's branch checked out in a scratch clone so the new
command forms exist.

1. The guard test suite passes, and the live-shape probe denies each of `gh pr merge 5 --merge`,
   `cd /x && gh pr merge 5`, and a `gh pr merge` after a comment line, and allows `approval-queue
   merge 20261110T120000-1` and a heredoc that only quotes `gh pr merge`.
2. A fresh `general-purpose` subagent with no pass context reads only the rewritten skill and a
   fixture pass (a close with two PRs, one call, and one unverified item) and produces a
   `facts.json` that pass 2a's `approval-queue packet --check` accepts, and a dispatch prompt that
   names `model: "fable"` and the register's writer section.
3. That dispatch, run once, writes a `text.md` that `--check` accepts.
4. `bash scripts/gate.sh` passes, and `claude-tooling-sync verify` passes.
5. T2's script, run against a copy of `settings.json`, produces exactly the two-entry diff the PR
   body shows, and a second run changes nothing.

## Backlog sweep

The scoped sweep read the open items of `~/.dotfiles/BACKLOG.md` at `c253f4d` that name the guard,
the allow rule, the skill, the register, or `settings.json`'s merge entries. Folds close with their
commit; the other verdicts go to Geoff in the close packet.

| Item | Verdict | Reason |
| --- | --- | --- |
| #67 the guard reads the PR from the wrong repo | fold (T1) | The guard stops reading PR bodies, so the wrong-directory `gh pr view` goes |
| #49 comments and quoted operators fool the guard | fold (T1) | The stage parser stays and decides every deny; `claude-launch-guard`'s mask is the named fix |
| #50 a queue decision never reaches the classifier | fold (T2) | `approval-queue merge` runs under an allow rule, so an approved merge no longer meets the classifier |
| #59 forced asks exceed the three-ask cap | fold (T3, with pass 2a T4) | The rewritten skill and the fact-file check both state that forced calls may exceed it |
| #58 mail moves as a standing chat exception | fold (T3) | One clause in the "when to send" rules the skill rewrites |
| #23 Vale lints no file of `docs/voice/` | keep | The register shrinks, and the scope question stands |
| #14 brief leftovers for the approval-queue backlog | reword, keep | The Decide-picks and summary-link points go with the old page; the smart quotes, `listItems`, and the pre-launch plan item remain |
| #13 UI leftovers for the approval-queue backlog | drop | Every point names a part pass 2a removes (`ItemPanel`, the undo toast, the drawer, the triage arrows) |
| #11 CSP and queue leftovers | reword, keep | The stale-build point is answered by pass 2a's cutover step; pruning, the CSP `img-src`, and the untested 10-second exit remain |

## Tasks

### T0. Set up (4 min)

Outcome: the worktree is cut from `origin/main` after the launch holds; a scratch clone of
`glw907/approval-queue` at pass 2a's PR head sits in `$CLAUDE_JOB_DIR/tmp/aq` with `npm ci` run.
Class: `ordinary`. Acceptance: `bash scripts/gate.sh` passes on the untouched tree, and
`$CLAUDE_JOB_DIR/tmp/aq/bin/.local/bin/approval-queue merge` with no id exits 2.

### Pair A, after T0

**T1. Make the guard deny every merge stage (25 min).** Outcome: as "Outcome" sets out. The deny
message names both forms and points at the `approval-packet` skill. Files:
`bin/.local/bin/claude-merge-guard`, `tests/test_claude_merge_guard.py`. Class: `runner` (its tests
are). Test first: cases for #49's comment line and quoted operator, #67's `cd` into another repo,
`PREMERGE_DONE=5 gh pr merge 5` (now denied: the prefix moves to `approval-queue merge`), and the
allowed heredoc. Acceptance: each case fails on the current guard where it should, and passes
after.

**T3. Rewrite the approval-packet skill (35 min).** Outcome: as "Outcome" sets out, in the order a
hand-over runs. The writer dispatch states: a fresh Agent call with `model: "fable"` (Fable 5.2,
`claude-fable-5-2`) at effort `medium`, given the fact file, the initiative record, and the snapshot
directory; the register's writer section as its whole style brief; and a report of every fact it
could not find, which the session fills in the fact file or accepts. The "Docs reviews" section
goes. The skill's description keeps its trigger phrases. Files:
`claude/.claude/skills/approval-packet/SKILL.md`. Class: `runner`. Acceptance: CT steps 2 and 3;
`grep -n -E 'gh pr merge|approval-queue docs|Defer|Routine' SKILL.md` prints nothing; the skill is
under 900 words (today 1,753).

### Pair B, after Pair A

**T2. Write and test the settings script (14 min).** Outcome: a script that edits a `settings.json`
it is given: it replaces the one allow rule and rewrites the one `autoMode` merge entry (the line
that opens "Merging a pull request with `gh pr merge <n> --merge`"), refusing when either target is
missing or appears twice; then, run with `--apply` from the main checkout, it commits
`claude/.claude/settings.json` alone, pushes to `origin main`, and runs `claude-tooling-sync
apply`. Files: `docs/plans/2026-11-10-approval-queue-cutover-settings.sh` and its test
`tests/approval-queue-cutover-settings.test.sh`. Class: `runner`. Whether the allow rule matches a
command with a `PREMERGE_DONE=<n>` prefix is unproven; a miss only sends that command to the
classifier, and the PR body says so. Acceptance: CT step 5; the test fails when either target is
absent from its fixture.

**T4. Point pass-core at the new forms (10 min).** Outcome: `pass-core` "Close" names `approval-queue
packet` with the fact and text files, `approval-queue merge <id>` after an approve (in place of `gh
pr merge ... --match-head-commit` and "`approval-packet` step 7"), the `## Before merge` prefix on
`approval-queue merge`, and D1: a pass with no call and no `auth-data` path lands its PRs with
`approval-queue land` and sends no packet, in every class. The sentence that has `claude-merge-guard`
refuse `gh pr merge <n>` until `PREMERGE_DONE=<n>` names the command instead. Nothing else in
`pass-core` changes (Pass 3 rewrites it). Files: `claude/.claude/skills/pass-core/SKILL.md`. Class:
`runner`. Acceptance: `grep -n 'gh pr merge' claude/.claude/skills/pass-core/SKILL.md` prints
nothing; the changed lines read against D1's wording in the refinement plan.

### T5. Change the register in Survey and vendor it (28 min)

Under a yes ruling. Outcome: a Survey PR on branch `approval-writer-brief` replaces "The packet
contract" and the four packet exemplars in `skills/survey/writing/approval-brief.md` with one
section, "The packet writer's brief", holding the quoted block and the five lines, and updates "The
merge permission" in the PR #40 exemplar and `skills/survey/SKILL.md` steps 3 and 5 to the new
forms. It bumps the version to 1.6.0 with a dated `CHANGELOG.md` entry. The workstation PR vendors
that branch per the `survey` skill's step 2 and carries the `## Before merge` section its step 5
gives. Files: the Survey repo's `skills/survey/**`, `package.json`, `CHANGELOG.md`; this repo's
`claude/.claude/skills/survey/**` and `claude/.claude/tooling/vendored-skills.json`. Class:
`runner`. Acceptance: `diff -r <survey worktree>/skills/survey claude/.claude/skills/survey`
prints nothing; Survey's `scripts/gate` passes; T3's skill names the section by its heading.

Under a no ruling. Outcome: the writer's brief goes in
`claude/.claude/skills/approval-packet/references/writer-brief.md`, T3's skill points the dispatch
there, and the register stays as it is until Survey's next monthly review, which the close packet
names. No Survey PR. Files: that reference file. Class: `runner`. Acceptance: the same CT steps.

### CT. Run the end-to-end check (17 min)

Outcome: the five steps pass, and the PR body records each. Class: `ordinary`.

## Path

T0 4, Pair A 35, Pair B 14, T5 28, CT 17, close 22 (whole-branch review 12, one fix round 10).
Path: 120 minutes. Task sum, counting pairs twice: 155.

## Standing answers

1. **A clock stop.** As pass 2a's standing answer 1.
2. **A red gate.** Fix forward under the traced-cause rule. T4 may escalate without breaking the
   outcome; T1, T2, and T3 may not.
3. **CT step 2's fresh agent produces a fact file `--check` refuses.** The refusal names a gap in
   the skill: fix the skill, up to three rounds, then escalate in the PR.
4. **Pass 2a changes an interface after this pass branches.** Merge pass 2a's head into the scratch
   clone, rerun CT, and fix the skill to match.

## Conductor

`conductor-approval-queue` owns both halves: it launches pass 2a now, launches this pass when the
launch holds clear, and sends one close packet for the approval-queue PR, this pass's workstation
PR, and the Survey PR. `conductor-dotfiles` takes no part; the conductor checks before this launch
that `conductor-dotfiles` holds no open PR touching this pass's files. One owner keeps the cutover
in one session, since a half-done cutover leaves every session with a skill that the command
refuses.

## Close and cutover

The executor ends at PR-ready, with the gate, `claude-tooling-sync verify`, and the `gitleaks git`
branch scan green, the whole-branch review folded, and the PR body carrying the brief, what landed,
`## Decisions`, `## Planning misses`, the score, and the CT results. It never merges.

The conductor sends one close packet through today's queue and today's skill, holding the three
PRs, the backlog verdicts of both sweeps, and one `[you]` step, the settings script. After an
approve, it runs the cutover in this order, and stops at the first failure:

1. Checks that both main checkouts can be pulled: each on its default branch, clean in the files
   the merges touch, and with no live session but the conductor (`claude agents --json`). It checks
   that no `cairn-cms-setup-tooling*` or `conductor-cairn-cms` session works, and runs pass 2a's
   `## Before merge` step 1. If any check fails, it merges nothing, writes STATUS, re-checks every
   30 minutes, and tells Geoff after 24 hours.
2. Merges the approval-queue PR with `gh pr merge <n> --merge --match-head-commit <head>`, pulls,
   and runs pass 2a's `## Before merge` step 2.
3. Under a yes ruling: merges the Survey PR the same way and releases 1.6.0 from a fresh clone per
   the `survey` skill's step 4, then runs this PR's `## Before merge` check.
4. Merges this PR with `PREMERGE_DONE=<n>` under today's guard, pulls `~/.dotfiles`, and runs
   `stow -R claude`. From this pull the new guard is live.
5. Tells Geoff the settings step is ready. Geoff runs `! bash
   /var/home/glw907/.dotfiles/docs/plans/2026-11-10-approval-queue-cutover-settings.sh --apply`.
6. Checks the result: the new allow rule is in the live `~/.claude/settings.json`; the guard denies
   `gh pr merge 1` through the live hook (piping a hook-input JSON to `claude-merge-guard`); and
   `approval-queue merge 00000000T000000-1` exits 2.
7. Files a cairn-cms backlog item through `standards:log-issue`, with no initiative tag:
   `.claude/skills/cairn-writing-docs/references/review.md` and `evals/cycle-prompt.txt` still name
   `approval-queue docs`, `approval-queue notes`, and a bare `gh pr merge`, which now refuse; a docs
   review goes through a close packet, and a self-merge through `approval-queue land`. The item
   rides cairn-cms's next pass.
8. Lands the backlog edits Geoff approved in both repos as one direct change each, updates both
   STATUS files, and ends per `pass-core` "Conductor".

On a send-back, the conductor relays the notes to the executor whose PR they concern, waits for
PR-ready again, and resends.
