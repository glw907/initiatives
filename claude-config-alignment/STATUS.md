# Status

The full record of 2026-11-20 through 2026-11-28 is in git history:
`git show 245cae3:claude-config-alignment/STATUS.md`.

## Current state

- Geoff set the scope on 2026-11-20: align the workstation's Claude configuration with Anthropic's docs and
  well-cited community practice, and decide the rest afterward. His words are in
  `specs/2026-11-20-process-decisions.md`.
- Every task of the alignment spec, the brainstorming spec, the content-check spec, the task-chains spec, and
  the merge-tiers spec has merged. `building-from-specs` is the live process, with chains and the Show tier.
- The Show proof is read: `research/2026-11-23-merge-tiers/step-3.md`. Stub A merged through `claude-show-merge`
  with no word from Geoff. Stub B came to Geoff by the tick's rule and never reached the script.
- The week's process is reviewed in `research/2026-11-28-process-review/README.md`.
- The refinement plan is `specs/2026-11-28-process-refinement-spec.md`. Geoff answered its six questions
  "As recommended on all six" on 2026-11-28. Its checks are in
  `research/2026-11-28-process-review/spec-checks.md`.
- The leftovers are cleared on his answer to question 6. Five sessions are stopped, `dubplate` is level with its
  remote, and seven merged branches and five worktrees are gone. No background session runs.

## Next action

1. Geoff approves the refinement plan, or sends it back. On approval its `Status:` line becomes `approved`, and
   the backlog edits under its "Backlog sweep" land in `~/.dotfiles` the same day.
2. Commit the plan as approved, then launch its tasks from `~/.dotfiles` by "Launching a task", each with a
   watcher, in the order the plan gives. The session that launches and merges starts in `~/.dotfiles` on Opus at medium. `process-text` and
   `ask-only-lists` build on Opus at high, and `busy-check` and `waiting-report` on Sonnet at high.
3. After the four tasks merge, run the plan's proof under "After the tasks merge" in `glw907/cc-desk-scratch`.
4. Amend `dubplate`'s cleanup spec, "Launching the chain" and "Merge order", to the serial rules, and bring the
   amendment to Geoff before `server-data` launches. cairn-cms needs nothing
   (`research/2026-11-28-process-review/spec-checks.md`, "Other repos").

## Waiting on Geoff

- Approval of the refinement plan.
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

Start in `~/.dotfiles`. Continue the process refinement from
`~/Projects/initiatives/claude-config-alignment/STATUS.md`, "Next action", by building-from-specs.
