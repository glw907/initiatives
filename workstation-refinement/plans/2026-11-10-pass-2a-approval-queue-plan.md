# Pass 2a: the Approval Queue command and app

Initiative: workstation-refinement

Design: `../specs/2026-11-10-approval-queue-redesign-design.md`, approved by Geoff in chat on
2026-11-10 with unattended planning approved. Its prototype,
`../specs/2026-11-10-approval-queue-redesign-prototype.html`, is the reference for layout and
behavior. The refinement plan's "Pass 2: Approval Queue" section gives the build order, D1, and D5.
The companion pass is `2026-11-10-pass-2b-workstation-plan.md`, which holds the cutover.

Estimate: 280 path minutes, set from scores. The raw task figures sum to about 560 path minutes.
The last eight approval-queue passes ran at a median 0.3 and a p90 0.4 of their planned path
(`pass-report --since 2026-10-01 --repo approval-queue`), so each task estimate below is the raw
figure times 0.5. That factor sits above the p90 because T7 and T8 are the largest UI tasks this
repo has run. The design carries no estimate (a design-session miss), and the planner's launch
prompt from Geoff's design session says to set the estimate from scores and state it here, so no
pre-launch packet carries it. Path ceiling: 560 minutes, the raw figure.

Risk class: `runner`. The command becomes the tool that performs every approved merge, which puts
it with the gate tools. No task touches an `auth-data` path, and no task touches a live account:
every `gh` call in tests and CT goes to a stub, and fixtures name the nonexistent owner
`aq-fixture`. The pass hands over to `conductor-approval-queue`, which sends one close packet for
this pass and pass 2b together.

Executor: `approval-queue-pass-2a`, `sonnet` at `medium`, from
`/var/home/glw907/Projects/approval-queue`. Push target: `glw907/approval-queue`.

Reviewed: one `standards:plan-reviewer` read
(`2026-11-10-pass-2a-approval-queue-review-mechanics.md`) and the fold
(`2026-11-10-pass-2-fold.md`).

## Pre-flight

Nothing for Geoff. The design names no owner step for this pass, and this plan adds none: Orca runs
muted from its debug log, as the 2026-10-24 polish pass ran it, and no task writes Claude's
settings, a credential, or a live account.

Permissions checked: every task writes only files in its worktree, a throwaway state directory
under the worktree's `tmp/`, and the PR branch. Pushes go to `glw907/approval-queue`, named in the
launch prompt. The gate, `npm`, `node`, Playwright, Orca, and the stubs ran under auto mode in the
polish and docs-friction passes. The one Fable dispatch in CT is an Agent call with `model:
"fable"`, an established dispatch (`claude/.claude/docs/fable-post-cutoff-system.md:27` in the
workstation repo).

The conductor checks each item just before launch, each as its own command. A cheap failure has
its answer beside it.

- This plan and its prompt are committed on branch `workstation-refinement` in
  `/var/home/glw907/Projects/initiatives/.claude/worktrees/workstation-refinement`: `git status
  --porcelain workstation-refinement/plans/` there prints nothing.
- From `/var/home/glw907/Projects/approval-queue`: `git fetch origin`, the branch is `main`, `git
  status --porcelain` prints nothing, and `git rev-list --count HEAD..origin/main` prints 0.
- `git check-ignore -q .claude/worktrees/x` and `git check-ignore -q tmp/x` succeed in that
  checkout. If either fails, append the path (`.claude/worktrees/` or `tmp/`) to the file `git
  rev-parse --path-format=absolute --git-path info/exclude` names, which every worktree shares.
- `claude agents --json` lists no session in a working, busy, or blocked state in
  `/var/home/glw907/Projects/approval-queue` or its worktrees other than the conductor and this
  plan's planner (`approval-queue-pass-2-plan`).
- `node`, `npm`, `jq`, `gh`, `git`, `python3`, and `orca` resolve, and `gh auth status` answers.
- Playwright resolves: `/var/home/glw907/.npm/_npx/9833c18b2d85bc59/node_modules/playwright-core`
  (1.66.0-alpha, chromium revision 1254) and
  `/var/home/glw907/.cache/ms-playwright/chromium-1254/chrome-linux64/chrome` both exist.
- The desktop session answers for Orca: `echo $WAYLAND_DISPLAY` prints a name, and `gdbus call
  --session --dest org.a11y.Bus --object-path /org/a11y/bus --method org.a11y.Bus.GetAddress` prints
  an address. If `pgrep -f '/usr/bin/[o]rca'` prints a pid, Orca belongs to Geoff: CT step 8
  records "not run" and the pass goes on.
- Ports 7941, 7943, 7945, and 7947 are free (`curl -sf http://127.0.0.1:<port>/` fails for each).
  A busy port is replaced by the next free odd port above 7947, recorded in the PR.

## Outcome

The design's outcome for the command and the app, plus the folded backlog items:

