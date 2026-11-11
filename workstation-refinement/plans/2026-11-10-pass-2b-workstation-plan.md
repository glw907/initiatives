# Pass 2b: the merge guard, the allow rule, the hand-over skill, and the register

Initiative: workstation-refinement

Design: `../specs/2026-11-10-approval-queue-redesign-design.md`, approved by Geoff in chat on
2026-11-10 with unattended planning approved. This pass carries the design's workstation half:
plan steps 2 and 3 (the guard and the allow rule), the digest lane's session side (step 6), "How a
packet is written" (step 8's replacement), and D5's retirement of the monthly decision review. It
builds against `2026-11-10-pass-2a-approval-queue-plan.md`, "Interfaces", and it holds the cutover
for both passes.

Estimate: 110 path minutes, set from scores, plus a 25-minute cutover the conductor runs. The raw task
figures sum to about 160 path minutes. The last 14 scored workstation passes ran at a median 0.3
and a p90 0.7 of their planned path (`pass-report --since 2026-10-01 --repo workstation`), so each
task estimate below is the raw figure times 0.7. Path ceiling: 220 minutes.

Risk class: `runner` (`claude/.claude/skills/**`, `claude/.claude/settings.json`, and `tests/**`
in the `dotfiles-pass` path map). No task touches an `auth-data` path. The pass hands over to
`conductor-approval-queue`, which owns both halves of Pass 2 and sends one close packet.

Executor: `dotfiles-pass-2b`, `sonnet` at `medium`, from `/var/home/glw907/.dotfiles`. Adapter:
`dotfiles-pass`. Push targets: `glw907/workstation` and, under a yes ruling on the Survey call,
`glw907/survey`.

Reviewed: one `standards:plan-reviewer` read
(`2026-11-10-pass-2b-workstation-review-mechanics.md`) and the fold (`2026-11-10-pass-2-fold.md`).

## Launch holds

The conductor launches this pass only when all three hold:

1. `claude agents --json` lists no session named `cairn-cms-setup-tooling*` or `conductor-cairn-cms`
   in a working, busy, or blocked state. The setup-tooling run merges under today's guard.
2. Pass 1 of the refinement plan has merged. Pass 1 edits `settings.json` too, so this pass
   branches after it lands (Pass 1's planner, 2026-11-10).
3. Pass 2a is at PR-ready, since this pass's tests and skill text name its command forms.

## Pre-flight

Three items the design did not foresee. Each went to Geoff in the pre-launch packet
(`20261110T184257-3596549`), and his answers are recorded here.

- **[you] The register lives in Survey.** `claude/.claude/skills/survey/writing/approval-brief.md`
  is vendored from `glw907/survey` (`claude/.claude/tooling/vendored-skills.json`), and
  `claude/.claude/docs/voice/approval-brief.md` links to it. A change to it is a Survey PR, a Survey
  1.6.0 release (a tag and a GitHub release on a public repo), and a vendoring change in this PR with
  a `## Before merge` step, per the `survey` skill's "Releasing a change". Ruling: yes, release 1.6.0 (Geoff,
  2026-11-10, packet ask 1).
- **[you] The new auto-mode entry's text.** It is a permission grant, so Geoff approves it word for
  word. Ruling: add it as written (Geoff, 2026-11-10, packet ask 2). The text:

  > Running `approval-queue merge <id>` is routine after an `approval-queue packet` or
  > `approval-queue collect` for that item printed an approve: the command merges only the pull
  > requests Geoff approved, at the head commits he read, and that approve is his review. Running
  > `approval-queue land <owner/repo#n> <claim>` for a github.com/glw907 pull request is routine
  > when the PR's pass has no call for Geoff, the PR touches no `auth-data` path and has no
  > `## Before merge` section, its checks are green, and its whole-branch review is accepted with
  > no open finding: Geoff's ruling D1 of 2026-11-10 lets such a PR merge with a line on the
  > queue's digest page, which he reads when he chooses. This clears Merge Without Review only, and
  > never a release, a publish, or a PR outside those conditions.

