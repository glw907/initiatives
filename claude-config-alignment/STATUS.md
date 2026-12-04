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

1. The process-cleanup chain is built: workstation 304 to 308 merged on 2026-12-04, and its backlog items are
   closed. #147 to #149 hold what it found.
2. The spec-writing round is approved (2026-12-04): `specs/2026-12-04-spec-writing-round-spec.md`, seven tasks.
   Its chain starts after the usage reset of 2026-12-04 22:59 and after Geoff merges workstation 298, trimmed by
   his session per the spec's "Before approval" point 1. It stops for his merge at each of its four Ask tasks.
3. The next cairn-cms and `dubplate` rounds start after the chain. Each repo's `docs/STATUS.md` holds its step.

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

After 298 merges, Geoff starts a session with `claude-as chain` in `~/.dotfiles` and says: "Start the chain for
`~/Projects/initiatives/claude-config-alignment/specs/2026-12-04-spec-writing-round-spec.md`." That session runs the launch checks and the usage read, then arms `/loop 15m Run one chain tick for
~/Projects/initiatives/claude-config-alignment/specs/2026-12-04-spec-writing-round-spec.md, by building-from-specs "Chains".`
