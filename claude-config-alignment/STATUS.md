# Status

The full record of 2026-11-20 through 2026-11-28 is in git history:
`git show 245cae3:claude-config-alignment/STATUS.md`.

## Current state

- Geoff set the scope on 2026-11-20: align the workstation's Claude configuration with Anthropic's docs and
  well-cited community practice, and decide the rest afterward. His words are in
  `specs/2026-11-20-process-decisions.md`.
- Every task of the alignment spec, the brainstorming spec, the content-check spec, the task-chains spec, and
  the merge-tiers spec has merged. `building-from-specs` is the live process, with chains and the Show tier.
- The Show proof is read: `research/2026-11-23-merge-tiers/step-3.md`.
- The week's process is reviewed in `research/2026-11-28-process-review/README.md`.
- The refinement plan, `specs/2026-11-28-process-refinement-spec.md`, is done. Its four tasks merged on
  2026-11-28 as workstation 286 to 289, and its proof passed.
- The system-design plan is `specs/2026-11-28-system-design-spec.md`. It says how a new system is designed
  before its tasks are written. Geoff approved it on 2026-11-28 ("Spec is otherwise approved."). Its research
  and checks are in `research/2026-11-28-system-design/`. It is on initiatives pull request 184, unmerged.
- Geoff kept the process review's three candidates out of that plan ("Keep all three out, log them as separate
  items"). They are workstation backlog items 128 to 130, on workstation pull request 291, unmerged. That pull
  request also adds one line to item 114, an edit the plan's approval approved.
- The plan changes neither dubplate nor cairn-cms. Bringing either repo's built choices into the new form is
  that repo's next plan, written after the build ships the two reader briefs.

## Next action

1. Geoff approves the merge of initiatives pull request 184, so that the plan is on `main` for a build session.
2. A fresh session launches the plan's one task, `system-design-text`, from `~/.dotfiles` on Opus at high, by
   building-from-specs "Launching a task", with a watcher. The task is Ask and plans 75 minutes, so its time
   clause is 150. It changes only `claude/.claude/skills/building-from-specs/**` and needs no secret. Its two
   proof reads export one file from `~/Projects/cairn-cms` at commit `7d51e7432`.
3. `dubplate`'s chain resumes at `server-data` when Geoff starts it.

## Waiting on Geoff

- The merges of initiatives pull request 184 and workstation pull request 291.
- A ruling on the workstation backlog sweep, `research/2026-11-28-system-design/backlog-triage.md`: keep 11
  items, reword 8, close 2 as done, drop 8. Nothing in the backlog changes until he rules.
- The Show proof's last item: "Revert" for stub A (scratch pull request 25, merge `d8fa22ab`), then closing
  scratch pull request 26.
- Three `dubplate` worktrees the cleanup kept, listed in `dubplate`'s `docs/STATUS.md`.

## Open decisions

- The parked questions are in the rulings file, `specs/2026-11-20-process-decisions.md`, under "Parked until
  the workstation is aligned". One more, about cc-desk's scheduled check-ins, waits for that work to start.
- Geoff approved on 2026-11-22 that Fable writes a spec and a fresh Opus session reads it, with a short read on
  the builder's model. It is workstation backlog item 116, and the refinement plan leaves it out.
- The `claude auto-mode critique` of the first settings change said the entry for build sessions doesn't say
  what shows that Geoff approved a spec. He hasn't ruled on it.
- Chromium's trim to what development needs is workstation backlog item 109.
- Notes that earlier pull requests left stand unless Geoff objects. They are listed in the full record's
  "Open decisions".

## Launch prompt

Start in `~/.dotfiles`, once initiatives pull request 184 has merged. Launch task `system-design-text` of
`~/Projects/initiatives/claude-config-alignment/specs/2026-11-28-system-design-spec.md` on Opus at high, by
building-from-specs "Launching a task".