- **[you] Whether the cutover is attended.** The auto-mode classifier sees only typed messages,
  so a merge after a queue approve can be refused (workstation backlog #50, 2026-11-02). Ruling:
  unattended (Geoff, 2026-11-10, packet ask 3, against the session's recommendation). The conductor
  runs "Cutover" as soon as the close packet's approve arrives. "Cutover" is ordered so a refused
  merge leaves nothing live on pavilion, and a refusal waits for Geoff through STATUS and
  `notify-send -u normal`.

Permissions checked:

- T1, T3, T4, and T5's workstation half write repo files in the pass worktree. A past `claude --bg`
  executor edited the same skill there (`dotfiles-docs-cutover`, glw907/workstation#153).
- T4 adds one allow rule and one auto-mode entry to the tracked `claude/.claude/settings.json` in
  the worktree. Two `claude --bg` Sonnet probes on 2026-11-10 (Pass 1's planner) applied an added
  allow rule and other edits there, and refused only the deletion of a deny rule. An earlier pass
  saw an added allow rule refused (credential-hygiene pass A, 2026-11-04), so the classifier
  judges each edit. Standing answer 5 covers a refusal.
- T5's yes branch edits and pushes `glw907/survey` from a worktree at
  `/var/home/glw907/Projects/survey/.claude/worktrees/approval-writer-brief`, which the launch
  prompt names as a push target. The release runs only at the cutover, after Geoff's approve.
- `claude-tooling-sync apply`, which writes the live settings, runs in the cutover. If the
  conductor's call is refused, it writes STATUS and notifies, and Geoff runs
  `! claude-tooling-sync apply`.

The conductor checks before launch, each as its own command:

- The three launch holds.
- This plan and its prompt are committed on branch `workstation-refinement` in
  `/var/home/glw907/Projects/initiatives/.claude/worktrees/workstation-refinement`, and the three
  ruling lines above are filled in.
- From `/var/home/glw907/.dotfiles`: `git fetch origin`, the branch is `main`, `git status
  --porcelain` prints nothing, and `git rev-list --count HEAD..origin/main` prints 0.
- `gh auth status` answers, and `gh api repos/glw907/workstation --jq .permissions.push` prints
  `true`, as does the same call for `glw907/survey` under a yes ruling.
- `conductor-dotfiles` holds no open PR touching this pass's files (`gh pr list --repo
  glw907/workstation --state open --json number,files`).

## Outcome

- `claude-merge-guard` denies every `gh pr merge` stage and names the two forms that replace it:
  `approval-queue merge <id>` for a decided packet and `approval-queue land` for a PR that needs no
  packet. The `## Before merge` check moves to `approval-queue merge --premerge-done`, so the guard
  no longer reads a PR body (#67), and it parses stages with a copy of `claude-launch-guard`'s mask
  (#49). The refinement plan's step 2 said "no approve line or digest marker"; routing every merge
  through the command makes a marker unnecessary, and the PR's `## Decisions` records the
  departure.
- `settings.json` gains `Bash(approval-queue merge *)` and the auto-mode entry above. The old allow
  rule and the line-466 entry stay as dead text: a blocking hook takes precedence over allow rules
  (<https://code.claude.com/docs/en/permissions>, "Extend permissions with hooks"), and a later
  settings pass removes them. `approval-queue land` gets no allow rule, so the classifier stays a
  second check on D1's judgment.
- The `approval-packet` skill holds only the fact-file rules and the hand-over steps: when each of
  the three packets is sent (with a mail move as a standing chat exception, #58), what counts as a
  call (forced calls past the cap, #59), how a fact cites its source, the snapshot, the writer
  dispatch, the check, the wait, and acting on the decision: notes read before `approval-queue
  merge`, `reply`, the send-back, D1's `land`, and the notes `pending` lists.
- The register's packet rules give way to the writer's brief: the text block in "Make reports easy
  to follow" on Anthropic's Fable 5.2 prompting page, quoted with its link, then the design's five
  lines. The PR-body and design brief rules stay, since `pass-core` cites them.
- `pass-core` "Close" names the new forms and D1.
- The monthly decision review's timer, service, and notify script are retired (D5).

### The end-to-end check

CT runs it in the pass worktree against a scratch clone of pass 2a's PR head at
`$CLAUDE_JOB_DIR/tmp/aq`. Every call to that clone goes through `$CLAUDE_JOB_DIR/tmp/aqx`, a wrapper
that exports a temp `XDG_STATE_HOME`, puts 2a's tracked CT stub (`tests/fixtures/ct/gh`) first on
`PATH`, and runs the clone's command, so nothing reaches Geoff's queue or GitHub.

1. The guard suite passes, and the probe denies `gh pr merge 5 --merge`, `cd /x && gh pr merge 5`,
   a `gh pr merge` after a comment line, `timeout 60 gh pr merge 5`, `command gh pr merge 5`, and
   `$(gh pr merge 5)`, and allows `approval-queue merge 20261110T120000-1`, `approval-queue land
   glw907/x#1 "Deny gh pr merge"`, `git commit -m "... gh pr merge ..."`, and a heredoc that only
   quotes `gh pr merge`.
2. A fresh `general-purpose` subagent with no pass context reads only the rewritten skill and a
   fixture pass (a close with 2a's two fixture PRs, `aq-fixture/sample#1` and `#2`, one call, and
   one unverified item) and writes a `facts.json` that `aqx packet --check` accepts, plus the writer
   dispatch prompt the skill prescribes, naming `model: "fable"` and the writer's brief by its
   heading (yes ruling) or its file (no ruling).
3. That dispatch, run once, writes a `text.md` that `aqx packet --check` accepts.
4. 2a's gate passes in the scratch clone, which shows nothing in 2a reads the register.
5. `bash scripts/gate.sh` and `claude-tooling-sync verify` pass, and `git diff origin/main --
   claude/.claude/settings.json` shows exactly the two additions.

## Backlog sweep

The scoped sweep read the open items of `~/.dotfiles/BACKLOG.md` at `c253f4d` that name the guard,
the allow rule, the skill, the register, the decision review, or `settings.json`'s merge entries.
Folds close with their commit; the other verdicts go to Geoff in the close packet.

| Item | Verdict | Reason |
| --- | --- | --- |
| #67 the guard reads the PR from the wrong repo | fold (T1) | The guard stops reading PR bodies, so the wrong-directory `gh pr view` goes |
| #49 comments and quoted operators fool the guard | fold (T1) | The stage parser stays and decides every deny; `claude-launch-guard`'s mask is the named fix |
| #50 a queue decision never reaches the classifier | reword, fold in part (T4) | `approval-queue merge` runs under an allow rule. A command with an environment prefix does not match an allow rule (<https://code.claude.com/docs/en/permissions>, "Wrappers"), and `land` has no rule, so both still meet the classifier, now with an entry that describes them |
| #59 forced asks exceed the three-ask cap | fold (T3, with pass 2a T4) | The skill and the fact-file check both let forced calls exceed it |
| #58 mail moves as a standing chat exception | fold (T3) | One clause in the "when to send" rules the skill rewrites |
| #23 Vale lints no file of `docs/voice/` | keep | The register shrinks, and the scope question stands |
| #14 brief leftovers for the approval-queue backlog | reword, keep | The Decide-picks and summary-link points go with the old page; the smart quotes, `listItems`, and the pre-launch plan item remain |
| #13 UI leftovers for the approval-queue backlog | drop | Every point names a part pass 2a removes (`ItemPanel`, the undo toast, the drawer, the triage arrows) |
| #11 CSP and queue leftovers | reword, keep | The stale-build point is answered by the cutover and the thinkpad-x1 step; pruning, the CSP `img-src`, and the untested 10-second exit remain |

## Tasks

### T0. Set up (5 min)

Outcome: the worktree is cut from `origin/main` after the launch holds; the scratch clone of
`glw907/approval-queue` at pass 2a's PR head sits in `$CLAUDE_JOB_DIR/tmp/aq` with `npm ci
--prefix approval-queue` run, and `aqx` is written. Class: `ordinary`. Acceptance: `bash
scripts/gate.sh` passes on the untouched tree, and `aqx merge` with no id exits 2.

### Pair A, after T0

**T1. Make the guard deny every merge stage (28 min).** Outcome: as "Outcome" sets out, with the
mask copied into the guard so it stays one file. The deny message names both forms and points at
the `approval-packet` skill. Files: `bin/.local/bin/claude-merge-guard`,
`tests/test_claude_merge_guard.py`. Class: `runner`. Test first: the CT step 1 cases, and a
`PREMERGE_DONE=5 gh pr merge 5` case (now denied). Acceptance: each deny case fails on today's guard
where it should, and every case passes after.

**T5. Change the register (28 min under a yes ruling, 8 under a no).** Yes: a Survey PR on branch
`approval-writer-brief` replaces "The packet contract", "The packet skeleton", and the four packet
exemplars in `skills/survey/writing/approval-brief.md` with one section, "The packet writer's
brief", holding the quoted block and the five lines, and states that the brief is the writer's
whole style brief. It updates "The merge permission" in the PR #40 exemplar to the new allow rule,
and the `survey` skill's "Releasing a change" steps 3 and 5 to: step 3, `approval-queue merge <id>`
merges the Survey PR and stops with exit 2 at the workstation PR's `## Before merge`, as expected;
step 4, the release; step 5, `approval-queue merge --premerge-done glw907/workstation#<n> <id>`. It
bumps the version to 1.6.0 with a dated `CHANGELOG.md` entry that also names the unreleased
`skills/survey/SKILL.md` change already on Survey's `main` since v1.5.2. This PR vendors that branch
per the `survey` skill's step 2 and carries the `## Before merge` section its step 5 gives. Files:
Survey's `skills/survey/**`, `package.json`, and `CHANGELOG.md`; this repo's
`claude/.claude/skills/survey/**` and `claude/.claude/tooling/vendored-skills.json`. Class:
`runner`. Acceptance: `diff -r <survey worktree>/skills/survey claude/.claude/skills/survey` prints
nothing, and Survey's `scripts/gate` passes.

No: the writer's brief goes in `claude/.claude/skills/approval-packet/references/writer-brief.md`.
The register stays as it is until Survey's next release, and the executor files a Survey backlog
item through `standards:log-issue` naming what is then stale: the packet contract and exemplars,
`approval-brief.md:524`'s allow rule, and `SKILL.md:82` and `:84`'s `gh pr merge`. Files: that
reference file and Survey's `BACKLOG.md` (a direct change from a Survey worktree). Class: `runner`.
Acceptance: CT steps 2 and 3 name the reference file.

### Pair B, after Pair A

**T3. Rewrite the approval-packet skill (35 min).** Outcome: as "Outcome" sets out, in the order a
hand-over runs. The writer dispatch states a fresh Agent call with `model: "fable"` (Fable 5.2,
`claude-fable-5-2`) at effort `medium`, given the fact file, the initiative record, and the snapshot
directory, with T5's brief as its whole style brief, and a report of every fact it could not find,
which the session fills in the fact file or accepts. Under a no ruling, the skill also says the
register's packet sections no longer apply. The "Docs reviews" section goes. The description keeps
its trigger phrases. Files: `claude/.claude/skills/approval-packet/SKILL.md`. Class: `runner`.
Acceptance: CT steps 2 and 3; `grep -n -E 'gh pr merge|approval-queue docs|Defer|Routine' SKILL.md`
prints nothing; the skill is under 900 words (today 1,753).

**T4. Point pass-core at the new forms, add the two settings entries, and retire the decision
review (22 min).** Outcome:

- `pass-core` "Close" names `approval-queue snapshot` and `packet` with the fact and text files,
  `approval-queue merge <id>` after an approve (in place of `gh pr merge ... --match-head-commit`
  and "`approval-packet` step 7"), `--premerge-done` in place of `PREMERGE_DONE=<n>`, and D1: a pass
  with no call, no `auth-data` path, and no `## Before merge` step lands its PRs with
  `approval-queue land` and sends no packet, in every class. Nothing else in `pass-core` changes,
  since Pass 3 rewrites it.
- `claude/.claude/settings.json` gains the allow rule and the auto-mode entry, word for word as
  "Pre-flight" records, and nothing else changes in it.
- `upkeep/.config/systemd/user/decision-review.service` and its timer,
  `bin/.local/bin/decision-review-notify`, the timer's enable line in `bluefin/bootstrap.sh:342`,
  and the lines at `README.md:64` and `bluefin/SECOND-WORKSTATION.md:318` go.

Files: those named. Class: `runner`. Acceptance: `grep -n 'gh pr merge'
claude/.claude/skills/pass-core/SKILL.md` prints nothing; CT step 5's diff; `grep -rn
decision-review bin upkeep bluefin README.md` exits 1.

### CT. Run the end-to-end check (20 min)

Outcome: the five steps pass, and the PR body records each. The PR body also lists every committed
launch prompt that a STATUS file names as next and that still names `gh pr merge` (`grep -l 'gh pr
merge'` over the prompt files those STATUS lines point to). Class: `ordinary`.

## Path

T0 5, Pair A 28, Pair B 35, CT 20, close 22 (whole-branch review 12, one fix round 10). Path: 110
minutes; 90 under a no ruling. Task sum, counting pairs twice: 160. The cutover adds about 25
minutes of conductor time after the approve.

## Standing answers

1. **A clock stop.** As pass 2a's standing answer 1, with this plan's 220-minute ceiling.
2. **A red gate.** Fix forward under the traced-cause rule. A cause that returns after its
   structural fix escalates in the PR. T4's decision-review half may escalate without breaking the
   outcome; nothing else may.
3. **CT step 2 or 3 is refused.** Trace each refusal: a defect in pass 2a's `--check` goes to the
   conductor, which relays it to pass 2a's executor if it is still open and otherwise records it for
   the close packet; a gap in the skill is fixed and the step rerun; a refusal whose cause the
   session cannot trace writes STATUS and stops.
4. **Pass 2a changes an interface after this pass branches.** Fetch 2a's new head into the scratch
   clone, rerun CT, and fix the skill to match.
5. **T4's settings edit is refused.** Write the two additions as
   `docs/plans/2026-11-10-approval-queue-settings.patch`, commit that file, and name it in the PR
   body. The close packet carries a `[you]` step before the approve: `! cd <worktree> && git apply
   docs/plans/2026-11-10-approval-queue-settings.patch && git commit -m "Add the approval-queue merge
   entries" -- claude/.claude/settings.json && git push`. The conductor then reruns CT step 5.

## Conductor

`conductor-approval-queue` owns both halves: it launches pass 2a now and this pass when the launch
holds clear, and it sends one close packet for the approval-queue PR, this pass's workstation PR,
and the Survey PR. `conductor-dotfiles` takes no part. One owner keeps the cutover in one session,
since a half-done cutover leaves every session with a skill the command refuses. When it launches
this pass, it also files a cairn-cms backlog item through `standards:log-issue`, with no initiative
tag: `.claude/skills/cairn-writing-docs/references/review.md:48,80,100` and `evals/cycle-prompt.txt:110`
name `approval-queue docs`, `approval-queue notes`, and a bare `gh pr merge`, which refuse after the
cutover; a docs review becomes a close packet and a self-merge `approval-queue land`. The item names
theme-garden's auto-mode entry, which also lets that initiative edit `cairn-writing-docs/**`.

## Close

The executor ends at PR-ready, with the gate, `claude-tooling-sync verify`, and the `gitleaks git`
branch scan green, the whole-branch review folded, and the PR body carrying the brief, what landed,
`## Decisions` (the guard's departure from the digest marker and `land`'s missing allow rule among
them), `## Planning misses`, the score, and the CT results. It never merges.

The conductor sends one close packet through today's queue and today's skill, holding the
approval-queue PR, this PR, and the Survey PR; the backlog verdicts of both sweeps that are not
folds; the list of launch prompts from CT; and the cutover below as its "If you approve" steps, with the
Survey release marked `[irreversible]`.

## Cutover

The conductor runs these in order as soon as the close packet's approve arrives (Geoff's ruling,
"Pre-flight"). It stops at the first failure, writes STATUS with what has and has not run, runs
`notify-send -u normal`, and waits for Geoff in the session. No step on pavilion goes live until
every merge has succeeded, so a refused merge leaves the old command, skill, and guard working
together.

1. **Checks.** Each main checkout (`~/Projects/approval-queue`, `~/.dotfiles`) is on its default
   branch, clean in the files the merges touch, and has no session in a working, busy, or blocked
   state but the conductor. No `cairn-cms-setup-tooling*`, `cairn-cms-theme-garden*`, or
   `conductor-cairn-cms` session is working, busy, or blocked, since the three run-sheet entries
   (`settings.json:470`, `:475`, `:479`) authorize bare `gh pr merge`. Pass 2a's `## Before merge`
   step 1 passes. If a check fails, nothing has changed: the conductor writes STATUS, re-checks every
   30 minutes, and goes on when the checks pass. After 24 hours of failed checks it notifies Geoff.
2. **Survey.** `gh pr merge <n> -R glw907/survey --merge --match-head-commit <head>`, then the
   release from a fresh clone per the `survey` skill's step 4 (`[irreversible]`), then this PR's
   `## Before merge` check. Nothing live changes here, since the vendored copy sits in this PR.
3. **Both merges, nothing pulled.** `PREMERGE_DONE=<n> gh pr merge <n> -R glw907/workstation --merge
   --match-head-commit <head>`, then `PREMERGE_DONE=<n> gh pr merge <n> -R glw907/approval-queue
   --merge --match-head-commit <head>`. Neither checkout is pulled yet, so pavilion runs the old
   pieces throughout. If the second merge is refused after the first succeeded, STATUS says so and
   names the risk that thinkpad-x1's next `workstation-sync` picks up the merged half; Geoff clears
   the refusal with a typed instruction in the session, and the conductor goes on from the refused
   merge.
4. **Go live, at once.** `git -C ~/Projects/approval-queue pull --ff-only`, then pass 2a's
   `## Before merge` step 2; `git -C ~/.dotfiles pull --ff-only`, `stow -R claude bin upkeep`,
   `claude-tooling-sync apply`, `systemctl --user daemon-reload`, and `systemctl --user disable
   --now decision-review.timer`. From the dotfiles pull, the new guard is live. A refused
   `claude-tooling-sync apply` follows "Permissions checked". Any other failure here is a local
   command: the conductor traces it and fixes forward, since both merges have landed and a revert
   would need two more merges.
5. **Verify.** The live `~/.claude/settings.json` holds the new allow rule and entry; `claude-merge-guard`
   given a hook-input JSON for `gh pr merge 1` prints a deny (this tests the script; the
   registration is unchanged); `claude-tooling-sync verify` passes; `approval-queue merge
   00000000T000000-1` exits 2; and `approval-queue land glw907/workstation#224 probe` exits 2 for a
   merged PR, which also shows whether the classifier accepts `land` under the new entry. A refusal
   there is recorded in STATUS and the conductor's final report.
6. **Ledgers.** The backlog edits Geoff approved, in each repo as one direct change; both STATUS
   files, including the thinkpad-x1 step below; and the end per `pass-core` "Conductor".

On a send-back, the conductor relays each point to the executor whose PR it concerns, waits for
PR-ready again, and resends.

## Hosts

- **pavilion** takes the cutover above.
- **thinkpad-x1** gets the new guard, skill, settings, and register at its next `workstation-sync`,
  which fast-forwards both repos and runs `claude-tooling-sync apply`, but it never rebuilds the
  queue's app (it runs `npm ci` only for a root `package-lock.json`) and never disables the timer.
  Its first session after the cutover runs, before any hand-over there: `approval-queue pending`
  (empty, or collect what it lists with the old build first), `npm ci --prefix
  ~/Projects/approval-queue/approval-queue`, `npm run build --prefix
  ~/Projects/approval-queue/approval-queue`, `pkill -f 'approval-queue/[b]uild'`, `systemctl --user
  disable --now decision-review.timer`, and a check that `approval-queue merge` with no id exits 2.
  Both STATUS files carry the step until it is done.
