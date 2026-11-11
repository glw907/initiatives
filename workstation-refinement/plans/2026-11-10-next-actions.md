# Workstation refinement: state and next actions

Written 2026-11-10 by the initiatives session that ran the audit and the queue redesign
(`initiatives-workstation-refinement`). No session manages the initiative. This record holds its
state, and a fresh session reads this file when there is a next step to take.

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
4. Plan the stack pilots after Pass 3, from the refinement plan's "Stack pilots" section.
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
