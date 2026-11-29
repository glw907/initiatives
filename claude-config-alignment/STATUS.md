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
  "As recommended on all six" and approved it on 2026-11-28 ("Approved, and yes on the claude stop rule"). Its
  checks are in `research/2026-11-28-process-review/spec-checks.md`.
- The plan's backlog edits and the allow rule `Bash(claude stop *)` are on workstation `main` (`7148e12d`,
  `cb75dd1c`), and the live settings hold the rule.
- All four tasks merged on 2026-11-28 on Geoff's "merge": workstation 287, 289, 288, 286. The backlog items
  closed and reworded in workstation `86c0b18f`. Opus's default effort stays at the tracked `high`.
- The proof stub `proof-unmet` (`a4260741`) runs in `cc-desk-scratch`, with a watcher.
- Geoff approved the zen-theme spec; its task `zen-theme` (`985c9cb1`) runs in `~/.dotfiles`, with a watcher.
- `dubplate`'s amendment, which moves "Launching the chain" and "Merge order" to the serial rules, is drafted
  and not yet committed. It also changes the definition of `P` and two lines under "Calls Claude made".
- The leftovers are cleared on his answer to question 6. Five sessions are stopped, `dubplate` is level with its
  remote, and seven merged branches and five worktrees are gone.

## Next action

1. Read the proof: it has worked when `proof-unmet` ends `done`, its draft pull request lists the 1969 item
   unmet, and the transcript shows the checker refused it twice or less. Then close the stub's pull request.
2. Ask Geoff to merge `zen-theme` when ready, then run the spec's "After the merge".
3. Amend `dubplate`'s cleanup spec, "Launching the chain" and "Merge order", to the serial rules, and bring the
   amendment to Geoff before `server-data` launches. cairn-cms needs nothing
   (`research/2026-11-28-process-review/spec-checks.md`, "Other repos").

## Waiting on Geoff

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