- `approval-queue merge <id>` merges each approved PR of a decided item at its pinned head and
  stops at the first failure. `approval-queue land` merges a PR that needs no packet and writes its
  digest line, and `approval-queue digest` records a merge already done.
- A packet is a fact file the session writes and a text file a fresh writer writes. The command
  snapshots each PR's diff, checks both files, refuses a claim whose line range is not in the
  snapshot, and waits for pending checks up to a cap.
- The packet page is one reading column with a notes margin and a short rail, in the section order
  the design gives, with "Decided for you" in the calls section. Notes attach to any selected text,
  prose or diff line, save as typed, and travel with an approve or a send-back.
- The board opens on the waiting packet and has a digest and a history.
- The docs kind, the single-`pr` kind, Defer, per-part verdicts, step controls, row notes, the old
  replies, amend reviews, the contents rail, and the monthly decision review's folder are gone.
- A waiting command that is stopped leaves its item for `collect` (#59, with #60 and #41).
- Nothing in this repo reads the workstation's brief register, so pass 2b can shrink it.

### The end-to-end check

CT runs it on a throwaway instance at port 7941, with every `gh` call going to the CT stub. Each
step that waits on a file polls for it for up to 15 seconds.

1. A Fable 5.2 agent (`model: "fable"`, effort `medium`) writes `text.md` for the fixture close
   packet from the fixture fact file, the fixture initiative record, and the snapshot, with the
   design's style brief (the Anthropic text block, fetched from the page the design links, then
   the five lines). `approval-queue packet --check` passes on it with no edit by the session. A
   refusal that names a defect in the writer's text is recorded in the PR body, and the session
   fixes the check only when the defect is the check's. If Fable is unavailable, the step is
   recorded as not run and retried once before close; it does not stop the pass.
2. The stop fixture queues, and the T7 and T9 visual-verifier grades stand for this step when no
   UI file changed after them; otherwise `standards:visual-verifier` grades the packet page
   against the prototype at 1440px in light and dark, and the digest and history pages at 1440px
   light, and finds no structural difference.
3. A Playwright script selects a sentence in the opening and a line in a claim's diff, writes a
   note on each, reloads, and finds both notes in the margin beside their passages.
4. The script approves with Ctrl+Enter. After the app's approve hold, the command prints a
   decision whose `notes` holds both notes with their anchors and whose `parts` holds each PR's
   pinned head.
5. `approval-queue merge <id>` calls `gh pr merge <n> --repo <r> --merge --match-head-commit
   <head>` once per PR in fact-file order, and a second run prints each PR as already merged and
   calls no merge.
6. A second fixture packet is sent back with one note. The resend with `--replies` shows the note
   answered in place, and a note whose quote was rewritten shows "This passage changed".
7. A waiting `approval-queue packet` killed with TERM leaves the item; the script approves it, and
   `approval-queue collect <id>` prints the decision.
8. Orca's debug log, muted, announces the "Add note" button, a call's options as radio buttons, and
   the decision bar's two buttons with their note counts. The Orca and Playwright commands are the
   polish plan's (`/var/home/glw907/Projects/initiatives/approval-queue/plans/2026-10-24-polish.md`,
   call 22: the `dconf` save and speech-off write, `setsid -f orca --debug-file <path>`, a headed
   Chromium with `--force-renderer-accessibility`, and the `dconf` restore).
9. Steps 3 to 6 also run from the keyboard alone in a second Playwright run: Tab reaches each
   control, `n` starts a note from a selection made with Shift and the arrow keys, and Escape
   clears a draft.

## Interfaces

These settle the design's "Left to the builder" points. A task may refine a field name; it records
the change in `## Decisions` and in the README.

