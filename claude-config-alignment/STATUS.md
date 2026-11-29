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
- The proof passed: `proof-unmet` ended `done`, listed the 1969 item unmet, and the checker refused it 0 times.
- Geoff approved the zen-theme spec; its task `zen-theme` (`985c9cb1`) runs in `~/.dotfiles`, with a watcher.
- Geoff approved `dubplate`'s serial-chain amendment on 2026-11-28; it is dubplate `ac5ec2a9`.
- `zen-theme` is ready as workstation pull request 290 and waits for Geoff's "Merge".
- The outside-practice read is `research/2026-11-28-process-review/outside-practice.md`. Geoff asked for a
  Fable brainstorm on planning a complex system above the spec, from research, with dubplate and cairn-cms as
  examples. It runs as `system-design` (`7b18a081`) in `~/Projects/initiatives`; Geoff attaches to answer it.
- The leftovers are cleared on his answer to question 6. Five sessions are stopped, `dubplate` is level with its
  remote, and seven merged branches and five worktrees are gone.

## Next action

1. On Geoff's "Merge" for pull request 290, merge it and run the zen-theme spec's "After the merge".
2. When `system-design` brings its spec, it goes to Geoff for approval.
3. The refinement plan is done. `dubplate`'s chain resumes at `server-data` when Geoff starts it.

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
