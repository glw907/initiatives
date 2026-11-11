# Pass 3, workstation: a shorter pass process and standing instructions

Initiative: workstation-refinement

Design: `../specs/2026-11-10-pass-3-process-design.md`, approved by Geoff in the Approval Queue on
2026-11-10 (item `20261110T203103-151901`, sha256 `685651f4…f803ab409`). The approve recorded no
choice on either `### Decide:` block, so this plan takes the recommended option on both: Survey
1.7.0 with the 600-word output style is vendored here, and the 9,000-word goal counts the executing
session. Geoff can reverse either in the close packet.

Estimate: 140 path minutes, the design's figure. The raw path figures below sum to 198, scaled by
the 0.7 ratio the design names. Path ceiling: 280 minutes of work.

Risk class: `runner` (skills, agents, the gate tools, and `settings.json`). No task touches an
`auth-data` path.

Executor: `dotfiles-refinement-3`, `claude-opus-5-5` at `medium`. Adapter: `dotfiles-pass`. Gate:
`bash scripts/gate.sh`, which is also the fast lane. The repo has no CI, so the gate is the only
verdict. Push target: `glw907/workstation`. The conducting session launches it from
`/var/home/glw907/.dotfiles` with:

    claude --bg --model claude-opus-5-5 --effort medium --name dotfiles-refinement-3 "$(cat /var/home/glw907/Projects/initiatives/.claude/worktrees/workstation-refinement/workstation-refinement/plans/2026-11-10-pass-3-workstation-prompt.txt)"

It takes no `--add-dir`, as the Survey and standards executors read the same record without one.
The conducting session then reads the job's `state.json`: `needs: "send a prompt to start"` is a
failed launch.

## Pre-flight

Reviewed: one `standards:plan-reviewer` read (`2026-11-10-pass-3-workstation-review-mechanics.md`),
folded by the planning session. `claude-launch-guard` does not find a plan under `plans/` (it looks
under `docs/plans/`), so it passes this launch without reading this line or the one below. The
conducting session reads both by eye before launch.

Nothing here is Geoff's before launch. He ran the design's `[you]` step, the new sign-in, on
2026-11-11. The close packet carries one more: on thinkpad-x1, pull and apply (see "Hosts").

Permissions checked: every task writes repo files in the pass worktree under
`/var/home/glw907/.dotfiles/.claude/worktrees/refinement-3` and pushes one branch to
`glw907/workstation`, which the launch prompt names. Pass 1's two `claude --bg` probes on
2026-11-10 applied edits in such a worktree to `claude/.claude/settings.json`,
`claude/.claude/CLAUDE.md`, and `pass-core`, and refused only a deleted deny rule. This pass
deletes one hook registration from `settings.json`, which no probe covered; standing answer 3
covers a refusal. It adds no allow rule and no `autoMode` entry, deletes no deny rule, and edits no
guard script (`claude-secret-guard`, `claude-merge-guard`, `claude-launch-guard`, `claude-block-pass`,
`claude-tierguard`, `claude-tail-guard`). No task reads a credential or writes a store. The
executor runs `claude -p` three times (one rule probe, two audits) and dispatches subagents; this
session ran both audits under `claude -p` on 2026-11-10. Auto-mode entry 1 covers skill edits under
an approved pass plan and excludes `CLAUDE.md`, and entry 3 asks for Geoff's approval in the
current session, so a refusal of the `CLAUDE.md` edit in T5 is possible. Standing answer 6 covers
it. It fetches one page of
`code.claude.com/docs`. It changes no GitHub repo setting: `delete_branch_on_merge` is the
conducting session's step after Geoff's approve.

The conducting session checks before launch, each as its own command:

- `conductor-approval-queue` has reported Pass 2's cutover done, and the Survey executor has
  reported its pull request ready, naming its branch and head commit.
- The anchors below are re-read against the post-cutover `origin/main` and corrected in this file,
  and the corrected plan, its prompt, and the role check are committed on branch
  `workstation-refinement`. A Pass 2b change that leaves a row of the design's two tables without a
  home is a design change and goes to Geoff as a packet before launch.
- From `/var/home/glw907/.dotfiles`: `git fetch origin`, the branch is `main`, `git status
  --porcelain` prints nothing, and `git rev-list --count HEAD..origin/main` prints 0.
- `pgrep -f /var/home/glw907/.dotfiles/.claude/worktrees/refinement-3` prints nothing, `claude
  agents --json` lists no live session whose directory is under `~/.dotfiles` other than sessions
  that only read, and `gh pr list -R glw907/workstation --state open` shows no pull request that
  touches `pass-core`, `claude/.claude/CLAUDE.md`, or `scripts/check.sh` other than #166. Four
  were open on 2026-11-11: #166, #131, #86, #85. #166 edits `pass-core/SKILL.md`,
  `scripts/check.sh`, and the `dotfiles-pass` adapter. Its last push was 2026-10-29, it conflicts
  with `main`, and no worktree or session holds its branch, so it does not hold the launch. The
  close packet raises it. #86 edits only `claude-tail-guard` and its test, which this pass leaves
  alone.
- `gh api repos/glw907/workstation --jq .permissions.push` prints `true`. For "Hosts" step 8,
  `gh api repos/glw907/<repo> --jq .permissions.admin` printed `true` for each of the thirteen
  repos on 2026-11-10.
- `claude -p "say ok" --model haiku` answers from `$CLAUDE_JOB_DIR/tmp` with no sign-in warning,
  since the executor runs `claude -p` in T5 and T13.
- Role-check keys 1 and 5 for the executor are read against the post-cutover `pass-core` and
  `approval-packet` and corrected where Pass 2b's text differs. Read on 2026-11-11: both stand,
  and planner key 1 now says "design packet", the new skill's word.