**The fact file** (`facts.json`, written by the session). Keys: `kind` (`design`, `close`, or
`stop`), `title`, `reason` (stop only: why the pass paused, cited), `prs` (`owner/repo#n` in merge
order; none on a design packet), `design` and `plan` (design packet: `{repo, path}`; `plan`
optional), `held` (globs of paths the plan holds for Geoff), `calls`, `decidedForYou`, `steps`,
`notChecked`, and `reviews`. The initiative is the command's positional argument, not a key. A call
is `{question, rule, forced, options: [{label, consequence}], recommended, evidence: [{text,
source}]}`; `rule` is one of today's seven ask rules (`lib/packet.ts:95`), and `forced` marks a call
the rules force (a failing check, a `fix` or `escalate` verdict, a `## Before merge` section). At
most three unforced calls; forced calls may exceed the cap (workstation backlog #59). A
`decidedForYou` entry is a call with `applied` set to the option taken. A step is `{text, who}`,
`who` being `session` or `you`. A `notChecked` or `reviews` entry is `{text, source}`. Every
`source` is a path with a line, a URL, or `owner/repo#n`, as today's grammar requires.

**The text file** (`text.md`, written by the writer). A `# ` headline, then the opening paragraphs,
then `## Deep dive` (its first line is the closed line's sentence), `## Your calls` (an optional
paragraph, then one `### ` block per call in fact-file order, each with `Context:`, `Risk:`, and
`Recommendation:` paragraphs), `## Decided for you` (when the fact file has entries; one `### `
block each, with `Context:` and `Why:`), `## Not checked`, and `## What changed` (a lead paragraph,
then one bullet per claim ending in a citation `[owner/repo#n path:a-b]`, where `a-b` are new-side
line numbers in the snapshot). A design packet has no `## What changed`. The command takes the
status line, options, steps, files, and checks from the fact file and the fetch, never from the
text.

**The snapshot** (`approval-queue snapshot <facts.json>`). Writes `snapshot/` beside the fact file:
one `<owner>-<repo>-<n>.patch` per PR at its current head and `heads.json` (`[{ref, head}]`). When
`gh pr diff` fails with "the diff contains terminal escape sequences; pass --allow-escape-sequences
to output it anyway" (cli/cli `pkg/cmd/pr/diff/diff.go`), the command retries with
`--allow-escape-sequences` and stores the patch with C0 control bytes other than tab and newline
removed (#61).

**The item directory** (`items/<id>/`, written by `packet`, read by the app and `merge`):

| File | Writer | Shape |
| --- | --- | --- |
| `item.json` | command, last | `{id, kind: "packet", title, initiative, created, pid, pidStart, revises?}` |
| `facts.json`, `text.md` | command | Copies of the checked files |
| `snapshot/` | command | The checked snapshot, copied |
| `heads.json` | command | `[{ref, head}]`, the pinned heads; `merge` reads them |
| `prs/<k>.json` | command | `{ref, title, body, checks: [{name, bucket}], files: [{path, additions, deletions, rank}]}`, `rank` ordering held paths, workflows, and configuration first and tests and generated files last |
| `design.md`, `design.json` | command | Design packet: the copied design and `{sha256}` |
| `notes.json` | app | `[note]`, rewritten on each pause in typing |
| `decision.json` | app | The decision below |
| `stale.json` | command | `{ref, queued, now}` when a head moved |
| `replies.json` | command (`reply`) | The replies below |
| `merged.json` | command (`merge`) | `[{ref, head, at}]` |

A design or triage item keeps today's layout.

**The command forms.** `approval-queue snapshot <facts.json>`; `approval-queue packet [--check]
[--replies <replies.json>] <initiative> <facts.json> <text.md>` (reads `snapshot/` beside the fact
file); `approval-queue merge [--skip <owner/repo#n>]... [--premerge-done <owner/repo#n>]... <id>`;
`approval-queue land <owner/repo#n> <claim>`; `approval-queue digest <owner/repo#n> <claim>`;
`approval-queue reply <id | digest> <replies.json>`; and the kept `withdraw`, `pending`, `collect`,
`design`, and `triage` forms. A retired form (`docs`, `notes`, `pr`, or an old-grammar packet file)
exits 2 with one line naming its replacement in the `approval-packet` skill. Tool failures exit 1
and print the `gh` error (#55, reworded). `--check` reports pending checks and does not wait.

**merge.** Refuses (exit 2) an item that is not decided, not an approve, marked out of date, or a
design packet ("no pull requests to merge"). For each PR in `heads.json` order, not skipped: it
reads `gh pr view --json state,headRefOid,body`; a PR already MERGED at the pinned head counts as
merged; a body with `## Before merge` needs that PR in `--premerge-done`, or the command stops with
exit 2 and prints the section; otherwise it runs `gh pr merge <n> --repo <r> --merge
--match-head-commit <head>`. It appends to `merged.json` after each success. It stops at the first
failure with exit 1 and prints one JSON line listing merged, failed, skipped, and not reached.

**land and digest.** `land` refuses (exit 2) a PR in a waiting item, a closed PR, a body with
`## Before merge`, or a failing check; it waits for pending checks up to the cap; then it merges at
the head it read, with `--match-head-commit`, and appends `{time, ref, head, claim, lane: "land"}`
to `digest.jsonl` in the state directory. `digest` refuses an open PR and appends the same line
with `lane: "record"`. Neither judges a PR's class: the session does, under D1.

**Pending checks.** `packet` and `land` poll a PR whose checks are pending every 30 seconds for up
to 15 minutes, then refuse. A failing check refuses at once. `APPROVAL_QUEUE_POLL_S` and
`APPROVAL_QUEUE_POLL_MAX_S` override the two figures, for tests only.

**The decision** (`decision.json`; printed by the command with heads joined). `{decision: "approve"
| "reject", calls: [{call, choice, changed}], decidedForYou: [{call, choice, changed}], notes:
[note]}`, where `call` counts from 1 in fact-file order. The command adds `parts: [{ref, head}]` (or
`{ref, sha256}` for a design) from the item directory. The approve and send-back posts carry the
notes; the server writes `notes.json` from the post, then `decision.json` with the same notes, so a
note typed just before Ctrl+Enter is kept. A reject with no note is refused. A note is `{id, text,
anchor}`. A prose anchor is `{section, quote, prefix, suffix, from, to}`: `from` and `to` index the
section's rendered `textContent` with LF line endings, end exclusive. A diff anchor is `{pr, file,
side, line, text}` at the pinned head. A note on the whole packet has `anchor: null`.

**Out of date.** The approve action reads each pinned head with `gh pr view --json headRefOid`
(10-second timeout per PR) and refuses with 409 on a mismatch, or with 503 when `gh` fails; a
design whose file hash changed refuses the same way. The waiting command, or a `collect`, also polls
every 60 seconds (`APPROVAL_QUEUE_POLL_S` overrides it) and writes `stale.json`, which the page
shows as "Out of date" before Geoff presses anything. `merge` checks heads again, and
`--match-head-commit` makes GitHub refuse a moved head in any case.

**Replies.** `approval-queue reply <id> <replies.json>` stores `[{note, outcome, text, ref}]` on a
decided item, `outcome` one of `fixed`, `filed`, or `answered`; `ref` (a commit or a backlog item)
is required for `fixed` and `filed`. A resend after a send-back passes the same shape with
`--replies`, and the command refuses a resend that leaves a note of the sent-back item unanswered.
History and the digest show each reply beside its note.

**Revisions.** The command finds the sent-back item by its PR refs, or by `design.{repo, path}` for
a design packet, and stores `revises: {item, revision}`. The app carries the earlier notes into the
margin with their replies, marks each paragraph of `text.md` that differs from the earlier text,
and labels a note whose quote no longer occurs "This passage changed".

**pending.** Beside today's lines, it prints `<id>\tnotes\t<count>\t<title>` for a decided packet
with notes and no reply to each, and `digest\tdigest-notes\t<count>\t-` when a digest note has no
reply. `reply digest <replies.json>` answers digest notes, which the app stores in
`digest-notes.json` with ids `D<n>`. Pass 2b's skill tells a session to answer the notes `pending`
lists for its repos before it hands over.

**The fold log.** The app appends `{time, item, fold}` to `folds.jsonl` in the state directory
each time a fold opens.

**The approve hold.** Today's 5-second hold before an approve posts stays as it is (the design does
not remove it), so #38 stays open.

**Existing items.** History lists every decided item. One stored in an old shape opens as its title,
kind, decision, date, and stored packet or brief text, read-only. The cutover needs no undecided
item in the queue (pass 2b, "Cutover").

**Where the writer runs.** The hand-over skill dispatches it (pass 2b), so the command never starts
a model. That keeps the command testable with stubs, and it matches the test, which ran the writer
as a subagent.

## Commands in a worktree

The polish and docs-friction passes lost rewrites to the worktree guard, so:

- In the session, every command is one plain command: a `cd <dir>` alone, then each command alone.
  No `&&`, no `;`, no inline environment assignment, and no `git -C` into a worktree.
- A subagent's Bash calls do not keep a `cd`, so a subagent uses absolute paths and its own
  isolated worktree as the default directory, runs `npm ci --prefix <its worktree>/approval-queue`
  first, and runs the gate as `bash <its worktree>/scripts/gate.sh`.
- Throwaway instances run through the wrappers T0 writes in the pass worktree's `tmp/`, called by
  absolute path. `aq-start <port>` builds with `APPROVAL_QUEUE_PORT=<port>`, since the port is fixed
  at build time (`vite.config.ts:8`, `hooks.server.ts:6`), sets `XDG_STATE_HOME` to
  `tmp/state-<port>`, puts the stub first on `PATH`, checks that `command -v gh` is the stub, starts
  the server, and writes its pid to `tmp/state-<port>/pid`. `aq-stop <port>` kills that pid only,
  never by pattern, since Geoff's queue runs as `node .../approval-queue/build`.
- Each worktree builds and serves one port: the pass worktree 7941, the T3 pair 7943, the T6 pair
  7945, and the T9 pair 7947.
- Every subagent dispatch runs from the pass worktree, since `isolation: "worktree"` cuts from the
  session's current directory.
- The session runs `bash scripts/gate.sh` before each task's commit, and each task report names the
  gate verdict.

## Scope guard

Every subagent prompt carries the two samples from `pass-core` "Lifecycle" step 1, quoted in full.

Out of scope: the design's non-goals (a code review tool, a phone layout, a change to what needs
approval), the guard, the allow rule, the skill, and the register (pass 2b), the decision-review
timer and its notify script (pass 2b), and the PostToolUse registration of the reminder hook in
`settings.json` (Pass 1). Work found mid-task goes to `BACKLOG.md` through `standards:log-issue`
and the PR body, never into a task.

## Backlog sweep

The scoped sweep read all 16 open items of `~/Projects/approval-queue/BACKLOG.md` at `4862322`.
The pass edits only the folded items, each closed with its commit when the pass merges, following
the planner's launch prompt ("Make no backlog edit except a fold; the close packet carries the
others for Geoff"). Every other verdict goes to Geoff in the close packet.

| Item | Verdict | Reason |
| --- | --- | --- |
| #61 escape-bearing diff refused | fold (T5) | The snapshot fetch must not exit 1 on such a diff |
| #60 two approved packets lost their decision | duplicate of #59 | Both item directories show `retire_item`'s leavings: no `item.json`, no `decision.json` |
| #59 a stopped waiter retires its item | fold (T1) | The design's "a fresh session collects them" is false until it lands; `merge` reads the same decision |
| #58 docs review page controls | drop | Removed with the docs kind |
| #57 docs review comment edges | drop | Removed with the docs kind; the localStorage half is already fixed at `held.svelte.ts:213` |
| #56 `readReplies` duplicates a read | drop | Removed with the docs kind |
| #55 tool-failure exit codes | reword, fold (T2, T5) | The docs half goes; the packet fetch and `merge` keep the exit-code half |
| #51 refusal on the rail, bad `refused.json` | drop | Only the docs path writes `refused.json`, and the rail is replaced. T9 keeps a bad sidecar from hiding a history row |
| #50 `collect` writes `refused.json` beside a logged approve | drop | Docs-only. T2 makes a `merge` rerun idempotent, its lesson |
| #49 a malformed decision stays in `pending`; `withdraw` refuses a decided item | reword, keep | Cut to: "`withdraw` refuses a decided item (`approval-queue:56`), and a packet decision the command rejects as malformed stays in `pending` with nothing to clear it." Not in the design |
| #43 the approve 410 race has no test | reword, fold (T6) | Cut to the read-to-write race, which the rewritten approve action tests |
| #42 small cues from the polish pass | drop | The rail, Defer, and per-part controls go; target size is in T7's acceptance |
| #41 `collect` racing the app's back-off | fold (T1, with #59) | Same lines as #59 |
| #39 design tables and headings | fold (T7) | A design packet renders the whole design, and designs carry tables |
| #38 Undo toast keys | keep | The approve hold stays, so the item is unchanged |
| #37 NVDA check of CodeMirror notes | drop | The editor goes; CT re-runs Orca on the new margin |

The scoped sweep covered every open item, so no full sweep is due. Pass 1's planner handed this
pass the reminder hook's row ("The approval-queue reminder shrinks to one line and runs only on
`gh pr create`", 927 bytes on each of 488 fires). It lives in this repo, so T10 carries it.

## Tasks

Estimates are scaled (see the header). "Pair" tasks have disjoint files and run as two subagents.
Each test-first case is run red before its fix, and the task report records the red run.

### T0. Set up and render the references (15 min)

Outcome: the worktree is set up, `npm ci --prefix approval-queue` has run, `tmp/` holds the
wrappers and a `pw/` link to the pre-flight's `playwright-core`, and the CT `gh` stub is tracked at
`tests/fixtures/ct/gh`, since pass 2b's CT reuses it (it logs argv, serves `aq-fixture/sample#1`
and `#2`, and can emit the escape-sequence error). The prototype's
three views (`#v-packet`, `#v-digest`, `#v-history`) are rendered at 1440px into `tmp/refs/`, each
view activated by its script and the packet view set to its "Fable 5.2, unedited" wording, light
and dark (`colorScheme: 'dark'`). The session invokes `standards:visual-fidelity` before any UI
task and `standards:daisyui` before T7. Files: `tmp/**` (excluded from git) and
`tests/fixtures/ct/**`. Class: `ordinary`.
Acceptance: `bash scripts/gate.sh` passes on the untouched tree, and `tmp/refs/` holds six PNGs
with six distinct `sha256sum` values.

### T1. Leave a stopped waiter's item for collect, and retire the command's dead forms (25 min)

Outcome: a TERM, HUP, or INT ends the wait and leaves `item.json` and any later `decision.json`.
Only `withdraw` retires an item, through a marker the exit trap checks (#59). The `collect` and
`withdraw` race of #41 is closed on the new path. The command's `docs`, `notes`, `pr`, Defer,
amend, and refused-state code goes; each retired form exits 2 naming its replacement.
`tests/docs.test.sh` goes. Files: `bin/.local/bin/approval-queue`, `tests/lifecycle.test.sh`,
`tests/approval-queue.test.sh`, `tests/packet.test.sh` (its `pr` case at line 403),
`tests/docs.test.sh`, `tests/collect-check.sh`. Class: `runner`. Test first: a lifecycle case that
sends TERM to a waiting `design` item, then writes `decision.json`, then runs `collect`, fails on
the current code; a case where `collect` and `withdraw` race on a decided item ends with the
decision kept (#41). Acceptance: both cases pass; a `withdraw` of a waiting item still retires it;
`approval-queue docs x y z` exits 2 with the replacement line; the gate passes.

### Pair A, after T1

**T2. Add merge, land, and digest (28 min).** Outcome: the three forms as "Interfaces" sets out,
with the exit-code half of #55, reading the item directory table's `heads.json`, `stale.json`, and
`merged.json`. Files: `bin/.local/bin/approval-queue` (new sections only), `tests/merge.test.sh`
(new, with its own stub and a hand-written item directory in the table's layout). Class: `runner`.
Test first: an approved item with two PRs merges both in order at the stored heads; a stub failure
on the first stops with exit 1 and leaves the second not reached; a rerun after success calls no
merge; a PR the stub reports MERGED at the pinned head counts as merged with no call; a `## Before
merge` body without `--premerge-done` stops with exit 2; `--skip` leaves its PR unmerged and listed;
a reject, an undecided item, an item with `stale.json`, and a design packet each exit 2; `land` on a
PR in a waiting item exits 2, and on a clean PR merges with `--match-head-commit` and appends one
digest line; `digest` on an open PR exits 2. Acceptance: every case passes and was red first.

**T3. Remove the retired app parts (22 min).** Outcome: the app loses the docs view and editor,
Defer, the single-`pr` view, per-part verdicts, step controls, row notes, the contents rail, and the
CodeMirror and `@lezer` dependencies. `lib/editor/comments.ts` and `lib/editor/margin.ts` move,
with their tests, to `lib/anchors.ts` and `lib/margin-stack.ts` for T8. `docs/decision-review/`
goes. The board and item route keep serving packets, designs, and triage in their current look
until T7. Files: `approval-queue/src/**` (removals, the two moves, and the imports they break),
`approval-queue/package.json`, `approval-queue/package-lock.json`, `docs/decision-review/**`.
Class: `ordinary`. Acceptance: `npm run check` and `npm test` pass; `grep -n -e codemirror -e lezer
approval-queue/package.json` exits 1; on a throwaway instance at 7943, `curl -sf
http://127.0.0.1:7943/item/<id>` for an old-grammar packet fixture returns 200 with the fixture's
headline in the body.

### T4. Write the fact-file and text grammar and its check (30 min)

Outcome: a new module, `lib/facts.ts`, parses `facts.json` and `text.md` as "Interfaces" sets out
and refuses each broken rule with one line, and `check-brief.ts facts` checks the pair. The old
`lib/packet.ts` stays untouched until T7 removes its last caller. The design and triage brief
checks stay. Fixtures in `approval-queue/src/lib/fixtures/`: a design, a close, and a stop pair
(the stop pair carries the prototype's 9 November content, for T7's grade), plus the kept design
and triage briefs. `tests/approval-queue.test.sh` reads those fixtures in place of `REGISTER`, and
`scripts/gate.sh` loses its register comment. Refusal lines from the new module point at the
`approval-packet` skill. Files: `approval-queue/src/lib/facts.ts` and `facts.test.ts` (new),
`approval-queue/src/check-brief.ts`, `approval-queue/src/lib/fixtures/**`,
`tests/approval-queue.test.sh`, `scripts/gate.sh`. Class: `runner`. Test first: a close fixture
with a fourth unforced call is refused, and with a fourth forced call passes; a claim with no
citation is refused; a `text.md` missing `## Your calls` when the fact file has calls is refused.
Acceptance: those cases pass, and the gate passes with `REGISTER` unset.

### Pair B, after T4

**T5. Rebuild the command's packet path (30 min).** Outcome: `snapshot`, `packet`, `reply`, and
`pending` as "Interfaces" sets out: #61's fallback, the pending-check wait, the claim range check,
the item directory table's files, the head poll that writes `stale.json`, the revision with
`--replies`, the extended `pending`, and the decision print and log lines with notes and heads. The
old-grammar path goes, and the `register` line at `approval-queue:248` with it. Files:
`bin/.local/bin/approval-queue`, `tests/packet.test.sh`, `tests/port.test.sh`,
`tests/claude-approval-queue-reminder.test.sh` (its register line 56 only), `tests/merge.test.sh`
(only if T2's fixture layout needs a field T5 adds). Class: `runner`. Test first, with the poll
overrides at 1 second: a claim citing line 40 of a 30-line hunk is refused naming the claim; a head
that moved after `snapshot` is refused; a stub that answers pending twice then passing makes
`packet` queue; a stub head that moves while the item waits writes `stale.json`; a stub `gh pr
diff` that emits the escape-sequence error is retried with the flag, and the stored patch holds no
byte below 0x20 but tab and newline; a resend missing a reply is refused; `pending` lists a decided
packet whose note has no reply. Acceptance: those cases pass, and `grep -rn -e REGISTER -e
approval-brief tests scripts bin` exits 1.

**T6. Rebuild the item route's server side (28 min).** Outcome: the item route's load also returns
a new-shape packet (fact file, text, snapshot, PR data, notes, replies, `stale.json`) beside the
fields today's Svelte files read, so `svelte-check` stays green until T7 drops the old fields. It
saves notes as typed, writes the decision, refuses a reject with no note and an approve whose
heads moved (the server head read), appends the fold log, and serves digest and history data.
Files: `approval-queue/src/lib/server/**`, `approval-queue/src/routes/item/[id=id]/+page.server.ts`,
`approval-queue/src/routes/+page.server.ts`, `approval-queue/src/routes/+layout.server.ts`, and
their tests. Class: `runner`. Test first: an approve whose stubbed head read differs returns 409
and writes no `decision.json`; a note saved, then the item reloaded, returns the note; an approve
posted after the item is withdrawn between its read and its write returns 410 (#43); a decision
file is never partial (today's temp-and-link test, extended to notes). Acceptance: those cases
pass and the gate passes.

### T7. Build the packet page (38 min)

Outcome: the page the design's "The packet page" section and the prototype describe: status line,
headline, opening, the closed deep dive, call cards with the session's pick selected and "Say why"
on a changed pick, "Decided for you" as collapsed cards with the applied option, "Not checked" as a
warning alert, "What changed" with each claim opening its hunks (at most 400 changed lines per file,
then a GitHub link), the "Reference" folds, and the fixed decision bar with the counts, the approve
hold, and Ctrl+Enter. A call's evidence links to its claim. Each opened fold posts to the fold log.
A design packet renders the design in full in place of sections 7 and 8, with stock table styles
and demoted headings (#39). A stop packet shows its reason under the status line. Spectral for
reading text, Karla for controls, every fold a stock daisyUI `collapse`; a home-grown part gets its
README reason. The old `lib/packet.ts`, its test, its seeds, and the old packet components go, and
the load's old fields with them. Files: `approval-queue/src/routes/item/**` (Svelte),
`approval-queue/src/lib/components/**`, `approval-queue/src/routes/+layout.svelte`,
`approval-queue/src/app.css`, `approval-queue/src/lib/packet.ts` and `packet.test.ts` (removed),
`approval-queue/src/lib/fixtures/seed-packet.ts`, `approval-queue/src/lib/server/**` (the old
fields only), `README.md` ("Home-grown parts"). Class: `ordinary`. Acceptance:
`standards:visual-verifier` grades the stop fixture against `tmp/refs/` at 1440px in both themes and
finds no structural difference; every control outside running text has a target of at least 24 by
24 CSS pixels (WCAG 2.5.8 exempts inline links); the design fixture's table renders with the
`table` class; the gate passes.

### T8. Build the notes margin (25 min)

Outcome: selecting text anywhere in the reading column, a diff line included, puts a draft card in
the margin level with the selection, with the quote and "Add note"; `n` does the same, and Escape or
clearing the selection removes it. A started note stays beside its passage, which is highlighted.
"Note on the whole packet" sits at the margin's top. Notes save as typed and restore on reload. A
note whose quote no longer occurs after a resend shows its original quote and "This passage
changed". Prose anchors re-place by `lib/anchors.ts`'s four steps (offsets, unique context,
nearest occurrence, gone), with section in place of file; a diff anchor re-places by PR, file,
side, and line, then by text. Files: `approval-queue/src/lib/components/**` (margin and note parts),
`approval-queue/src/lib/anchors.ts` and its test, `approval-queue/src/lib/margin-stack.ts`,
`approval-queue/src/routes/item/**` (Svelte). Class: `ordinary`. Test first: a unit case for each
of the four re-place steps and for the diff anchor. Acceptance: those cases pass, and CT steps 3,
6, and 9 pass on the pass worktree's instance.

### Pair C, after T8

**T9. Build the board, digest, and history (22 min).** Outcome: the app opens on the waiting packet
when there is one; the rail lists other waiting packets, waiting designs and triage lists, the
digest, and history. The digest groups `digest.jsonl` lines by repo, one claim each, with replies
and a note on any line, and no badge or count. History lists decided items newest first, with a
search over titles, and opens each as decided, with notes and replies; an old-shape item opens
read-only as "Interfaces" sets out, and a damaged sidecar never hides a row. Files:
`approval-queue/src/routes/+page.svelte`, `approval-queue/src/routes/+layout.svelte` (the rail),
`approval-queue/src/routes/digest/**` and `approval-queue/src/routes/history/**` (new),
`approval-queue/src/lib/board.ts` and its test. Class: `ordinary`. Acceptance:
`standards:visual-verifier` grades the digest and history at 1440px light against `tmp/refs/` and
finds no structural difference; a history fixture with a malformed `replies.json` still lists its
row.

**T10. Shrink the reminder hook (5 min).** Outcome: `claude-approval-queue-reminder` prints one line,
and only for a command with a `gh pr create` stage. The line says the PR goes to Geoff in the pass's
close packet, or lands with `approval-queue land` when it has no call, no `auth-data` path, and no
`## Before merge` step. Files: `bin/.local/bin/claude-approval-queue-reminder`,
`tests/claude-approval-queue-reminder.test.sh` (not line 56, which is T5's). Class: `runner`.
Acceptance: the test shows silence for `gh pr view`, `gh pr merge`, and a quoted `gh pr create`
inside an `echo`, and one line under 200 bytes for `gh pr create`.

### T11. Write the README and STATUS (10 min)

Outcome: `README.md` describes the forms, the fact file, the text file, the item directory, the
decision, notes, replies, the digest, and the cutover, and drops every retired section, including
the decision-review lines at 10 and 58. `docs/STATUS.md` names the pass state and the next action.
Files: `README.md`, `docs/STATUS.md`. Class: `ordinary`. Acceptance: `grep -n -E 'approval-queue
(docs|notes)|Defer|amend|decision-review' README.md` prints only the retired-forms line; `vale
--config /var/home/glw907/.dotfiles/vale/.config/vale/.vale.ini README.md` reports no error and
names one file linted. Vale reruns after any later README edit.

### CT. Run the end-to-end check (35 min)

Outcome: the nine steps under "The end-to-end check" pass, and the PR body records each result.
The Fable writer's report (its gaps and conflicts) goes in the PR body verbatim. Class: `ordinary`.

## Path

T0 15, T1 25, Pair A 28, T4 30, Pair B 30, T7 38, T8 25, Pair C 22, T11 10, CT 35, close 21
(whole-branch review 12, one fix round 9). Path: 279 minutes, stated as 280. Task sum, counting
pairs twice: 334.

## Standing answers

1. **A clock stop.** Write one line in the PR body naming the task, its estimate, and what is left,
   and continue, applying D2 (the stop writes a line in the PR and does not block, Geoff,
   2026-11-10). Only the path ceiling stops the run: past 560 path minutes, the executor writes
   STATUS and the conductor asks Geoff.
2. **A red gate.** Fix forward under `pass-core`'s traced-cause rule. A cause that returns after its
   structural fix escalates in the PR. T10 and the #39 half of T7 may escalate without breaking the
   outcome; nothing else may.
3. **A visual-verifier finding.** A COSMETIC difference is fixed when it costs under 10 minutes and
   otherwise listed in the PR. A STRUCTURAL difference is fixed and regraded while each round fixes
   a traced cause; one that returns after its structural fix escalates in the PR with its
   screenshots, and the pass goes on.
4. **The Fable writer refuses or invents a fact in CT step 1.** Record it in the PR body. This pass
   does not change the brief, which is pass 2b's.
5. **Orca fails to start or logs nothing.** Run the AT-SPI tree dump the polish plan used and record
   which control lacks a role or a name. Fix a missing role; an Orca start failure is recorded and
   does not stop the pass.
6. **A design call the code contradicts.** Stop and write STATUS; the conductor asks Geoff. Only
   "Claude's calls" in the design can be overruled by code, and the executor records each overrule
   in `## Decisions`.

## Close

The executor ends at PR-ready: the gate green on the head, Vale clean on `README.md`, the
whole-branch `standards:diff-reviewer` folded, and the PR body carrying the brief, what landed,
`## Decisions`, `## Planning misses`, the score, and the CT results. It never merges and never runs
the installed `approval-queue`. Its PR body carries this `## Before merge` section, which the
conductor runs at the cutover (pass 2b, "Cutover"):

1. Before the merge: `approval-queue pending` prints nothing, and every
   `~/.local/state/approval-queue/items/*/item.json` has a `decision.json` beside it.
2. After the merge and the pull: `npm ci --prefix approval-queue`, `npm run build --prefix
   approval-queue`, and `pkill -f 'approval-queue/[b]uild'`.

Check: `approval-queue/build/index.js` in the main checkout is newer than the merge commit, and
`approval-queue merge 00000000T000000-1` exits 2.

## Hosts

pavilion takes the cutover. thinkpad-x1 runs its own queue (`bluefin/bootstrap.sh:304-314` installs
it), and `workstation-sync` never rebuilds the app, because it runs `npm ci` only for a root
`package-lock.json`. Pass 2b's "Hosts" section gives the step its first session there runs.

## Later

- A cold-read check of packets by a second agent, if the monthly prune finds undefined terms (the
  design's call).
- A plan item readable before launch (workstation backlog #14's last point).
- A rebuild of a stale app build by `workstation-sync` or the command (filed by the conductor at
  close).
