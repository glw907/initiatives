# Pass 2a: the Approval Queue command and app

Initiative: workstation-refinement

Design: `../specs/2026-11-10-approval-queue-redesign-design.md`, approved by Geoff in chat on
2026-11-10 with unattended planning approved. Its prototype,
`../specs/2026-11-10-approval-queue-redesign-prototype.html`, is the reference for layout and
behavior. The refinement plan's "Pass 2: Approval Queue" section gives the build order, D1, and D5.
The companion pass is `2026-11-10-pass-2b-workstation-plan.md`.

Estimate: 250 path minutes, set from scores. The raw task figures sum to 485 path minutes. The
last eight approval-queue passes ran at a median 0.3 and a p90 0.4 of their planned path
(`pass-report --since 2026-10-01 --repo approval-queue`), so each task estimate below is the raw
figure times 0.5. That factor sits above the p90 because T7 and T8 are the largest UI tasks this
repo has run. The design carries no estimate (a design-session miss), so no twice-the-design stop
applies.

Risk class: `runner`. The command becomes the tool that performs every approved merge, which puts
it with the gate tools. No task touches an `auth-data` path, and no task touches a live account:
every `gh` call in the tests goes to a stub. The pass hands over to `conductor-approval-queue`, which
sends one close packet for this pass and pass 2b together.

Executor: `approval-queue-pass-2a`, `sonnet` at `medium`, from `/var/home/glw907/Projects/approval-queue`.
Push target: `glw907/approval-queue`.

Reviewed: one `standards:plan-reviewer` read and the fold
(`2026-11-10-pass-2a-approval-queue-review-mechanics.md`).

## Pre-flight

Nothing for Geoff. The design names no owner step for this pass, and this plan adds none: the
Orca check runs muted from its debug log, as the 2026-10-24 polish pass ran it, and no task writes
Claude's settings, a credential, or a live account.

Permissions checked: every task writes only files in its worktree, a throwaway state directory
under the worktree's `tmp/` (ignored), and the PR branch. Pushes go to `glw907/approval-queue`,
named in the launch prompt. The gate, `npm`, `node`, Playwright, and the stubs run under auto mode
as they did in the polish and docs-friction passes. The one Fable dispatch in CT is an Agent call
with `model: "fable"`, which the model review of 2026-11 allows.

The conductor checks each item just before launch, each as its own command:

- This plan and its prompt are committed on branch `workstation-refinement` in
  `/var/home/glw907/Projects/initiatives/.claude/worktrees/workstation-refinement`: `git status
  --porcelain` there prints nothing for `workstation-refinement/plans/`.
- From `/var/home/glw907/Projects/approval-queue`: `git fetch origin`, the branch is `main`, `git
  status --porcelain` prints nothing, and `git rev-list --count HEAD..origin/main` prints 0.
- `git check-ignore -q .claude/worktrees/x` succeeds in that checkout.
- `claude agents --json` lists no session in `/var/home/glw907/Projects/approval-queue` or its
  worktrees other than the conductor and this plan's planner (`approval-queue-pass-2-plan`, ended or
  idle).
- `node`, `npm`, `jq`, `gh`, `git`, `python3`, and `orca` resolve, and `gh auth status` answers.
- The Playwright browsers the polish pass used resolve:
  `/var/home/glw907/.cache/ms-playwright/chromium-1248/chrome-linux64/chrome` exists.
- The desktop session answers for Orca: `echo $WAYLAND_DISPLAY` prints a name, and `gdbus call
  --session --dest org.a11y.Bus --object-path /org/a11y/bus --method org.a11y.Bus.GetAddress` prints
  an address. `pgrep -f '/usr/bin/[o]rca'` prints nothing.
- Ports 7941, 7943, and 7945 are free (`curl -sf http://127.0.0.1:<port>/` fails for each).

## Outcome

The design's outcome for the command and the app, plus the folded backlog items:

- `approval-queue merge <id>` merges each approved PR of a decided item at its pinned head and
  stops at the first failure. `approval-queue land` merges a PR that needs no packet and writes its
  digest line, and `approval-queue digest` records a merge already done.
- A packet is a fact file the session writes and a text file a fresh writer writes. The command
  checks both, snapshots each PR's diff, refuses a claim whose line range is not in the snapshot,
  and waits for pending checks up to a cap.
