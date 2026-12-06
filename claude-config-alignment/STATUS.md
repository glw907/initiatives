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

1. The process-cleanup chain (workstation 304 to 308) and the spec-writing round (310 to 316, merged
   2026-12-04 and 05) are built, and their backlog items are closed. The round added one guide rule (a screen
   names its rendered mockup); its six other candidate rules passed their cases without one. #150 to #154
   hold what it found, and #115 and #130 remain in the milestone.
2. The process-bugs round is built (workstation 317 to 319, 2026-12-05): #145 and #147 are closed, and the
   #108 refusal read filed #155 and #156. #33 (secrets in launched apps) gets its own spec next.
3. The process round (`specs/2026-12-05-process-round-spec.md`, approved 2026-12-05) covers #152 to #154
   and #157 to #159. `runner-fixes` merged as workstation 320; `guide-edits` is building. The #130 spec
   (`specs/2026-12-05-show-size-limit-spec.md`, approved 2026-12-05) launches `show-size-limit` when a
   session slot opens. #115 and #89 each get their own spec after it.
4. The next cairn-cms and `dubplate` rounds start after the chain. Each repo's `docs/STATUS.md` holds its step.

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

None. No task of this initiative waits to launch.