### Anchors, as of `f711e99`

Re-read on 2026-11-11 against `origin/main` at `f711e99`: Pass 2b merged as #227 (`8021d10`), and
one commit after it closes Pass 2's backlog folds and records the cutover in `docs/STATUS.md`.

- `pass-core/SKILL.md`: 5,775 words; headings at `:23` Lifecycle, `:101` Direct changes, `:120`
  Models, `:135` Execute, `:182` Judgment calls, `:206` Pairs, `:221` Gates, `:249` Clock stop,
  `:264` Conductor, `:300` Close, `:347` Plan review lens, `:353` Judgment calls and standing
  answers, `:365` Pre-flight and owner-only steps, `:399` Hosts and workstation config, `:407`
  Score, `:428` Ledgers, `:445` Scope, `:451` Launch prompt. Dated lines: 21.
- The design's ruling table cites lines of `7e05869`. A row it cites below `:312` now sits three
  lines lower: `:325` is `:328` and `:434` is `:437`. Pass 2b deleted the 2026-10-11 line the
  table cites at `:320` and wrote D1's rule at `:325-329`, dated 2026-11-10. That row and the
  `:325` row read "Changes under D1, as Pass 2 writes it", so both have their home in that
  paragraph, which T7 keeps word for word. T0's ledger has no left-column row for `:320` and
  gains one for the 2026-11-10 line.
- `claude/.claude/CLAUDE.md`: 1,761 words, 200 lines, 16 dated lines, 13 lines over 100 columns.
- `scripts/check.sh`: `:78` the clock-stop test, `:87-88` the context-budget test and check.
- `claude/.claude/settings.json`: the third `PostToolUse` entry, matcher `*`, command
  `claude-clock-stop` at `:324`.
- `claude/.claude/tooling/vendored-skills.json`: `survey` at `branch: v1.6.0` (`:29`), and a
  `vhs-cli-demos` row (`:87`).