- The packet page is one reading column with a notes margin and a short rail, in the section order
  the design gives. Notes attach to any selected text, prose or diff line, save as typed, and travel
  with an approve or a send-back.
- The board opens on the waiting packet and has a digest and a history.
- The docs kind, the single-`pr` kind, Defer, per-part verdicts, step controls, row notes, the old
  replies, amend reviews, the contents rail, and the monthly decision review are gone.
- A waiting command that is stopped leaves its item for `collect` (#59, with #60 and #41).
- The gate no longer reads the workstation's brief register, so pass 2b can shrink it.

### The end-to-end check

CT runs it on a throwaway instance at port 7941. It fails if any step does not hold.

1. A Fable 5.2 agent (`model: "fable"`, effort `medium`) writes `text.md` for the fixture close
   packet from the fixture fact file, the fixture initiative record, and the snapshot. `approval-queue
   packet --check` passes on it with no edit by the session. If it refuses, the refusal names a real
   defect in the writer's text, the session records it in the PR body, and fixes the fixture or the
   check only when the defect is the check's.
2. The packet queues, and `standards:visual-verifier` grades the packet page against the prototype
   at 1440px in light and dark, and finds no structural difference. The digest and history pages
   are graded against the prototype's `v-digest` and `v-history` views at 1440px light.
3. A Playwright script selects a sentence in the opening and a line in a claim's diff, writes a
   note on each, reloads the page, and finds both notes in the margin beside their passages.
4. The script approves with Ctrl+Enter. The command prints a decision whose `notes` holds both
   notes with their anchors and whose `parts` holds each PR's pinned head.
5. `approval-queue merge <id>`, with the `gh` stub, calls `gh pr merge <n> --repo <r> --merge
   --match-head-commit <head>` once per PR in packet order, and a second run prints each PR as
   already merged and calls no merge.
6. A second fixture packet is sent back with one note. The resend with `--replies` shows the note
   answered in place, and a note whose quote was rewritten shows "This passage changed".
7. A waiting `approval-queue packet` killed with TERM leaves the item; the script approves it, and
   `approval-queue collect <id>` prints the decision.
8. Orca's debug log, muted, announces the "Add note" button, a call's options as radio buttons, and
   the decision bar's two buttons with their note counts.
9. Every action in steps 3 to 6 also runs from the keyboard alone in a second Playwright run: Tab
   reaches each control, `n` starts a note from a selection made with Shift and the arrow keys, and
   Escape clears a draft.

## Interfaces

These settle the design's "Left to the builder" points. A task may refine a field name; it records
the change in `## Decisions` and in the README.

**The fact file** (`facts.json`, written by the session). Keys: `kind` (`design`, `close`, or
`stop`), `title`, `initiative` (an id or `none`), `reason` (stop only: why the pass paused, cited),
`prs` (`owner/repo#n` in merge order; none on a design packet), `design` and `plan` (design packet:
`{repo, path}`; `plan` optional), `held` (globs of paths the plan holds for Geoff), `calls`,
`decidedForYou`, `steps`, `notChecked`, and `reviews`. A call is `{question, rule, forced, options:
[{label, consequence}], recommended, evidence: [{text, source}]}`; `rule` is one of today's seven
ask rules, and `forced` marks a call the rules force (a failing check, a `fix` or `escalate`
verdict, a `## Before merge` section). At most three unforced calls; forced calls may exceed the
cap (workstation backlog #59). A `decidedForYou` entry is a call with `applied` set to the option
taken. A step is `{text, who}`, with `who` `session` or `you`. A `notChecked` entry and a `reviews`
entry are `{text, source}`. Every `source` is a path with a line, a URL, or `owner/repo#n`, as the
packet grammar requires today.

**The text file** (`text.md`, written by the writer). A `# ` headline, then the opening paragraphs,
then `## Deep dive` (its first line is the closed line's sentence), `## Your calls` (an optional
paragraph, then one `### ` block per call, in fact-file order, each with `Context:`, `Risk:`, and
`Recommendation:` paragraphs), `## Not checked`, and `## What changed` (a lead paragraph, then one
bullet per claim ending in a citation `[owner/repo#n path:a-b]`, where `a-b` are new-side line
numbers in the snapshot). A design packet has no `## What changed`. The command takes the status
line, options, steps, files, and checks from the fact file and the fetch, never from the text.

**The snapshot** (`approval-queue snapshot <facts.json> <dir>`). Writes one
`<owner>-<repo>-<n>.patch` per PR at its current head and `heads.json`. `packet` refetches and
refuses (exit 2) when a head differs from `heads.json`, naming the PR. A diff that `gh pr diff`
refuses for escape sequences is fetched with `--allow-escape-sequences` and stored with C0 control
bytes other than tab and newline removed (#61).

**The command forms.** `approval-queue packet [--check] [--replies <replies.json>] <initiative>
<facts.json> <text.md>`; `approval-queue merge [--skip <owner/repo#n>]... <id>`; `approval-queue land
<owner/repo#n> <claim>`; `approval-queue digest <owner/repo#n> <claim>`; `approval-queue reply <id>
<replies.json>`; and the kept `withdraw`, `pending`, `collect`, `design`, and `triage` forms. A
retired form (`docs`, `notes`, `pr`, or an old-grammar packet file) exits 2 with one line naming
its replacement in the `approval-packet` skill. Tool failures exit 1 and print the `gh` error
(#55, reworded).

**merge.** Refuses (exit 2) an item that is not decided, not an approve, or marked out of date.
For each PR in fact-file order, not skipped: a body with `## Before merge` needs `PREMERGE_DONE=<n>`
in the environment, or the command stops with exit 2 and prints the section; otherwise it runs `gh
pr merge <n> --repo <r> --merge --match-head-commit <head>` with the head from the item's stored
parts. It writes `merged.json` (`[{ref, head, at}]`) after each success, so a rerun reports a
merged PR and moves on. It stops at the first failure with exit 1 and prints one JSON line listing
merged, failed, skipped, and not reached.

**land and digest.** `land` refuses (exit 2) a PR in a waiting item, a closed PR, a body with
`## Before merge`, or a failing check; it waits for pending checks up to the cap; then it merges
at the head it read, with `--match-head-commit`, and appends `{time, ref, head, claim, lane:
"land"}` to `digest.jsonl` in the state directory. `digest` refuses an open PR and appends the
same line with `lane: "record"`. Neither judges a PR's class: the session does, under D1.

**Pending checks.** `packet` and `land` poll a PR whose checks are pending every 30 seconds for up
to 15 minutes, then refuse. A failing check refuses at once.

**The decision** (`decision.json`, written by the app; printed by the command with heads joined).
`{decision: "approve" | "reject", calls: [{call, choice, changed}], notes: [note]}`; the command
adds `parts: [{ref, head}]` (and `{ref, sha256}` for a design) from the stored copy. A reject with
no note is refused by the app. A note is `{id, text, anchor}`. A prose anchor is `{section, quote,
prefix, suffix}`, the docs kind's model with `section` in place of `file`. A diff anchor is `{pr,
file, side, line, text}` at the pinned head. A note on the whole packet has `anchor: null`.

**Notes storage.** The app writes `notes.json` in the item directory on each pause in typing,
through a temp file and `rename`, as `writeDecision` does today. A reload restores the margin from
it.

**Out of date.** The waiting command, or a `collect`, reads each PR head every 60 seconds and
writes `stale.json` (`{ref, queued, now}`) when one moved. The app shows the packet as out of date
and refuses an approve with 409 while `stale.json` exists. `collect` and `merge` check heads again,
and `--match-head-commit` makes GitHub refuse a moved head in any case. A design whose file hash
changed is out of date the same way.

**Replies.** `approval-queue reply <id> <replies.json>` stores `[{note, outcome, text, ref}]` on a
decided item, `outcome` one of `fixed`, `filed`, or `answered`; `ref` (a commit or a backlog item)
is required for `fixed` and `filed`. A resend after a send-back passes the same shape with
`--replies`, and the command refuses a resend that leaves a note of the sent-back item unanswered.
History and the digest show each reply beside its note.

**Revisions.** The command finds the sent-back item by PR refs, as today, and stores `revises:
{item, revision}`. The app carries the earlier notes into the margin with their replies, marks each
paragraph of `text.md` that differs from the earlier text, and labels a note whose quote no longer
occurs "This passage changed".

**Digest notes.** A note on a digest line is stored in `digest-notes.json`. `pending` lists each
one with no reply as `<note id>\tdigest\t<ref>\t<text>`, and `reply` answers it. Pass 2b's skill
tells a session handing over in a repo to answer that repo's digest notes first.

**The fold log.** The app appends `{time, item, fold}` to `folds.jsonl` in the state directory
each time a fold opens.

**Existing items.** History lists every decided item. One stored in an old shape opens as its title,
kind, decision, date, and stored packet or brief text, read-only. The cutover in the close needs no
undecided item in the queue (see "Close").

**Where the writer runs.** The hand-over skill dispatches it (pass 2b), so the command never starts
a model. This keeps the command testable with stubs, and it matches the test, which ran the writer
as a subagent.

## Commands in a worktree

The polish and docs-friction passes lost rewrites to the worktree guard, so:

- Every command is one plain command run from the directory it acts on: a `cd <dir>` alone, then
  each command alone. No `&&`, no `;`, no inline environment assignment, and no `git -C` into a
  worktree, in any task or subagent prompt.
- Throwaway instances run through the wrapper scripts T0 writes in the worktree's `tmp/`, which set
  `XDG_STATE_HOME`, `APPROVAL_QUEUE_PORT`, and `PATH` themselves.
- A subagent writes every path absolute and runs the gate as `bash <its worktree>/scripts/gate.sh`.
- Every subagent dispatch runs from the pass worktree, since `isolation: "worktree"` cuts from the
  session's current directory.

## Scope guard

Every subagent prompt carries the two samples from `pass-core` "Lifecycle" step 1, quoted in full.

Out of scope: anything the design lists as a non-goal (a code review tool, a phone layout, a change
to what needs approval), the guard, the allow rule, the skill, and the register (pass 2b), and the
PostToolUse registration of the reminder hook in `settings.json` (Pass 1). Work found mid-task goes
to `BACKLOG.md` through `standards:log-issue` and the PR body, never into a task.

## Backlog sweep

The scoped sweep read all 16 open items of `~/Projects/approval-queue/BACKLOG.md` at `4862322`.
The pass edits only the folded items (each closed with its commit when the pass merges). Every
other verdict goes to Geoff in the close packet, and the backlog is edited after his approve.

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
| #38 Undo toast keys | reword, keep | Cut to: "If the rebuilt decision bar keeps a held Undo, give it a key outside single-key mode (WCAG 2.2.1)." |
| #37 NVDA check of CodeMirror notes | drop | The editor goes; CT re-runs Orca on the new margin |

The full sweep is not due separately: the scoped sweep covered every open item. Pass 1's planner
handed this pass the reminder hook's row ("The approval-queue reminder shrinks to one line and runs
only on `gh pr create`", 927 bytes on each of 488 fires). It lives in this repo, so T10 carries it.

## Tasks

Estimates are scaled (see the header). "Pair" tasks have disjoint files and run as two subagents.

### T0. Set up and render the references (8 min)

Outcome: the worktree is set up, `npm ci --prefix approval-queue` has run, `tmp/` holds the
instance wrappers (`aq-start <port>`, `aq-stop <port>`) and the `gh` stub used by CT, and the
prototype's three views are rendered with Playwright at 1440px light and dark into `tmp/refs/`. The
session invokes `standards:visual-fidelity` before any UI task and `standards:daisyui` before T7.
Files: `tmp/**` (ignored). Class: `ordinary`. Acceptance: `bash scripts/gate.sh` passes on the
untouched tree, and `tmp/refs/` holds six PNGs whose sizes are non-zero.

### T1. Leave a stopped waiter's item for collect, and retire the command's dead forms (23 min)

Outcome: a TERM, HUP, or INT ends the wait and leaves `item.json` and any later `decision.json`.
Only `withdraw` retires an item, through a marker the exit trap checks (#59). The `collect` and
`withdraw` race of #41 is closed on the new path. The command's `docs`, `notes`, `pr`, Defer,
`--replies`-on-docs, amend, and refused-state code goes; each retired form exits 2 naming its
replacement. `tests/docs.test.sh` goes. Files: `bin/.local/bin/approval-queue`,
`tests/lifecycle.test.sh`, `tests/approval-queue.test.sh`, `tests/docs.test.sh`, `tests/collect-check.sh`.
Class: `runner`. Test first: a lifecycle case that sends TERM to a waiting `packet`, then writes
`decision.json`, then runs `collect`, fails on the current code. Acceptance: that case passes; a
`withdraw` of a waiting item still retires it; `approval-queue docs x y z` exits 2 with the
replacement line; the gate passes.

### Pair A, after T1

**T2. Add merge, land, and digest (25 min).** Outcome: the three forms as "Interfaces" sets out,
with the exit-code half of #55. Files: `bin/.local/bin/approval-queue` (new sections only),
`tests/merge.test.sh` (new). Class: `runner`. Test first, with a `gh` stub that logs its argv: an
approved item with two PRs merges both in order at the stored heads; a stub failure on the first
stops with exit 1 and leaves the second not reached; a rerun after success calls no merge; a
`## Before merge` body without `PREMERGE_DONE` stops with exit 2; `--skip` leaves its PR unmerged
and listed; a reject or an undecided item exits 2; `land` on a PR in a waiting item exits 2, and on
a clean PR merges with `--match-head-commit` and appends one digest line; `digest` on an open PR
exits 2. Acceptance: each case fails when its rule is removed from the command.

**T3. Remove the retired app parts (20 min).** Outcome: the app loses the docs view and editor
(`lib/editor/**`, `DocEditor`, `DocsView`, `CommentCard`, `server/docs.ts`, the docs fixtures and
`seed-docs.ts`, `check-notes.ts`), Defer, the single-`pr` view, per-part verdicts, step controls,
row notes, the contents rail, and the CodeMirror and `@lezer` dependencies; `docs/decision-review/`
goes. The board and item route keep serving packets, designs, and triage, in their current look,
until T7 replaces them. Files: `approval-queue/src/**` (removals and the imports they break),
`approval-queue/package.json`, `approval-queue/package-lock.json`, `docs/decision-review/**`.
Class: `ordinary`. Acceptance: `npm run check` and `npm test` pass; `grep -rn codemirror
approval-queue/src` prints nothing; a packet fixture still renders on a throwaway instance.

### T4. Write the fact-file and text grammar and the check (30 min)

Outcome: `lib/packet.ts` parses `facts.json` and `text.md` as "Interfaces" sets out and refuses
each broken rule with one line; `check-brief.ts packet` checks the pair. The design and triage brief
checks stay. The exemplars the gate read from the register move to fixtures in this repo:
`fixtures/facts-*.json` and `fixtures/text-*.md` for a design, a close, and a stop packet, plus the
kept design and triage briefs, and `tests/approval-queue.test.sh` reads them instead of
`REGISTER`. Refusal lines point at the `approval-packet` skill, not the register. Files:
`approval-queue/src/lib/packet.ts`, `approval-queue/src/lib/packet.test.ts`,
`approval-queue/src/check-brief.ts`, `approval-queue/src/lib/brief.ts`, `approval-queue/src/lib/fixtures/**`,
`tests/approval-queue.test.sh`. Class: `runner`. Test first: a close-packet fixture with a fourth
unforced call is refused, and with a fourth forced call passes; a claim with no citation is
refused; a `text.md` missing `## Your calls` when the fact file has calls is refused. Acceptance:
those cases pass, `grep -n REGISTER tests/ scripts/` prints nothing, and the gate passes with
`REGISTER` unset and `HOME` pointed at an empty directory for the test run.

### Pair B, after T4

**T5. Rebuild the command's packet path (28 min).** Outcome: `snapshot` and `packet` as
"Interfaces" sets out, with #61's fallback, the pending-check wait, the claim range check against
the snapshot, the routine data (each PR's checks, files ordered held paths, workflows, and
configuration first and tests and generated files last, and line counts) stored for the app, the
head poll that writes `stale.json`, the revision with `--replies`, `reply`, digest notes in
`pending`, and the decision print and log lines with notes and heads. Files:
`bin/.local/bin/approval-queue`, `tests/packet.test.sh`, `tests/port.test.sh`. Class: `runner`.
Test first: a claim citing line 40 of a 30-line hunk is refused naming the claim; a head that
moved after `snapshot` is refused; a stub that answers pending twice then passing makes `packet`
queue; a stub `gh pr diff` that refuses for escapes is retried with the flag and the stored patch
holds no byte below 0x20 but tab and newline; a resend missing a reply is refused. Acceptance:
those cases pass, and each fails with its rule removed.

**T6. Rebuild the item route's server side (25 min).** Outcome: the item route loads a new-shape
packet (fact file, text, snapshot, routine data, notes, replies, `stale.json`), saves notes as
typed, writes the decision, refuses a reject with no note and an approve while `stale.json` exists,
appends the fold log, and serves digest and history data. #43's read-to-write race gets an approve
test. Files: `approval-queue/src/lib/server/**`, `approval-queue/src/routes/item/**` (server files
only), `approval-queue/src/routes/+page.server.ts`, `approval-queue/src/routes/+layout.server.ts`,
their tests. Class: `runner`. Test first: an approve posted after `stale.json` appears returns 409
and writes no `decision.json`; a note saved, then the item reloaded, returns the note; a decision
file is never partial (the existing temp-and-link test, extended to notes). Acceptance: those cases
pass and the gate passes.

### T7. Build the packet page (35 min)

Outcome: the page the design's "The packet page" section and the prototype describe: status line,
headline, opening, the closed deep dive, call cards with the session's pick selected and "Say why"
on a changed pick, "Not checked" as a warning alert, "What changed" with each claim opening its
hunks (at most 400 changed lines per file, then a GitHub link), the "Reference" folds, and the fixed
decision bar with the counts and Ctrl+Enter. A call's evidence links to its claim. A design packet
renders the design in full in place of sections 7 and 8, with stock table styles and demoted
headings (#39). A stop packet shows its reason under the status line. Spectral for reading text,
Karla for controls, every fold a stock daisyUI `collapse`; a home-grown part gets its README
reason. Files: `approval-queue/src/routes/item/**` (Svelte), `approval-queue/src/lib/components/**`,
`approval-queue/src/routes/+layout.svelte`, `approval-queue/src/app.css`,
`approval-queue/src/lib/components/frame/**`, `README.md` ("Home-grown parts"). Class: `ordinary`.
Acceptance: `standards:visual-verifier` finds no structural difference from `tmp/refs/` at 1440px in
both themes; every control's target is at least 24 by 24 CSS pixels (WCAG 2.5.8); the gate passes.

### T8. Build the notes margin (25 min)

Outcome: selecting text anywhere in the reading column, a diff line included, puts a draft card in
the margin level with the selection, with the quote and "Add note"; `n` does the same, and Escape
or clearing the selection removes it. A started note stays beside its passage, which is
highlighted. "Note on the whole packet" sits at the margin's top. Notes save as typed and restore
on reload. A note whose quote no longer occurs after a resend shows its original quote and "This
passage changed". The anchors re-place by the docs kind's four steps (offsets, unique context,
nearest occurrence, gone), with section in place of file; a diff anchor re-places by PR, file, side,
and line, then by text. Files: `approval-queue/src/lib/components/**` (margin and note parts),
`approval-queue/src/lib/notes.ts` and its test (new), `approval-queue/src/routes/item/**` (Svelte).
Class: `ordinary`. Test first: unit cases for each of the four re-place steps and the diff anchor.
Acceptance: those cases pass, and CT steps 3, 6, and 9 pass on a throwaway instance.

### Pair C, after T8

**T9. Build the board, digest, and history (20 min).** Outcome: the app opens on the waiting packet
when there is one; the rail lists other waiting packets, waiting designs and triage lists, the
digest, and history. The digest groups `digest.jsonl` lines by repo, one claim each, with replies
and a note on any line, no badge and no count. History lists decided items newest first, with a
search over titles, and opens each as decided, with notes and replies; an old-shape item opens
read-only as "Interfaces" sets out, and a damaged sidecar never hides a row. Files:
`approval-queue/src/routes/+page.svelte`, `approval-queue/src/routes/digest/**` (new),
`approval-queue/src/routes/history/**` (new), `approval-queue/src/lib/board.ts` and its test.
Class: `ordinary`. Acceptance: the visual-verifier grades of CT step 2 for these views; a history
fixture with a malformed `replies.json` still lists its row.

**T10. Shrink the reminder hook (5 min).** Outcome: `claude-approval-queue-reminder` prints one line
and only for a command with a `gh pr create` stage. The line says the PR goes to Geoff in the pass's
close packet, or lands with `approval-queue land` when it has no call and no `auth-data` path.
Files: `bin/.local/bin/claude-approval-queue-reminder`, `tests/claude-approval-queue-reminder.test.sh`.
Class: `runner`. Acceptance: the test shows silence for `gh pr view`, `gh pr merge`, and a quoted
`gh pr create` inside an `echo`, and one line under 200 bytes for `gh pr create`.

### T11. Write the README and STATUS (10 min)

Outcome: `README.md` describes the forms, the fact file, the text file, the decision, notes,
replies, the digest, and the cutover, and drops every retired section. `docs/STATUS.md` names the
pass state and the next action. Files: `README.md`, `docs/STATUS.md`. Class: `ordinary`.
Acceptance: `grep -n -E 'approval-queue (docs|notes)|Defer|amend' README.md` prints only the
retired-forms line; Vale reports no error on `README.md`.

### CT. Run the end-to-end check (25 min)

Outcome: the nine steps under "The end-to-end check" pass, and the PR body records each result.
The Fable writer's report (its gaps and conflicts) goes in the PR body verbatim. Class: `ordinary`.

## Path

T0 8, T1 23, Pair A 25, T4 30, Pair B 28, T7 35, T8 25, Pair C 20, T11 10, CT 25, close 21
(whole-branch review 12, one fix round 9). Path: 250 minutes. Task sum, counting pairs twice: 318.

## Standing answers

1. **A clock stop.** When the task's last commit passed the gate and the session can name what is
   left, the conductor resumes it with the estimate doubled once, applying D2 (the stop writes a
   line in the PR and does not block, Geoff, 2026-11-10). A second stop on the same task goes to
   Geoff.
2. **A red gate.** Fix forward under `pass-core`'s traced-cause rule. A cause that returns after
   its structural fix escalates in the PR. T10 and the #39 half of T7 may escalate without breaking
   the outcome; nothing else may.
3. **A visual-verifier finding.** A COSMETIC difference is fixed when it costs under 10 minutes and
   otherwise listed in the PR. A STRUCTURAL difference is fixed, up to three rounds; past that, the
   difference and the screenshots go in the PR as an escalation, and the pass goes on.
4. **The Fable writer refuses or invents a fact in CT step 1.** Record it in the PR body. The pass
   does not change the brief, which is pass 2b's.
5. **Orca fails to start or logs nothing.** Run the AT-SPI tree dump the polish pass used and record
   which control lacks a role or a name. Fix a missing role; an Orca start failure is recorded and
   does not stop the pass.
6. **A design call the code contradicts.** Stop and write STATUS; the conductor asks Geoff. Only
   "Claude's calls" in the design can be overruled by code, and the executor records each overrule
   in `## Decisions`.

## Close

The executor ends at PR-ready: the gate green on the head, the whole-branch
`standards:diff-reviewer` folded, and the PR body carrying the brief, what landed, `## Decisions`,
`## Planning misses`, the score, and the CT results. It never merges and never runs
`approval-queue`. Its PR body carries this `## Before merge` section, which the conductor runs at
cutover (pass 2b's plan gives the full order):

1. `approval-queue pending` prints nothing, and `ls ~/.local/state/approval-queue/items/*/item.json`
   lists only decided items.
2. After the merge and pull: `npm ci --prefix approval-queue`, `npm run build --prefix
   approval-queue`, and `pkill -f 'approval-queue/[b]uild'`.

Check: `approval-queue/build/index.js` exists in the main checkout, its mtime is later than the
merge commit's time, and `pgrep -f 'approval-queue/[b]uild'` prints nothing until the next queue
call starts the new build.

## Later

- A cold-read check of packets by a second agent, if the monthly prune finds undefined terms (the
  design's call).
- A plan item readable before launch (workstation backlog #14's last point).
