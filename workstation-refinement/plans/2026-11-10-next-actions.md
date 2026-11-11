# Workstation refinement: state and next actions

Written 2026-11-10 by the initiatives session that ran the audit and the queue redesign
(`initiatives-workstation-refinement`). Since the evening of 2026-11-10 the session
`start-claude-session` conducts the initiative, by Geoff's word in that session. A fresh session
reads this file first, then "Conductor's state" below.

The record is local and unpushed by Geoff's ruling of 2026-11-10. It sits on two branches until
step 1 below: `workstation-refinement` in the worktree of that name, and
`workstation-refinement-pass-1` in the worktree `workstation-refinement-pass-1` beside it.

## Planned and running

| Pass | Plan | State on 2026-11-10 |
| --- | --- | --- |
| 1: fixes and settings | `2026-11-10-pass-1-workstation-plan.md`, on the `-pass-1` branch | Handed to `conductor-dotfiles`. The executor `dotfiles-refinement-1` launches when the cairn-cms setup-tooling run ends |
| 2a: the queue's command and app | `2026-11-10-pass-2a-approval-queue-plan.md` | Running: `approval-queue-pass-2a` under `conductor-approval-queue` |
| 2b: the workstation side | `2026-11-10-pass-2b-workstation-plan.md` | Waits for the setup-tooling run to end, Pass 1 to merge, and pass 2a to reach PR-ready. Geoff answered its launch packet: release Survey 1.6.0, add the auto-mode entry as written, run the cutover unattended |

Each pass ends in a close packet in the Approval Queue. Passes 2a and 2b share one.

## Conductor's state

Read on 2026-11-10 at about 21:35 AKST. Check each line against the live state before acting on it.

| Work | State | Waits for |
| --- | --- | --- |
| Pass 2a | `glw907/approval-queue#14` open at `0a155ca`, PR-ready with the lost-approve fix (reported 2026-11-10, late). `conductor-approval-queue` still conducts Pass 2 and sends this session one line at each milestone | Pass 2b |
| Pass 2b | PR-ready 2026-11-11 at about 01:20 AKST: `glw907/workstation#227` at `ab4bd01`, `glw907/survey#12` at `1ad135b` (Survey 1.6.0, touches `CHANGELOG.md` as Survey #11 does). The Pass 2 close packet "Approval Queue rebuild, merge guard, and Survey 1.6.0" is queued by `conductor-approval-queue` with #14, #227, and #12 | Geoff approved the packet (`20261111T012431-951715`) on 2026-11-11 at 09:22 AKST: every part approve, and on #227 he chose "Run the check, merge, and leave the rule" over the recommended follow-up narrowing. `conductor-approval-queue` runs the merges and the cutover. This session queues no packet until the cutover is done, since its step 1 needs an empty pending list. The stale `busy` row of `cairn-cms-setup-tooling-3b` (state `done`) will trip the cutover check 1 |
| Pass 3, design | Approved in the queue, item `20261110T203103-151901` | Nothing |
| Pass 3, standards | `glw907/standards#18` ready at `e651bf8f`, CI green. Executor `standards-refinement-3` idle | The close packet |
| Pass 3, Survey | `glw907/survey#11` draft at `6b446abe`. Executor `survey-refinement-3` idle | Survey 1.6.0, which Pass 2b releases. This session then messages the executor |
| Pass 3, workstation | Planned and reviewed, not launched. Prompt: `2026-11-10-pass-3-workstation-prompt.txt` | Pass 2's cutover and the Survey pull request's new head. Re-anchor the plan on the new `origin/main` first |
| Stack pilots, design | `../specs/2026-11-10-stack-pilots-design.md`, approved in the queue on 2026-11-10 at 22:15 AKST, item `20261110T213118-454936`. Ask 1: the Fastmail rollback goes on or after 2026-11-21. Ask 2: the plugin pilot is dropped | Pass 3's three merges, then the two plans |

The executors `standards-refinement-3` (session `9ccaf848-dea3-4167-b0cc-5a2c5fa706c9`) and
`survey-refinement-3` (session `f080c32c-1c07-4f38-82f9-4c8f7c0d57a9`) went to state `done` at
about 21:11 and 21:14 AKST and left `claude agents --json`. The Survey executor still owes its
last task. When Survey 1.6.0 is out, send it the message by name; if the send does not deliver,
continue it from `~/Projects/survey` with `claude --bg --resume <session id> "<message>"`.

Geoff told this session on 2026-11-10 at 23:23 AKST to "fix the lost approve in 2a before the
cutover" (tonight's stack pilots packet recorded only on his second press). `conductor-approval-queue`
read the line in this session's transcript, relaunched `approval-queue-pass-2a` with the fix on
`glw907/approval-queue#14`'s branch, and will report the new PR-ready head. This session leaves the
`pass-2a` worktree alone. Pass 2b now also waits on that head.

The queue commands for this record run with
`APPROVAL_QUEUE_PROJECTS=~/.local/state/workstation-refinement/projects`, since the record is
not in the main checkout.

Pass 3 closes with one packet for its three pull requests, and nothing merges before Geoff
approves it. The order after the approve: Survey, the 1.7.0 release, standards, the workstation
pull request's `## Before merge` check, the workstation merge, then the plan's "Hosts" steps.

Geoff signed in again on 2026-11-10 at about 22:40 AKST. The check `claude -p "say ok" --model
haiku` printed `ok` with no sign-in warning, so no launch waits on a sign-in. Run the same check
before each launch.

## Next, in order

1. When Pass 1 and both halves of Pass 2 have merged, merge `workstation-refinement-pass-1` into
   `workstation-refinement`, and correct the README line that says the Pass 2 planner is not
   launched. The executors read their plans by worktree path, so neither worktree moves before then.
2. Geoff reads the Fable 5.2 wording in `../specs/2026-11-10-approval-queue-redesign-prototype.html`.
   If it misses his bar, `conductor-approval-queue` needs to know before pass 2a builds the writer.
3. After Pass 1 merges, design and plan Pass 3 (process) from the refinement plan's "Pass 3"
   section. It trims files that Pass 1 edits. The Pass 1 planner sent it three items: the
   `vhs-cli-demos` removal, which belongs to Pass 3's `standards` pass because the skill lives in
   `glw907/standards`, and workstation backlog items #9 and #27.
4. Once Geoff approves the stack pilots design and Pass 3 has merged, plan and launch its two
   passes (standards, then workstation) and file its backlog items.
5. Hand `dev-speed` and `monthly-model-review` their findings (the refinement plan's "Handed to
   other initiatives"). Their records are public, so this waits for Geoff's word on publishing, or
   goes by pointing a session at this record.
6. When the last pass lands, start the 30-day freeze (D6). Then measure the baseline table in
   `../research/2026-11-10-audit.md` again and close the initiative.

## Open with Geoff

- Whether the record is ever published.
- `~/Projects/cairn-scratch` and `~/.claude/jobs/1f0ec485/tmp/r1.sh` still exist. Their allow rules
  were removed on 2026-11-10.
- The design session moved the reminder-hook row from Pass 1 to the `approval-queue` repo and
  reported it. Geoff has not ruled on it.