- `.claude/skills/dotfiles-pass/SKILL.md:34`: the `runner` brace list names `claude-clock-stop`.
- `claude/.claude/docs/voice/approval-brief.md`, a symlink to the vendored Survey file: 3,742
  words. `:27` "The four rules", `:134` "The brief contract", `:192` "Exemplars", `:201` "The brief
  skeleton", and `:246` "A PR with nothing to decide (PR #40)", the pull request exemplar.
- `claude/.claude/agents/site-implementer.md`: `:69-70` "merge by PR", `:71-72` the one-executor
  check. `claude/.claude/skills/engine-consult/SKILL.md:111-113`: the copied one-executor check.
- `claude/.claude/skills/approval-packet/SKILL.md`: 884 words, rewritten by Pass 2b. It cites no
  `pass-core` step. Its step 10, "File follow-ups", carries what the design's table calls
  `approval-packet` "Follow-ups". This pass does not edit the file.
- `claude/.claude/skills/survey/**`: equal to Survey's `v1.6.0` tag (`diff -r` prints nothing).
  The Survey pull request's head, `cab258d` on branch `worktree-refinement-3`, differs from that
  tag under `skills/survey` only in `writing/writing-voice.md`, which is 600 words there.
- `docs/model-review/prompt.txt`: Pass 2b edited it, and it holds no "Planning misses" line.
- `BACKLOG.md`: #39 `:7`, #68 `:12`, #44 `:26`, #42 `:30`, #38 `:33`, #27 `:48`, #25 `:55`, #8
  `:82`, #9 `:85`, #57 `:91`, #61 `:99`, #62 `:102`, #63 `:105`, #66 `:108`, #47 `:123`, #12
  `:141`, #15 `:149`. `## Done` starts at `:170`.

## Outcome

An executing session loads about 7,300 words to run a pass. The design counted 18,300 at
`7e05869`, and Pass 2b's shorter `approval-packet` skill and register bring that to about 15,500
at `8021d10`. `claude-pass-load` counts the files the executor reads after this pass, and that set
measures about 11,400 on the unedited tree. Today's executor also reads the whole
`approval-packet` skill and the whole register, which make up the rest.
`pass-core` is 1,500 words or fewer with one reference file per role, the global `CLAUDE.md` is
120 lines or fewer, and the gate fails when any of them passes its cap or the executor's load
passes 9,000 words. The clock-stop hook is gone. Reviews follow the pass's class, a conductor runs
only when a design asks for one, and closing a pass removes its merged worktree and branch.

Every dated ruling in the pre-pass `pass-core` and `CLAUDE.md` stays, in the file the design's two
tables name, with its date. Three change as D1, D2, and D4 decided. No guard, no merge command, and
no permission rule changes.

### The end-to-end check

Three things, all in the pull request body:

1. The role check passes ten of ten for each role (`2026-11-10-pass-3-workstation-role-check.md`,
   task T12).
2. A ledger maps every dated ruling in the pre-pass `pass-core` and `CLAUDE.md` to its new file and
   line (T0 builds its left column before any edit; T12 fills the right).
3. `bin/.local/bin/claude-pass-load --check --root .` exits 0 and prints the executor's figure at
   9,000 or fewer.

## Backlog sweep

The design's scoped sweep, read at `7e05869`, is landed by T11. The cutover commit moved
five other items to `## Done` and changed none of the seventeen the sweep read. This pass folds #68 (in part), #9,
#27, #25, #47, #44, #15, #61, and #62. The standards pass folds #42 and the Survey pass #66, and
T11 closes both here once those pull requests are named. #63, #8, #38, #39, and #57 keep. #12 is
reworded and kept.

## Tasks

Paths are relative to the worktree root. "The design's table" means "Where each CLAUDE.md section
goes" or "Where each pass-core ruling goes", by the file in question.

Every tool this pass adds or changes is run as `bin/.local/bin/<tool>`, in a check, a test, and a
`scripts/check.sh` line alike. A bare name resolves to the copy stowed from the main checkout,
which lacks the new script or flag until the merge. Both new Python scripts carry a module
docstring and a docstring on each function, since `scripts/check-py-comments.sh` runs ruff's D
rules over them. A check that must be shown to fail is run against a scratch copy under
`$CLAUDE_JOB_DIR/tmp` or a temporary commit that is then reset, never `git stash`, whose stack
other sessions share. The task figures include about 1.5 minutes of gate run for each task; a wait
on the gate lock is extra.

**T0. Set up and take the before picture (5 min).** Outcome: the worktree `refinement-3` exists,
cut from the post-cutover `origin/main`. The executor saves three things under `$CLAUDE_JOB_DIR/tmp`
before any edit: `wc -w` and `wc -l` for every file in the design's "What each role loads" table;
the ledger's left column, one row for each dated line in `claude/.claude/CLAUDE.md` and
`claude/.claude/skills/pass-core/SKILL.md` (`grep -n -E '20[0-9]{2}-[0-9]{2}-[0-9]{2}'`), with the
rule in a few words; and the list of `pass-core` headings that anything cites. That list is the
quoted phrases from `grep -rhoE "pass-core\`?('s)?,? \"[^\"]+\""` over this tree,
`~/Projects/initiatives/*/plans/`, and each `~/Projects/*/docs/plans/` directory, kept only where
the phrase is a heading of today's `SKILL.md` (`grep -E '^##+ '`). The possessive form
(`pass-core's "Execute"`) is the commonest citation, and a quoted phrase that is no heading
("Plan", "Design") is dropped. Class: `ordinary`. Acceptance: `bash scripts/gate.sh` passes
on the untouched tree, and the three files exist and are not empty.

**T1. `claude-pass-load` (14 min).** Outcome: a new stdlib-only Python script,
`bin/.local/bin/claude-pass-load`, run as `python3 -I`. With no argument it prints, for each of the
three roles, the files the role loads with each word count, and the total. `--check` exits 1 with
`claude-pass-load: executor loads <n> words (limit 9000)` when the executor's total passes 9,000,
and 0 otherwise. `--root <tree>` reads the workstation files from that tree (the gate passes the
worktree), defaulting to `~/.dotfiles`. The role table sits at the top of the script and follows
the design's "What each role loads" paragraph, using cairn-cms as the case:

- Executor: `claude/.claude/CLAUDE.md`, `pass-core/SKILL.md`, `pass-core/references/executor.md`,
  `claude/.claude/skills/cairn-pass/SKILL.md`, the brief skeleton and one pull request exemplar
  from `claude/.claude/docs/voice/approval-brief.md` (counted by heading, from the heading line to
  the next heading of the same or higher level, where a line inside a fenced block is never a
  heading, since the skeleton and exemplars hold `#` lines in fences), and three files outside the
  repo:
  `~/Projects/cairn-cms/CLAUDE.md`, `~/Projects/cairn-cms/.claude/skills/cairn-running-passes/SKILL.md`,
  and `~/Projects/standards/plugins/standards/skills/running-passes/SKILL.md`.
- Planner: the executor's first two, `references/planner.md`, the vendored brainstorming skill's
  `SKILL.md`, `backlog-sweep` and `spec-plan-review` from the standards checkout, the
  `approval-packet` skill, and the register's "The four rules" and "The brief contract" sections.
- Conductor: the executor's first two and `references/conductor.md`.

A file outside the repo that is absent counts at a figure recorded beside its row and prints
`(not found, counted at <n>)`, so the gate gives one answer on both hosts. Under `--check`, an
absent file inside the tree, or a heading the register no longer has, exits 1 naming it. Without
`--check` an absent `references/*.md` counts 0 and prints `(not yet present)`, so the table prints
before T7. `tests/claude-pass-load.test.sh` builds a temp tree and proves five cases: under the
limit exits 0; over exits 1 with the message; an absent outside file is counted at its recorded
figure; an absent inside file exits 1 under `--check`; and a `#` line inside a fence does not end
a counted section. `scripts/check.sh` gains `run "claude-pass-load" bash
tests/claude-pass-load.test.sh` here, since the test builds its own tree. The `--check` line
waits for T7, since the real tree is over the limit until then. Files: the script, its test, and
`scripts/check.sh`. Class: `runner`. Acceptance: the test prints its `OK` line;
`bin/.local/bin/claude-pass-load --root .` prints an executor total above 9,000 on the unedited
tree, and `--check --root .` exits 1 there (so the check can fail); the gate passes.

**T2 and T3 are a pair** (disjoint files; neither touches `scripts/check.sh`). Each goes to one
subagent (`model: "sonnet"`, effort `medium`, `isolation: "worktree"`), which commits and never
pushes. The session merges both, registers both tests in `scripts/check.sh`, and runs the gate.

**T2. `claude-worktree-busy` (12 min).** Outcome: a new stdlib-only Python script,
`bin/.local/bin/claude-worktree-busy <path>`, per the design's "How each mechanism fails". It
exits 0 and prints nothing when the path is free. It exits 1 and prints one line naming the check
that hit when any of these holds:

- A process's command line (`/proc/*/cmdline`) holds the resolved path. The script's own process
  and its ancestors never count, since the caller's command line holds the path too.
- A row of `claude agents --json` has a `cwd` that is the path or a directory under it, matched by
  whole path components (`/x/refinement-3` never matches `/x/refinement-30`). A row may lack
  `status`, and an idle session stays listed, so every row counts. If `claude` is absent or its
  output does not parse, this check is skipped and says so on stderr.
- `git -C <path> status --porcelain` lists a file whose mtime is inside the last 60 minutes. A
  directory that is no git work tree skips this check.

The design names four checks. The script runs these three: a live workflow's session is a row of
the session list, and reading a status doc needs a reader, so that one stays a clause in
`CLAUDE.md`. The pull request's `## Decisions` records it. A path that is not a directory exits 2
with a usage line. `tests/claude-worktree-busy.test.sh` uses a temp git repo and a stub `claude`
first on `PATH`, whose output is built from one real row of `claude agents --json` with the ids
and paths replaced. It proves seven cases: free; a background `sleep` started with the path as an
argument; a stub row whose `cwd` is under the path; a stub row whose `cwd` only shares the path's
prefix, which is free; a fresh uncommitted file; an uncommitted file aged past 60 minutes with
`touch -d`, which is free; and a plain directory outside git, which is free. Files: the script and
its test. Class: `runner`. Acceptance: the test prints its `OK` line.

**T3. Stale auto-mode entries in `claude-tooling-sync verify` (15 min).** Outcome: `verify` prints
one section, "Auto-mode entries", after its present output. For each `autoMode.allow` entry of the
tracked `claude/.claude/settings.json` it finds the initiative: an `initiatives/<id>/` path in the
entry's text, else the entry's row in a new `claude/.claude/tooling/automode-initiatives.json`.
The map's keys are each entry's first 60 characters, and its values are an initiative id or
`standing` for an entry that belongs to none. It then reads `status:` from
`<projects_root>/initiatives/<id>/initiative.yaml` by a line match, with no YAML library. An entry
whose record is `done` or `withdrawn` prints `! entry <n> (<first 60 chars>): initiative <id> is
<status>`. An entry with no initiative in its text or the map, or whose record file is absent,
prints `? entry <n> (...): unknown record`. `standing` entries and live records print nothing but
a count. An entry that is no rule text, such as the literal `$defaults`, is skipped and keeps its
index. The exit status never changes for either line: removing an entry stays Geoff's call. The
executor fills the map only for an entry whose initiative it can read from the entry's text or
from the plan the entry describes, and leaves the rest to print as unknown. No `autoMode` entry is
added, edited, or removed. `tests/test_claude_tooling_sync.py` gains cases for a `done` record, a
`withdrawn` record, an active one, a mapped `standing` entry, and an unknown one, each asserting
the line and an unchanged exit status. Files: `bin/.local/bin/claude-tooling-sync`, the map, the
test file. Class: `runner`. Acceptance: the new cases pass under the gate's pytest step, and they fail
against `origin/main`'s `claude-tooling-sync` copied to a scratch path; `autoMode` is unchanged,
shown by one `python3 -I` command that loads `git show origin/main:claude/.claude/settings.json`
and the worktree's file and prints `True` for `a['autoMode'] == b['autoMode']`.

**T4. Retire the clock stop (10 min).** Outcome: nothing in the tree runs or cites the clock stop
as a live rule. Before deleting anything the executor fetches the hooks reference
(`https://code.claude.com/docs/en/hooks`) once and quotes in the pull request body what Claude
Code does when a `PostToolUse` hook's command exits non-zero other than 2, since a session that
snapshotted its hooks before the merge keeps the registration after the script is gone. Then, in
one commit:

- The third `PostToolUse` entry (matcher `*`, command `claude-clock-stop`) leaves
  `claude/.claude/settings.json`. Nothing else in that file changes.
- `bin/.local/bin/claude-clock-stop` and `tests/claude-clock-stop.test.sh` are deleted, and so is
  the `run "claude-clock-stop hook"` line of `scripts/check.sh`.
- `claude-clock-stop` leaves the `runner` brace list in `.claude/skills/dotfiles-pass/SKILL.md`,
  and `claude-pass-load` and `claude-worktree-busy` join it.
- `bluefin/git-excludes` keeps `.pass-task-clock`: a session launched before the merge may still
  write the file, and the line keeps it out of `git status`.

The `pass-core` and docs wording goes in T7 and T8. Files: as listed. Class: `runner`. Acceptance:
`git grep -n 'claude-clock-stop' -- . ':!docs' ':!BACKLOG.md' ':!claude/.claude/skills/pass-core'`
prints nothing (T7 repeats it without the `pass-core` exclusion); `python3 -I -c
"import json;print(len(json.load(open('claude/.claude/settings.json'))['hooks']['PostToolUse']))"`
prints 2 (3 before); `git diff origin/main --stat -- claude/.claude/settings.json` shows only
deletions; the gate passes. Standing answers 3 and 7 cover a refusal and a blocking hook. The
pull request body says a session live across the merge may print one `hook error` notice.

**T5. `CLAUDE.md` to 120 lines (25 min).** Outcome: `claude/.claude/CLAUDE.md` is 120 lines or
fewer and about 1,100 words, and holds each section as the design's table rules. Every one of the
sixteen dated rulings keeps its date, here or in the file the table names. Along with it:

- `claude/.claude/rules/cairn-family-ui.md`, new, with `paths:` frontmatter as a YAML block list
  holding `"**/*.svelte"`, the form `rules/vale.md` uses. It holds the DaisyUI-first rule and the
  visual-fidelity rule, with their dates, under a title line no other file holds.
- The cairn docs-voice path moves to `claude/.claude/skills/writing-voice/SKILL.md`, in its
  routing table or list.
- "One executor per worktree" becomes two lines naming `claude-worktree-busy`, keeping "when in
  doubt, ask rather than race" and the rule that two sessions never both close, merge, or release
  one branch.
- "The design in chat" becomes "the design packet". "Compact instructions" drops the clock file.
- `bin/.local/bin/claude-context-budget`: `CLAUDE_MD_LINE_CAP` defaults to 120, and its message
  and `tests/claude-context-budget.test.sh` follow (the test's 201-line case becomes 121, and a
  120-line file passes).

The new rule deploys at user level, through the `~/.claude/rules` symlink, and it is not live
until the merge. So the executor probes that load path once with the rule already there: in a
scratch directory under `$CLAUDE_JOB_DIR/tmp` holding a two-line `.vale.ini`, it runs `claude -p
--model sonnet` asking the session to read `.vale.ini` and then quote the title of any rule it
holds about Vale on this workstation, or say "none". The title of `rules/vale.md` passes. "none"
is standing answer 5. "Hosts" step 5 checks the new rule itself after the merge. Files: as listed. Class: `runner`. Acceptance:

- `wc -l claude/.claude/CLAUDE.md` prints 120 or fewer, and `bash bin/.local/bin/claude-context-budget
  claude/.claude/CLAUDE.md` exits 0 with the new cap. It exits 2 against the pre-pass file, saved
  as `$CLAUDE_JOB_DIR/tmp/pre/claude/.claude/CLAUDE.md`, since the script applies the cap only to
  a path ending `/claude/.claude/CLAUDE.md`.
- `awk 'length > 100' claude/.claude/CLAUDE.md | wc -l` prints 13 or fewer, today's count, so the
  cap is not met by unwrapping lines.
- Every date in the ledger's `CLAUDE.md` rows greps in the file the ledger names for it.
- `grep -c 'design in chat\|Fastmail is retired\|claude-md-archive' claude/.claude/CLAUDE.md`
  prints 0.
- The Secrets section's rules all remain: each of `secret-set.sh`, `secret-receive`, `claude-pass`,
  `pass-cli`, `pass-sitting`, `Proton Pass is the authoritative record`, and `no smartphone` still
  greps in `CLAUDE.md`.
- `python3 scripts/check-claude-refs.py check --root .` passes, and so does the gate.

**T6. Skill word caps in `claude-context-budget` (8 min).** Outcome: a `--skill-caps [--root
<tree>]` mode checks four files by `wc -w` over the whole file: `pass-core/SKILL.md` 1,500,
`references/executor.md` 900, `references/planner.md` 900, `references/conductor.md` 500. The caps
sit in one list in the script. Over a cap exits 1 with `<path> has <n> words (cap <cap>)`, one line
for each file over; an absent capped file exits 1 naming it. The test file gains cases for under,
over, and absent. `scripts/check.sh` gains its `run` line in T7's commit, since the tree is over
the caps until then. Files: the script and its test. Class: `runner`. Acceptance: the test passes;
`bin/.local/bin/claude-context-budget --skill-caps --root .` exits 1 on the tree as it stands, naming
`pass-core/SKILL.md` and the three absent references.

**T7. Split `pass-core` (40 min).** Outcome: `claude/.claude/skills/pass-core/SKILL.md` is 1,500
words or fewer and tells a session which one reference to read for its role.
`references/executor.md` (900 or fewer), `references/planner.md` (900), and
`references/conductor.md` (500) hold each role's rules, and `references/planning-samples.md` holds
the two quoted Anthropic samples with their links, which a planning dispatch cites by path. Every
row of the design's ruling table lands where the table says, with its date. The incident stories
go and each rule stays. The rules that change, each stated once:

- **Reviews by class**, as the design's table: no review before code on an `ordinary` pass, one
  `standards:plan-reviewer` read on `runner` and `auth-data`, one whole-branch
  `standards:diff-reviewer` at every close, and one `standards:web-auth-security-reviewer` read at
  an `auth-data` close. The review of each `auth-data` commit while CI runs ends. "Plan review
  lens" keeps its heading and points at `standards:spec-plan-review`.
- **Clock.** The "Clock stop" heading stays, since committed launch prompts cite it. Its body
  says that no file is written and nothing stops, and that at a task's end an actual over twice
  the estimate, read from commit times, adds one line to the pull request's `## Decisions` naming
  the estimate and the actual. A
  session whose prompt tells it to write `.pass-task-clock` may skip the file.
- **Conductor.** A conductor runs only when the design asks for one. Otherwise the executor closes
  the pass itself. The planner hand-off steps move to the conductor reference.
- **Close.** The session that merges pulls, then runs `git worktree remove` and `git branch -d`
  with no force flag. A dirty tree, an unmerged branch, or a live session in the worktree leaves
  it in place with one report line. An executor that merges its pull request leaves through
  `ExitWorktree` with removal. The merge rules themselves stay exactly as Pass 2b wrote them.
  These steps are stated once, in `SKILL.md` under "Close", and neither the executor nor the
  conductor reference repeats them, which keeps the conductor reference inside its cap.
- **Direct changes.** The section gains the design's one case: at Geoff's request naming the
  command, a direct change may add one `permissions.allow` rule for a gate, fast-lane, or test
  command the repo's adapter names, and the reply quotes the rule. A second rule, an `autoMode`
  entry, or any change to a deny rule is a pass.
- **Planning misses.** A miss is recorded in the pull request's `## Planning misses`. The fix
  waits for the monthly prune (T9) and is no longer landed before the hand-over.
- **Record commits, polish loops, dispatch prompts**, each in one or two sentences as the design's
  "How each mechanism fails" states them.
- The folded backlog items: #9 (the executor and conductor endings release a lid-switch hold),
  #27 (after `claude --bg`, read the job's `state.json`; `needs: "send a prompt to start"` is a
  failed launch; the prompt goes before `--add-dir`; a stray job ends with `claude stop <id>`),
  #25 (one sentence in the planner reference on reading a missed pass's final artifacts before
  designing the next), #47 (a design names the published practice and vendor docs it took), #44
  (a conductor's first step checks its row in `claude agents --json`, and a hand-over carries the
  exact `--name` line), and #15 (the probed list of refused git forms in a pair, with the `node`
  computed path).

