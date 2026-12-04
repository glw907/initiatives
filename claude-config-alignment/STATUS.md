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
- The refinement and system-design plans are done (workstation 286 to 289 and 293). Their records are in
  `specs/` and `research/2026-11-28-*`; backlog items 128 to 130 and the 2026-11-28 sweep (292) came from them.

## Next action

1. The process-cleanup chain, `specs/2026-12-03-process-cleanup-spec.md` (approved 2026-12-03), runs in
   `~/.dotfiles`: five Ask tasks, `gate-green` first. After each merge, close its items from the research file.
2. The spec-writing round follows: workstation pull request 298's designs with #90, #114 to #116, #137, and #143.
3. The next cairn-cms and `dubplate` rounds start after the chain. Each repo's `docs/STATUS.md` holds its step.

## Geoff's ruling for the chain (2026-12-04, overnight)

"Merge clean ones": his session may merge each chain pull request with no word from him when the gate passes,
the review accepts with no open findings, every goal item is met, and nothing waits under `## For Geoff`;
`gate-green` also needs the security reviewer's accept. The usage ceiling is 95 percent. Each merge is listed
for him with its undo.

## Waiting on Geoff

- The Show proof's last item: "Revert" for stub A (scratch pull request 25, merge `d8fa22ab`), then closing
  scratch pull request 26.

## Open decisions

- The parked questions are in the rulings file, `specs/2026-11-20-process-decisions.md`, under "Parked until
  the workstation is aligned". One more, about cc-desk's scheduled check-ins, waits for that work to start.
- Geoff approved on 2026-11-22 that Fable writes a spec and a fresh Opus session reads it, with a short read on
  the builder's model. It is workstation backlog item 116, and the refinement plan leaves it out.
- The `claude auto-mode critique` of the first settings change said the entry for build sessions doesn't say
  what shows that Geoff approved a spec. He hasn't ruled on it.
- Notes that earlier pull requests left stand unless Geoff objects. They are listed in the full record's
  "Open decisions".

## Launch prompt

Geoff starts a session with `claude-as chain` in `~/.dotfiles` and says: "Start the chain for
`~/Projects/initiatives/claude-config-alignment/specs/2026-12-03-process-cleanup-spec.md`." That session runs the
launch checks and the usage read, then arms `/loop 15m Run one chain tick for
~/Projects/initiatives/claude-config-alignment/specs/2026-12-03-process-cleanup-spec.md, by building-from-specs
"Chains".`
