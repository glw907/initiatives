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
- 2026-12-26: a spec's merge terms now cover a protected `dubplate` file when its `Files:` line names that exact file
  (workstation 376, spec `docs/specs/2026-12-25-named-gate-files.md` there, done).

## Next action

The merge-on-deviation spec, `specs/2026-12-27-merge-on-deviation-spec.md`, was approved on 2026-12-27 with its three
drafted answers. Its chain of six tasks in glw907/workstation is next, and each merge waits for Geoff. The
settings edits in its "Steps for Geoff's session" are made in his session, on his word, after the task each names.
Launch prompt:

```text
Start the chain for /home/glw907/Projects/initiatives/claude-config-alignment/specs/2026-12-27-merge-on-deviation-spec.md by building-from-specs "Chains": run the launch checks and the usage read, under 85 percent of the weekly usage, then arm `/loop 15m Run one chain tick for /home/glw907/Projects/initiatives/claude-config-alignment/specs/2026-12-27-merge-on-deviation-spec.md, by building-from-specs "Chains".`
```

Earlier items:

1. The rounds built from 2026-12-04 to 06 are in workstation 310 to 324. #115, #89, and #164 to #166 came
   out of them. The next cairn-cms and `dubplate` rounds start after the chain.
2. The 2026-12-21 process review, which stands as January's monthly review, is in
   `research/2026-12-21-process-review/` and wrote three specs. The January deadlines spec is done. On
   2026-12-22 the chains spec finished, in workstation 357 to 369. Chains now launch, merge and close out through
   scripts. Its follow-ups are workstation backlog items 188 to 198.
   The light lane spec finished the same day, in workstation 370 to 372 and household-it 72.
   A household-it backlog sweep is due (57 items).
3. Left from the January spec: pull `~/.dotfiles` on pavilion, then check that
   `grep -c -i advisor ~/.local/bin/claude-as` prints `0`; reword household-it #95 and file the two follow-ups
   in pull request 71's `## Decisions` once that checkout is free.
4. On pavilion, for the light lane spec: pull `~/.dotfiles`, run `claude-tooling-sync apply` and `verify`, run
   `claude plugin install hookify@claude-plugins-official`, and delete the `feedback-small-config-ceremony`
   memory with its `MEMORY.md` line.

## Waiting on Geoff

- Whether `claude-task-close --send-back` should set a branch's upstream (workstation 358's `## For Geoff`).
- On 2026-12-31, the January skip branch is still on origin (the January spec's "After approval" step 2).

## Open decisions

- The parked questions are in the rulings file, `specs/2026-11-20-process-decisions.md`, under "Parked until
  the workstation is aligned". One more, about cc-desk's scheduled check-ins, waits for that work to start.
- Geoff approved on 2026-11-22 that Fable writes a spec and a fresh Opus session reads it, with a short read on
  the builder's model. It is workstation backlog item 116, and the refinement plan leaves it out.
- The `claude auto-mode critique` of the first settings change said the entry for build sessions doesn't say
  what shows that Geoff approved a spec. He hasn't ruled on it.
- Notes that earlier pull requests left stand unless Geoff objects. They are listed in the full record's
  "Open decisions".