Every heading in T0's cited-headings list remains a heading in `SKILL.md`, and "Lifecycle" keeps
its six numbered steps, so a step cited by number still resolves. The D1 paragraph Pass 2b wrote
under "Close" (`:325-329`) stays word for word. Two dated lines the design's
table has no row for keep a home: the spec path at `:13` stays in `SKILL.md`'s opening, and the
probe date at `:216` travels with #15's text to the executor reference. `scripts/check.sh` gains
two `run` lines: `bin/.local/bin/claude-context-budget --skill-caps --root .` and
`bin/.local/bin/claude-pass-load --check --root .`.
Files: the five `pass-core` files and `scripts/check.sh`. Class: `runner`. Acceptance:

- Both new `run` lines pass, and each fails against `origin/main`'s tree.
- Every heading in T0's list greps as `^##+ <heading>` in `SKILL.md`.
- T4's grep, run without its `pass-core` exclusion, prints nothing.
- Every date in the ledger's `pass-core` rows greps in the file the ledger names for it.
- `git grep -n 'claude-clock-stop\|notify-send' -- claude/.claude/skills/pass-core` shows no line
  that makes a clock stop a stop.
- The queue commands are byte-identical to `origin/main`'s. `PAT` is a backtick, the words
  `approval-queue ` with their space, any run of characters that are not a backtick, and a
  closing backtick, so only a command in code form counts. The executor saves `git show
  origin/main:claude/.claude/skills/pass-core/SKILL.md | grep -o "$PAT" | sort -u` and `grep -rhoe
  "$PAT" claude/.claude/skills/pass-core | sort -u` to two files under `$CLAUDE_JOB_DIR/tmp`, and
  `comm -23 <before> <after>` prints nothing. On `8021d10` the first file holds seven forms:
  `land`, `land <owner/repo#n> <claim>`, `merge`, `merge <id>`, `packet <initiative> <facts.json>
  <text.md>`, `snapshot <facts.json>`, and `triage`. `git grep -c 'gh pr merge' --
  claude/.claude/skills/pass-core` counts nothing, as on `origin/main`.
- The gate passes.

**T8. Adapters, skills, agents, and docs (18 min).** Outcome, one commit:

- `claude/.claude/skills/{cairn-pass,site-pass}/SKILL.md` and `.claude/skills/dotfiles-pass/SKILL.md`:
  the conventions a pair dispatch needs sit under one heading in each, so a dispatch cites the
  path and heading, and no clock-stop wording remains. An adapter line that cites a `pass-core`
  section still resolves.
- `engine-consult/SKILL.md:111-113`: the copied one-executor check becomes one line that runs
  `claude-worktree-busy`. `agents/site-implementer.md:71-72` takes the same line, and its `:69-70`
  says the dispatching session pushes and merges the cairn-cms docs branch (#62).
- `log-project/SKILL.md`: a pass writes its record once, when the planner commits the design,
  plan, and prompts; a status change still goes through this skill.
- `claude-infra/SKILL.md` and `docs/claude-tooling.md`: plans, pull request bodies, and skills are
  checked by the two save hooks only, and `prose-voice-reviewer` runs on published pages.
- `agents/prose-voice-reviewer.md`: its description and scope say published pages, and `:50-51`
  flags an em dash in developer docs only when it is spaced or overused (#61).
- `docs/unattended-work-guards.md`: a session that held a lid-switch lock releases it before it
  ends (#9).
- `approval-packet/SKILL.md` is not edited. After Pass 2b it cites no `pass-core` step.

Files: as listed, all under `claude/.claude/` but the dotfiles adapter. Class: `runner`.
Acceptance: `git grep -n -i 'clock stop\|clock-stop\|pass-task-clock' -- claude .claude` prints
only `pass-core`'s "Clock stop" section; `git grep -c 'claude-worktree-busy' -- claude` counts
`CLAUDE.md`, `engine-consult`, and `site-implementer`; `python3 scripts/check-claude-refs.py check
--root .` and `bin/.local/bin/claude-tooling-sync lint --root .` pass; the gate passes.

**T9. The monthly prune step (4 min).** Outcome: `docs/model-review/prompt.txt` gains one step, in
the file's present form. The review collects the month's `## Planning misses` entries from merged
pull requests, and for each one worth a rule proposes an edit to `pass-core/references/planner.md`
or the standards `plan-reviewer` agent in its proposed diff. Both files sit at their caps, so each
proposed addition names the line it removes. Files: `docs/model-review/prompt.txt`. Class:
`runner`. Acceptance: `grep -c 'Planning misses' docs/model-review/prompt.txt` prints 1 or more (0
before); the `model-review-notify` test still passes under the gate.

**T10. Vendor Survey 1.7.0 (8 min).** Outcome: `claude/.claude/skills/survey/**` equals the Survey
pull request's branch at the head the conducting session named, by the `survey` skill's "Releasing
a change" step 2 (`SKILL.md:76-81` on `8021d10`), run in this pass's worktree in place of the
`survey-<version>` worktree that step makes. The
`survey` entry in `vendored-skills.json` ends at `branch: v1.7.0` with the vendored commit, and
the `vhs-cli-demos` row is gone. The pull request body gains `## Before merge` with that skill's
step 5 check: `git -C "$R/survey" diff --quiet <vendored commit> v1.7.0 -- skills/survey`. Files:
`claude/.claude/skills/survey/**`, `claude/.claude/tooling/vendored-skills.json`. Class: `runner`.
Before it replaces anything, the executor diffs the present vendored copy against the Survey head
it was given. A line the vendored copy holds that the Survey head lacks, other than in
`writing/writing-voice.md`, is a local fix that vendoring would lose: standing answer 10. None is
expected, since the copy equals `v1.6.0`. Acceptance: `git -C /var/home/glw907/Projects/survey archive <named head> skills/survey`
unpacked under `$CLAUDE_JOB_DIR/tmp`, then `diff -r` of it against `claude/.claude/skills/survey`,
prints nothing (the live Survey worktree may move, so it is never the reference); `grep -rn
'docs/internal/' claude/.claude/skills/survey` prints nothing; `wc -w claude/.claude/skills/survey/writing/writing-voice.md`
prints 660 or fewer; `grep -c vhs-cli-demos claude/.claude/tooling/vendored-skills.json` prints 0;
`bin/.local/bin/claude-tooling-sync lint --root .` passes.

**T11. Backlog and STATUS (8 min).** Outcome: `BACKLOG.md` carries the sweep's verdicts by the
`standards:backlog-sweep` skill's "Landing the verdicts". #9, #27, #25, #47, #44, #15, #61, and #62
move to `## Done` naming this pull request. #42 and #66 move there naming the standards and Survey
pull requests the conducting session gave. #68 is reworded to what is left, with its
`claude-clock-stop` sentence out. #12 is reworded. #39 gains `*(swept <the run's date>)*`. #63,
#8, #38, #57, and #12 already carry the 2026-11-10 stamp and keep it. `docs/STATUS.md` gains a short paragraph on what Pass 3
changed, written fresh, with nothing copied from the initiative record. Files: `BACKLOG.md`,
`docs/STATUS.md`. Class: `ordinary`. Acceptance: each of the ten folded numbers greps as `\*\*#<n>\*\*` under
`## Done` and not above it (a bare `#25` also matches a pull request number); #39's line carries a
stamp; #68's line no longer holds `claude-clock-stop`; `git diff origin/main -- BACKLOG.md` shows
#12's line changed; the gate passes.

**T12. The role check and the ledger (20 min).** Outcome: the role check runs as its file sets
out, and each role passes ten of ten or the misses are listed. The ledger's right column is
filled: for each row, the new file and line, checked by a grep for the row's date in that file.
A ruling the design's table marks "merged" names the line that now carries it. Class: `runner`
(any fix it makes edits a skill). Acceptance: three tables and the ledger are in the pull request
body; no ledger row lacks a file and line; a fix round reruns T6's and T1's checks.

**T13. Run both audits again (8 min).** Outcome: from the worktree root, `timeout 900 claude -p
"/skill-doctor"` and `timeout 1500 claude -p "/doctor prompt-audit" --model sonnet`, each its own
Bash call with output saved under `$CLAUDE_JOB_DIR/tmp`. The pull request body compares each with
its before-report in `research/2026-11-10-pass-3-before/` of the plan's worktree: findings gone,
findings new, and counts. A new finding in a file this pass changed is fixed or answered in
`## Decisions`. Where an audit reads the live `~/.claude` tree and so cannot see the branch, the
body says so, and the conducting session runs it again after the merge. Class: `ordinary`.
Acceptance: both output files exist and are not empty, or the body names the exit status and the
last line of the one that failed.

## Path

T0 5, T1 14, the T2 and T3 pair 15 (12 and 15), T4 10, T5 25, T6 8, T7 40, T8 18, T9 4, T10 8, T11
8, T12 20, T13 8, close 15 (gate and scans 4, whole-branch review 6, one fix round 5). Raw path:
198 minutes. Scaled by 0.7: 139.

## Standing answers

The design's six apply. Those the executor can meet, and three this plan adds:

1. **A task passes twice its estimate.** One line in the pull request's `## Decisions`, and the
   run goes on. Work past the 280-minute ceiling goes in the pull request body and to the
   conducting session in one line, and the executor waits.
2. **A reference cannot hold its rules inside its cap.** It may pass the cap by up to 20 percent
   (1,080, 1,080, 600), with the new figure set in `claude-context-budget` and recorded in
   `## Decisions`. The caps on `pass-core/SKILL.md` (1,500 words) and `CLAUDE.md` (120 lines)
   never rise.
3. **Auto mode refuses the `settings.json` edit.** The executor does not try another form. It
   leaves `settings.json`, `claude-clock-stop`, its test, and its `scripts/check.sh` line in place,
   does the rest of T4, and puts the exact edit in the pull request body as a step for Geoff. The
   conducting session carries it into the close packet as a `[you]` step, and the four removals
   follow as a direct change once he has run it.
4. **A role check question still fails after three rounds.** It is listed in the pull request
   body and raised in the close packet.
5. **The rule probe in T5 answers "none".** The rule file stays, and its text also goes into the
   `site-pass` and `cairn-pass` adapters under one heading.
6. **Auto mode refuses any other edit this plan names** (a skill, `CLAUDE.md`, an agent, a
   script). The executor does not retry in another form or through another tool. It records the
   refusal and its message in the pull request body, sends the conducting session one line, and
   goes on with the tasks that do not depend on it. If the refused file is `CLAUDE.md`,
   `CLAUDE_MD_LINE_CAP` stays at 200, the rest of T5 lands, and the pull request body carries the
   proposed text in a collapsed block for the close packet to raise.
7. **The hooks reference says a failing `PostToolUse` command blocks the tool call.** The
   reference read on 2026-11-10 says the opposite: a command that exits non-zero other than 2 is a
   non-blocking error that shows a `hook error` notice, and the script is deleted outright on that
   reading. If the executor's fetch finds otherwise, `bin/.local/bin/claude-clock-stop` stays as a
   script whose whole body is `exit 0`, T4's and T7's greps exclude that path, and its removal is
   filed in the backlog for 14 days after the merge.
8. **The Survey branch moved after the conducting session named its head.** The executor vendors
   the head it was given and reports the mismatch in one line.
9. **A Pass 2b line and this plan disagree about a merge or hand-over rule.** Pass 2b's text
   stays. The executor notes the line in `## Decisions`.
10. **The vendored Survey copy holds a local fix the Survey head lacks.** The executor vendors the
    head, reapplies that line by hand, names the file and line in the pull request body and in a
    line to the conducting session, and T10's `diff -r` names the same lines and nothing else.

## Conductor

The conducting session is `start-claude-session`, the initiative's conductor by Geoff's word of
2026-11-10. No `conductor-workstation` takes part. The executor takes that session's cross-session
messages as instructions inside this plan and refuses any other session's. It never asks Geoff
anything.

## Close

After T13 the executor runs `bash scripts/gate.sh`, one `gitleaks git` scan of the branch's
commits, and `bin/.local/bin/claude-tooling-sync lint --root .`. `verify` reads
`~/.dotfiles`, the main checkout, and takes no `--root`, so here it proves nothing about the
branch. To show T3's section on the branch's real entries, the executor makes a scratch directory
under `$CLAUDE_JOB_DIR/tmp` holding one symlink, `.dotfiles`, to the worktree, runs
`bin/.local/bin/claude-tooling-sync verify --home <scratch> --projects-root /var/home/glw907/Projects`,
and copies only the "Auto-mode entries" section into the pull request body. The other sections
report drift against the empty scratch home and are ignored. The conducting session runs the real
`verify` after the merge ("Hosts" step 3). It dispatches one whole-branch
`standards:diff-reviewer` (`model: "opus"`, effort `medium`) against this plan, the role check, and
the design, folds its findings in one fix round that quotes each finding verbatim, and reruns the
gate. The pull request body opens with a `## Brief` per `~/.claude/docs/voice/approval-brief.md`
as Pass 2b leaves it, then carries: what landed with before and after word counts for each capped
file; the `claude-pass-load` output; the three role tables; the ledger; the audit comparison;
`## Before merge`; `## After merge` (the steps under "Hosts"); `## Decisions`; `## Planning
misses`; and the score with its `pass-score` comment. The body says once that this pass ran under
the pre-pass `pass-core`, with a conductor that merges, which the new text would not require. It marks the pull request ready and sends
the conducting session one line naming it, its head commit, and the gate's verdict. That ends its
work. It never merges and never runs `approval-queue`.

The conducting session sends the pull request to Geoff in the one Pass 3 close packet, with the
new `pass-core` and `CLAUDE.md` text in front of him. After his approve it runs `approval-queue merge <id>`, which merges Survey and standards and stops
with exit 2 at this pull request's `## Before merge`. It releases 1.7.0 from a fresh clone, runs
the check, and merges this pull request last with `approval-queue merge --premerge-done
glw907/workstation#<n> <id>`, as the `survey` skill's "Releasing a change" steps 3 to 5 set out.

## Hosts

After the merge the conducting session runs these on pavilion, each its own command:

1. `git -C ~/.dotfiles pull --ff-only`, then at once `claude-tooling-sync apply`, so the live
   `settings.json` loses the hook registration before the next session starts.
2. From `~/.dotfiles`: `stow -R bin` and `stow -R claude`.
3. `claude-tooling-sync verify` passes, and `command -v claude-clock-stop` prints nothing.
4. From `$CLAUDE_JOB_DIR/tmp`: `claude -p "/output-style"` lists `writing-voice (current)`.
5. From a scratch directory holding a three-line `x.svelte`: one `claude -p --model sonnet` run
   that reads the file and quotes the title line of `cairn-family-ui.md`, which the pull request
   body names. ecxc-ski is no use here, since its `CLAUDE.md` and design-system rule already
   speak of DaisyUI. A miss is reported to Geoff with the adapter change of standing answer 5 as
   a follow-up.
6. `ls ~/.local/state/claude-clock-stop` is read first, then the directory is removed if it
   exists (#68's part). It was absent or empty on pavilion on 2026-11-10.
7. `claude stop <id>` for `dotfiles-refinement-3`, whose idle session otherwise still lists the
   worktree as its directory, then `git worktree remove` and `git branch -d` for this pass's
   worktree and branch, no force flag.
8. `gh api -X PATCH repos/glw907/<repo> -F delete_branch_on_merge=true` for each repo that runs
   passes: `workstation`, `standards`, `survey`, `approval-queue`, `cairn-cms`, `cairn-themes`,
   `cairn-pub`, `ecxc-ski`, `907-life-legacy`, `aksailingclub-org`, `poplar`, `phonebook`, and
   `servers`. Each printed `false` on 2026-11-10, and the session holds admin on each. The close
   packet lists the thirteen. If auto mode refuses the call, the thirteen commands go to Geoff
   as one `[you]` step and the session does not try another form.

thinkpad-x1 takes the change through one `[you]` step in the close packet, run there in Ptyxis:

```bash
git -C ~/.dotfiles pull --ff-only && cd ~/.dotfiles && stow -R bin claude && claude-tooling-sync apply && claude-tooling-sync verify
```

Check: `verify` ends clean and `command -v claude-clock-stop` prints nothing. If
`~/.local/state/claude-clock-stop` exists there, `rm -r` removes it.
